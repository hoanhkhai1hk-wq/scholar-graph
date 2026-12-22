"""In-memory DeepSeek chat/tool protocol. Only an explicit metadata allowlist survives."""
import json
import os
import re
import socket
import ssl
import time
import threading
from contextlib import contextmanager, ExitStack
from urllib.parse import urlparse

import httpx

from .errors import PipelineError


class StreamCancelled(Exception):
    """Local disconnect signal; never serialized as an upstream failure."""


def connection_failure(error):
    """Report the transport layer only. Exception text can contain private URLs."""
    cause = error
    for _ in range(8):
        if isinstance(cause, ssl.SSLCertVerificationError):
            return 'TLS_CERTIFICATE'
        if isinstance(cause, ssl.SSLError):
            return 'TLS_HANDSHAKE'
        if isinstance(cause, socket.gaierror):
            return 'DNS'
        cause = cause.__cause__ or cause.__context__
        if cause is None:
            break
    if isinstance(error, httpx.ProxyError):
        return 'PROXY'
    if isinstance(error, httpx.TimeoutException):
        return 'TIMEOUT'
    if isinstance(error, httpx.ConnectError):
        return 'CONNECT'
    return type(error).__name__


def local_https_proxy():
    """Explicit opt-in only. No environment credentials or remote proxies."""
    if os.environ.get('SCHOLAR_GRAPH_DEEPSEEK_LOCAL_PROXY') != '1':
        return None
    value = os.environ.get('HTTPS_PROXY', '')
    if not re.fullmatch(r'http://(?:127\.0\.0\.1|localhost|\[::1\]):[1-9]\d{0,4}/?', value, re.I):
        raise PipelineError('VALIDATION_ERROR', '请配置本机 HTTP 代理的 HTTPS_PROXY 地址和端口。')
    try:
        urlparse(value).port
    except ValueError:
        raise PipelineError('VALIDATION_ERROR', '本机代理端口无效。') from None
    return value


class DeepSeekClient:
    def __init__(self, *, key, model, base_url='https://api.deepseek.com', transport=None, timeout=None):
        url = urlparse(base_url)
        if not key or not model:
            raise PipelineError('UPSTREAM_ERROR', 'DeepSeek环境变量未设置，未调用模型。')
        if (not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9._/-]{0,127}', model) or key in model or model.startswith(('sk-', 'hf_', 'ghp_'))
                or url.scheme != 'https' or url.hostname != 'api.deepseek.com' or url.port not in (None, 443)
                or url.username or url.password or url.query or url.fragment or url.path.rstrip('/') not in ('', '/v1')):
            raise PipelineError('VALIDATION_ERROR', 'DeepSeek配置不合法。')
        self._key, self.model, self.base_url = key, model, base_url.rstrip('/')
        self.transport = transport
        self.timeout = 60 if timeout is None else timeout
        # Allow larger evidence payloads time to start streaming. Explicit
        # caller timeouts still take precedence; never replay a partial POST.
        self._research_timeout = 90 if timeout is None else timeout
        # A healthy stream can keep receiving data beyond one read interval.
        self._research_deadline = 120 if timeout is None else timeout
        self.calls = []
        self._stopped = threading.Event()
        self._response = None

    def _http(self, timeout=None):
        # Keep the same verified HTTPS origin for streaming and ordinary calls.
        # Never resend a POST on a different path after a connection failure.
        return httpx.Client(timeout=httpx.Timeout(self.timeout if timeout is None else timeout, connect=10),
                            follow_redirects=False, trust_env=False, verify=True,
                            proxy=local_https_proxy() if self.transport is None else None,
                            transport=self.transport)

    def cancel(self):
        self._stopped.set()
        response = self._response
        if response is not None:
            try:
                response.close()
            except Exception:
                pass  # Disconnect cleanup only; not suppression of an answer error.

    @contextmanager
    def _open_stream(self, client, body, meta):
        """Only retry establishment, before HTTP request bytes or any response."""
        with ExitStack() as stack:
            for attempt in range(2):
                if self._stopped.is_set():
                    raise StreamCancelled
                try:
                    response = stack.enter_context(client.stream(
                        'POST', self.base_url + '/chat/completions', json=body,
                        headers={'Authorization': 'Bearer ' + self._key}))
                    break
                except httpx.ConnectTimeout as error:
                    if (attempt or not meta['phase'].startswith('workspace_research_')
                            or connection_failure(error) != 'TIMEOUT'):
                        raise
                    if self._stopped.wait(0.5):
                        raise StreamCancelled from None
                    meta['connect_retries'] = 1
            # Never replay a response after a read timeout or a partial stream.
            yield response

    def stream_complete(self, messages, *, phase, on_delta, tools=None, tool_choice='none', max_tokens=2400):
        """Forward real content deltas; retain only assembled JSON in memory for validation."""
        started = time.perf_counter()
        meta = {'provider': 'deepseek', 'model': self.model, 'phase': phase,
                'elapsed_seconds': None, 'prompt_tokens': None, 'completion_tokens': None,
                'total_tokens': None, 'http_status': None, 'status': 'failed'}
        content, finished, done, size = [], False, False, 0
        try:
            body = {'model': self.model, 'messages': messages, 'temperature': 0, 'max_tokens': max_tokens,
                    'thinking': {'type': 'disabled'}, 'stream': True, 'stream_options': {'include_usage': True},
                    'response_format': {'type': 'json_object'}}
            if tools:
                body.update(tools=tools, tool_choice=tool_choice)
            research = phase.startswith('workspace_research_')
            deadline = self._research_deadline if research else self.timeout
            with self._http(self._research_timeout if research else self.timeout) as client:
                with self._open_stream(client, body, meta) as response:
                    self._response = response
                    meta['http_status'] = response.status_code
                    if response.status_code != 200:
                        raise PipelineError('UPSTREAM_ERROR', f'DeepSeek上游返回HTTP {response.status_code}，未生成答案。')
                    if not response.headers.get('content-type', '').lower().startswith('text/event-stream'):
                        raise ValueError
                    for line in response.iter_lines():
                        if self._stopped.is_set():
                            raise StreamCancelled
                        if time.perf_counter() - started > deadline:
                            raise httpx.ReadTimeout('Stream deadline exceeded')
                        size += len(line.encode('utf-8'))
                        if size > 2 * 1024 * 1024:
                            raise ValueError
                        if not line or line.startswith(':'):
                            continue
                        if not line.startswith('data:'):
                            raise ValueError
                        data = line[5:].strip()
                        if data == '[DONE]':
                            done = True
                            break
                        payload = json.loads(data)
                        if 'error' in payload:
                            raise ValueError
                        choices = payload.get('choices', [])
                        if not isinstance(choices, list) or len(choices) > 1:
                            raise ValueError
                        if choices:
                            choice = choices[0]
                            if choice.get('index', 0) != 0:
                                raise ValueError
                            delta = choice.get('delta', {})
                            if not isinstance(delta, dict) or delta.get('tool_calls'):
                                raise ValueError
                            text = delta.get('content')
                            if text is not None:
                                if not isinstance(text, str) or (finished and text):
                                    raise ValueError
                                if text:
                                    content.append(text)
                                    on_delta(text)
                            reason = choice.get('finish_reason')
                            if reason is not None:
                                if reason != 'stop':
                                    raise ValueError
                                finished = True
                        usage = payload.get('usage')
                        if isinstance(usage, dict):
                            for name in ('prompt_tokens', 'completion_tokens', 'total_tokens'):
                                n = usage.get(name)
                                meta[name] = n if type(n) is int and n >= 0 else None
            if not done or not finished or not content:
                raise ValueError
            meta['status'] = 'succeeded'
            return {'role': 'assistant', 'content': ''.join(content)}
        except StreamCancelled:
            meta['status'] = 'cancelled'
            raise
        except PipelineError:
            raise
        except Exception as error:
            if self._stopped.is_set():
                meta['status'] = 'cancelled'
                raise StreamCancelled from None
            meta['failure_kind'] = connection_failure(error)
            if isinstance(error, httpx.TimeoutException):
                meta['timeout_type'] = type(error).__name__
            raise PipelineError('UPSTREAM_ERROR', 'DeepSeek流式连接、超时或返回格式错误，未返回未核验答案。') from None
        finally:
            self._response = None
            meta['elapsed_seconds'] = round(time.perf_counter() - started, 6)
            self.calls.append(meta)

    def __repr__(self):
        return '<DeepSeekClient credentials=redacted>'

    @classmethod
    def environment(cls):
        return cls(key=os.environ.get('DEEPSEEK_API_KEY', ''), model=os.environ.get('DEEPSEEK_MODEL', ''),
                   base_url=os.environ.get('DEEPSEEK_BASE_URL', 'https://api.deepseek.com'))

    def complete(self, messages, *, phase, tools=None, tool_choice='auto', json_mode=True, max_tokens=2400):
        started = time.perf_counter()
        meta = {'provider': 'deepseek', 'model': self.model, 'phase': phase,
                'elapsed_seconds': None, 'prompt_tokens': None, 'completion_tokens': None,
                'total_tokens': None, 'http_status': None, 'status': 'failed'}
        try:
            body = {'model': self.model, 'messages': messages, 'temperature': 0, 'max_tokens': max_tokens,
                    'thinking': {'type': 'disabled'}, 'stream': False}
            if tools:
                body.update(tools=tools, tool_choice=tool_choice)
            if json_mode:
                body['response_format'] = {'type': 'json_object'}
            with self._http() as client:
                response = client.post(self.base_url + '/chat/completions', json=body,
                                       headers={'Authorization': 'Bearer ' + self._key})
                meta['http_status'] = response.status_code
                meta['response_bytes'] = len(response.content)
                if response.status_code != 200:
                    raise PipelineError('UPSTREAM_ERROR', f'DeepSeek上游返回HTTP {response.status_code}，未生成答案。')
                if len(response.content) > 2 * 1024 * 1024:
                    raise ValueError
                payload = response.json()
            choice = payload['choices'][0]
            meta['finish_reason'] = choice.get('finish_reason') if choice.get('finish_reason') in ('stop','tool_calls','length','content_filter','insufficient_system_resource') else 'unknown'
            if choice.get('finish_reason') not in ('stop', 'tool_calls'):
                raise ValueError
            raw = choice['message']
            message = {'role': 'assistant', 'content': raw.get('content') or ''}
            if raw.get('tool_calls'):
                if not isinstance(raw['tool_calls'], list) or len(raw['tool_calls']) > 8:
                    raise ValueError
                message['tool_calls'] = []
                ids = set()
                for call in raw['tool_calls']:
                    if (call.get('type') != 'function' or not isinstance(call.get('id'), str)
                            or not re.fullmatch(r'[A-Za-z0-9_-]{1,128}', call['id']) or call['id'] in ids):
                        raise ValueError
                    ids.add(call['id'])
                    f = call['function']
                    if not isinstance(f.get('name'), str) or not isinstance(f.get('arguments'), str) or len(f['arguments']) > 8192:
                        raise ValueError
                    message['tool_calls'].append({'id': call['id'], 'type': 'function',
                                                  'function': {'name': f['name'], 'arguments': f['arguments']}})
            if not isinstance(message['content'], str):
                raise ValueError
            for name in ('prompt_tokens', 'completion_tokens', 'total_tokens'):
                v = payload.get('usage', {}).get(name)
                meta[name] = v if type(v) is int and v >= 0 else None
            meta['status'] = 'succeeded'
            return message
        except PipelineError:
            raise
        except Exception as error:
            meta['failure_kind'] = connection_failure(error)
            raise PipelineError('UPSTREAM_ERROR', 'DeepSeek连接、超时或返回格式错误，未生成未核验答案。') from None
        finally:
            meta['elapsed_seconds'] = round(time.perf_counter() - started, 6)
            self.calls.append(meta)
            # Never retain headers, request/response objects, raw messages or reasoning content.


def json_content(message):
    try:
        value = json.loads(message['content'])
        if not isinstance(value, dict):
            raise ValueError
        return value
    except Exception:
        raise PipelineError('VALIDATION_ERROR', '模型未返回要求的结构化答案。') from None
