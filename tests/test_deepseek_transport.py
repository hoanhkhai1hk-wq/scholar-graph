import json
import socket
import ssl

import httpx
import pytest

from scholar_graph.deepseek_client import DeepSeekClient, local_https_proxy
from scholar_graph.errors import PipelineError


@pytest.mark.parametrize("value", ["http://127.0.0.1:8080", "http://localhost:3128", "http://[::1]:8080/"])
def test_local_proxy_explicit_only(monkeypatch, value):
    monkeypatch.delenv("SCHOLAR_GRAPH_DEEPSEEK_LOCAL_PROXY", raising=False)
    monkeypatch.setenv("HTTPS_PROXY", value)
    assert local_https_proxy() is None
    monkeypatch.setenv("SCHOLAR_GRAPH_DEEPSEEK_LOCAL_PROXY", "1")
    assert local_https_proxy() == value


@pytest.mark.parametrize("value", ["", "http://127.0.0.1:70000", "http://127.0.0.1:1234/proxy",
                                   "http://127.0.0.1:456@remote.invalid", "http://remote.invalid:8080",
                                   "http://secret@localhost:8080", "http://localhost:987?secret"])
def test_reject_unsafe_proxy(monkeypatch, value):
    monkeypatch.setenv("HTTPS_PROXY", value)
    monkeypatch.setenv("SCHOLAR_GRAPH_DEEPSEEK_LOCAL_PROXY", "1")
    with pytest.raises(PipelineError) as exc:
        local_https_proxy()
    assert "secret" not in str(exc.value)


@pytest.mark.parametrize("stream", [True, False])
@pytest.mark.parametrize("cause,kind", [(ssl.SSLEOFError("private"), "TLS_HANDSHAKE"),
                                        (ssl.SSLCertVerificationError("private"), "TLS_CERTIFICATE"),
                                        (socket.gaierror("private"), "DNS")])
def test_connection_failure_is_sanitized_and_never_retried(stream, cause, kind):
    requests = []
    def handle(request):
        requests.append(request.url.host)
        raise httpx.ConnectError("private") from cause

    client = DeepSeekClient(key="private", model="mock", transport=httpx.MockTransport(handle))
    with pytest.raises(PipelineError) as exc:
        if stream:
            client.stream_complete([], phase="test", on_delta=lambda x: None)
        else:
            client.complete([], phase="test")
    assert client.calls[0]["failure_kind"] == kind
    assert requests == ["api.deepseek.com"]
    assert "private" not in json.dumps(client.calls) + str(exc.value)


def test_http_verification_stays_enabled(monkeypatch):
    monkeypatch.setenv("SCHOLAR_GRAPH_DEEPSEEK_LOCAL_PROXY", "1")
    monkeypatch.setenv("HTTPS_PROXY", "http://127.0.0.1:3128")
    monkeypatch.setattr(httpx, "Client", lambda **kw: kw)
    options = DeepSeekClient(key="private", model="mock")._http()
    assert options["proxy"] == "http://127.0.0.1:3128"
    assert options["verify"] and not options["follow_redirects"] and not options["trust_env"]

@pytest.mark.parametrize("direct,allow,expected", [(401, False, True), (302, False, False),
                                                    (None, False, False), (None, True, True)])
def test_holdout_only_sends_anonymous_preflight(monkeypatch, tmp_path, direct, allow, expected):
    from types import SimpleNamespace
    from evaluate_research_holdout import probe
    real = httpx.Client
    paths = []

    def handle(request):
        assert 'authorization' not in request.headers
        assert request.method == 'GET' and str(request.url) == 'https://api.deepseek.com/models'
        if len(paths) == 1 and direct is None:
            raise httpx.ConnectError('failure') from ssl.SSLEOFError('private')
        tls = SimpleNamespace(version=lambda: 'test')
        stream = SimpleNamespace(get_extra_info=lambda key: tls)
        return httpx.Response(direct or 401, extensions={'network_stream': stream})

    def make_client(**kwargs):
        paths.append(kwargs['proxy'])
        assert kwargs['verify'] and not kwargs['trust_env'] and not kwargs['follow_redirects']
        return real(transport=httpx.MockTransport(handle), trust_env=False)

    monkeypatch.setenv('SCHOLAR_GRAPH_DEEPSEEK_LOCAL_PROXY', '0')
    monkeypatch.setenv('HTTPS_PROXY', 'http://127.0.0.1:3128')
    monkeypatch.setattr(httpx, 'Client', make_client)
    log = tmp_path/'probe.json'
    assert probe(log, allow) == expected
    assert 'private' not in log.read_text()
    assert paths == ([None, 'http://127.0.0.1:3128'] if allow and not direct else [None])
