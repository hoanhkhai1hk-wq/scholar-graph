"""Verified public reference fallback: Semantic Scholar, Crossref, publisher title indexes.

Discovery metadata never counts as a download. Exact title, complete surname set and
year are required before the existing PDF ingestion pipeline can publish a paper.
"""
import hashlib
from datetime import datetime, timezone
from html.parser import HTMLParser
import io
import json
from pathlib import Path
import re
import threading
import tempfile
import unicodedata
from urllib.parse import quote, urljoin, urlparse
from uuid import uuid4

import httpx
from pypdf import PdfReader
from pypdf.errors import PdfReadError

from .errors import PipelineError
from .reference_identity import surnames, author_list
from .text_quality import unusable_text

HOSTS = frozenset({'api.semanticscholar.org', 'api.crossref.org', 'doi.org',
    'aclanthology.org', 'jmlr.org', 'www.jmlr.org', 'proceedings.mlr.press',
    'people.idsia.ch', 'sferics.idsia.ch', 'www.bioinf.jku.at', 'bioinf.jku.at',
    'arxiv.org', 'export.arxiv.org', 'dblp.org', 'dblp.uni-trier.de',
    'direct.mit.edu', 'ieeexplore.ieee.org', 'dl.acm.org', 'www.mitpressjournals.org'})
AUTHOR_INDEXES = {'hochreiter': 'https://www.bioinf.jku.at/publications/older.html',
                  'schmidhuber': 'https://people.idsia.ch/~juergen/onlinepub.html'}


def title_key(value):
    return ''.join(c for c in unicodedata.normalize('NFKC', value or '').casefold() if c.isalnum())


def matching_surnames(authors):
    # Publishers may append the same author's native-script name in parentheses.
    # Keep original labels in metadata, but do not mistake the alias for a surname.
    cleaned = [re.sub(r'\s*\([^A-Za-z()]*[\u3400-\u9fff][^A-Za-z()]*\)\s*$', '',
                      unicodedata.normalize('NFKC', name)).strip() for name in authors]
    return surnames(cleaned)


def identity_matches(reference, candidate):
    people = matching_surnames(reference.get('authors') or [])
    return bool(reference.get('title') and people and reference.get('year') and
                title_key(reference['title']) == title_key(candidate.get('title')) and
                reference['year'] == candidate.get('year') and people == matching_surnames(candidate.get('authors') or []) and
                len(reference['authors']) == len(candidate.get('authors') or []) and
                (not reference.get('doi') or not candidate.get('doi') or reference['doi'].casefold() == candidate['doi'].casefold()))


class Page(HTMLParser):
    def __init__(self, raw, url):
        super().__init__(convert_charrefs=True)
        self.meta, self.links, self.words = {}, [], []
        self.active = None
        self.base = url
        self.feed(raw)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == 'meta':
            key = (attrs.get('name') or attrs.get('property') or '').lower()
            self.meta.setdefault(key, []).append(attrs.get('content', ''))
        if tag == 'a':
            self.active = [urljoin(self.base, attrs.get('href', '')), []]

    def handle_data(self, value):
        self.words.append(value)
        if self.active is not None:
            self.active[1].append(value)

    def handle_endtag(self, tag):
        if tag == 'a' and self.active is not None:
            self.links.append((self.active[0], ''.join(self.active[1]).strip()))
            self.active = None

    def first(self, *keys):
        return next((v for key in keys for v in self.meta.get(key, []) if v), None)


class PublicReferenceSources:
    def __init__(self, root, gate, *, transport=None):
        self.root, self.gate, self.transport = Path(root), gate, transport
        self.cache = {}
        self.lock = threading.Lock()

    def _get(self, url, trace, stage, *, params=None, maximum=2*1024*1024):
        for _ in range(5):
            parsed = urlparse(url)
            if (parsed.scheme != 'https' or parsed.hostname not in HOSTS or parsed.username or
                    parsed.password or parsed.port not in (None, 443)):
                raise PipelineError('UPSTREAM_ERROR', '拒绝未核准的公开全文地址。', details={'reason': 'UNSUPPORTED_PUBLIC_HOST', 'host': parsed.hostname})
            entry = {'stage': stage, 'url': url, 'parameters': params,
                     'requested_at_utc': datetime.now(timezone.utc).isoformat()}
            trace.append(entry)
            try:
                with httpx.Client(transport=self.transport, timeout=httpx.Timeout(20, connect=6), follow_redirects=False) as client:
                    with client.stream('GET', url, params=params, headers={'User-Agent': 'ScholarGraph/0.1 public reference acquisition'}) as response:
                        entry.update(http_status=response.status_code, url=str(response.url))
                        if response.is_redirect:
                            url, params = urljoin(str(response.url), response.headers.get('location', '')), None
                            continue
                        if response.status_code != 200:
                            reason = 'RATE_LIMITED' if response.status_code == 429 else 'HTTP_ERROR'
                            raise PipelineError('UPSTREAM_ERROR', f'公开来源返回 HTTP {response.status_code}。', details={'reason': reason, 'host': parsed.hostname})
                        blocks, size = [], 0
                        for block in response.iter_bytes():
                            size += len(block)
                            if size > maximum:
                                raise PipelineError('FILE_TOO_LARGE', '公开来源响应超过允许大小。')
                            blocks.append(block)
                        raw = b''.join(blocks)
                        entry.update(bytes=size, sha256=hashlib.sha256(raw).hexdigest())
                        directory = self._evidence
                        name = f'{len(trace):03d}-' + re.sub(r'[^a-zA-Z0-9_-]', '-', stage)
                        path = directory / (name + ('.pdf' if raw.startswith(b'%PDF-') else '.response'))
                        path.write_bytes(raw)
                        entry['evidence_file'] = str(path.relative_to(self.root))
                        return raw, str(response.url)
            except PipelineError as error:
                entry.update(error_code=error.code, reason=error.message, details=error.details)
                raise
            except (httpx.HTTPError, OSError) as error:
                entry.update(reason=type(error).__name__)
                raise PipelineError('UPSTREAM_ERROR', '公开来源连接失败或超时。', details={'reason': type(error).__name__, 'host': parsed.hostname}) from None
        raise PipelineError('UPSTREAM_ERROR', '公开来源重定向次数超限。')

    def _json(self, url, trace, stage, params=None):
        raw, _ = self._get(url, trace, stage, params=params)
        try:
            return json.loads(raw)
        except (ValueError, UnicodeError):
            raise PipelineError('UPSTREAM_ERROR', '公开元数据不是合法 JSON。') from None

    def _page(self, url, trace, stage):
        if url in self.cache:
            trace.append({'stage': stage, 'url': url, 'status': 'reused_verified_response',
                          'source_sha256': self.cache[url][1]})
            return self.cache[url][0]
        raw, final = self._get(url, trace, stage)
        result = Page(raw.decode('utf-8', errors='replace'), final)
        self.cache[url] = result, hashlib.sha256(raw).hexdigest(), raw.decode('utf-8', errors='replace')
        return result

    def _semantic(self, reference, trace):
        data = self._json('https://api.semanticscholar.org/graph/v1/paper/search', trace, 'semantic_scholar',
            {'query': reference['title'].replace('-', ' '), 'limit': 5,
             'fields': 'title,authors,year,externalIds,openAccessPdf,url'})
        candidates = []
        for item in data.get('data', []):
            ids = item.get('externalIds') or {}
            c = {'title': item.get('title'), 'authors': [a['name'] for a in item.get('authors', [])],
                 'year': item.get('year'), 'doi': ids.get('DOI'), 'arxiv_id': ids.get('ArXiv'),
                 'source': item.get('url'), 'pdf_urls': [(item.get('openAccessPdf') or {}).get('url')]}
            if ids.get('ACL'):
                c['landing'] = 'https://aclanthology.org/' + ids['ACL'].strip('/') + '/'
            candidates.append(c)
        return self._unique(reference, candidates, trace, 'semantic_scholar')

    def _crossref(self, reference, trace):
        if reference.get('doi'):
            data = self._json('https://api.crossref.org/works/' + quote(reference['doi'], safe=''), trace, 'crossref')
            items = [data['message']]
        else:
            data = self._json('https://api.crossref.org/works', trace, 'crossref',
                {'query.bibliographic': reference['title'] + ' ' + ' '.join(sorted(surnames(reference['authors']))), 'rows': 8})
            items = data.get('message', {}).get('items', [])
        candidates = []
        for item in items:
            parts = (item.get('published') or item.get('issued') or {}).get('date-parts', [[]])
            candidates.append({'title': (item.get('title') or [''])[0],
                'authors': [' '.join(filter(None, [a.get('given'), a.get('family')])) for a in item.get('author', [])],
                'year': parts[0][0] if parts and parts[0] else None, 'doi': item.get('DOI'), 'arxiv_id': None,
                'source': item.get('URL'), 'landing': (item.get('resource', {}).get('primary') or {}).get('URL') or item.get('URL'),
                'pdf_urls': [l['URL'] for l in item.get('link', []) if l.get('content-type') == 'application/pdf']})
        return self._unique(reference, candidates, trace, 'crossref')

    def _unique(self, reference, candidates, trace, stage):
        matches = [c for c in candidates if identity_matches(reference, c)]
        trace.append({'stage': stage + '_identity', 'candidate_count': len(candidates), 'matched_count': len(matches),
                      'rule': 'exact_normalized_title_complete_author_surname_set_year',
                      'candidate_titles': [c.get('title') for c in candidates]})
        return matches[0] if len(matches) == 1 else None

    def _publisher(self, reference, url, trace):
        if url.startswith('http://'):
            url = 'https://' + url[7:]
        page = self._page(url, trace, 'title_search_publication')
        date = page.first('citation_publication_date', 'citation_date', 'citation_year', 'dc.date') or ''
        year = re.search(r'(?:19|20)\d{2}', date)
        c = {'title': page.first('citation_title', 'dc.title'),
             'authors': page.meta.get('citation_author', []), 'year': int(year[0]) if year else None,
             'doi': page.first('citation_doi'), 'arxiv_id': None, 'source': page.base,
             'pdf_urls': [page.first('citation_pdf_url')]}
        if not any(c['pdf_urls']):
            c['pdf_urls'] = [href for href, label in page.links if label.casefold() == 'pdf']
        if not identity_matches(reference, c):
            trace.append({'stage': 'publication_identity', 'url': url, 'status': 'rejected',
                          'title': c['title'], 'authors': c['authors'], 'year': c['year']})
            return None
        trace.append({'stage': 'publication_identity', 'url': url, 'status': 'verified',
                      'title': c['title'], 'authors': c['authors'], 'year': c['year']})
        return c

    def _title_sources(self, reference, trace):
        venue, year = (reference.get('venue') or '').casefold(), reference['year']
        indexes = []
        if 'computational linguistics' == venue:
            indexes.append(f'https://aclanthology.org/events/cl-{year}/')
        elif 'emnlp' in venue or 'empirical methods' in venue:
            indexes.append(f'https://aclanthology.org/events/emnlp-{year}/')
        elif 'naacl' in venue or 'north american' in venue:
            indexes.append(f'https://aclanthology.org/events/naacl-{year}/')
        elif 'acl' in venue or 'association for computational linguistics' in venue:
            indexes.append(f'https://aclanthology.org/events/acl-{year}/')
        if 'machine learning research' in venue and 2014 <= year <= 2100:
            indexes.append(f'https://jmlr.org/papers/v{year - 1999}/')
        for url in indexes:
            try:
                page = self._page(url, trace, 'title_search_publisher_index')
                urls = list(dict.fromkeys(href for href, label in page.links if title_key(label) == title_key(reference['title'])))
                if 'jmlr.org' in url:
                    for segment in re.findall(r'<dl\b[^>]*>(.*?)</dl>', self.cache[url][2], re.I | re.S):
                        heading = re.search(r'<dt\b[^>]*>(.*?)</dt>', segment, re.I | re.S)
                        if heading and title_key(' '.join(Page(heading[1], url).words)) == title_key(reference['title']):
                            urls.extend(href for href, label in Page(segment, url).links if label.casefold() == 'abs')
                    urls = list(dict.fromkeys(urls))
                trace.append({'stage': 'title_search_exact_matches', 'index': url, 'count': len(urls)})
                if len(urls) == 1:
                    candidate = self._publisher(reference, urls[0], trace)
                    if candidate:
                        yield candidate
            except PipelineError:
                continue
        for surname, url in AUTHOR_INDEXES.items():
            if surname not in surnames(reference['authors']):
                continue
            try:
                page = self._page(url, trace, 'title_search_author_index')
                # Each paragraph is an independently attributed publication; never
                # match a title in one entry against authors/year in its neighbor.
                raw_path = next((p for p in reversed(trace) if p.get('url') == url and p.get('evidence_file')), None)
                if raw_path:
                    raw = (self.root / raw_path['evidence_file']).read_text(encoding='utf-8', errors='replace')
                    self.cache[url] = page, self.cache[url][1], raw
                else:
                    raw = self.cache[url][2]
                for segment in re.split(r'<p\b[^>]*>', raw, flags=re.I):
                    part = Page(segment, url)
                    words = ' '.join(part.words)
                    lines = [line.strip() for value in part.words for line in value.splitlines() if line.strip()]
                    title_start = next((n for n in range(len(lines)) for length in (1, 2, 3)
                                        if title_key(' '.join(lines[n:n+length])) == title_key(reference['title'])), None)
                    if title_start is None or str(year) not in words:
                        continue
                    prefix = re.sub(r'^\s*\d+[.)]\s*', '', ' '.join(lines[:title_start]))
                    author_labels = author_list(prefix.rstrip(' .'))
                    if (len(author_labels) != len(reference['authors']) or
                            matching_surnames(author_labels) != matching_surnames(reference['authors'])):
                        continue
                    urls = [href for href, label in part.links if label.casefold().strip() == 'pdf']
                    if urls:
                        trace.append({'stage': 'author_index_identity', 'url': url, 'status': 'verified',
                                      'source_excerpt': words.strip()[:1600], 'author_labels': author_labels, 'pdf_urls': urls})
                        yield {'title': reference['title'], 'authors': reference['authors'], 'year': year,
                               'doi': reference.get('doi'), 'arxiv_id': None, 'source': url, 'pdf_urls': urls}
            except PipelineError:
                continue

    def _import(self, fetcher, reference, candidate, trace):
        for pdf_url in filter(None, candidate.get('pdf_urls', [])):
            try:
                if pdf_url.startswith('http://') and urlparse(pdf_url).hostname in HOSTS:
                    trace.append({'stage': 'public_pdf_https_upgrade', 'source_url': pdf_url})
                    pdf_url = 'https://' + pdf_url[7:]
                raw, final_url = self._get(urljoin(candidate['source'], pdf_url), trace, 'public_pdf', maximum=50*1024*1024)
                if not raw.startswith(b'%PDF-'):
                    raise PipelineError('PARSE_FAILED', '来源返回的不是 PDF，未按下载成功计数。')
                reader = PdfReader(io.BytesIO(raw))
                if reader.is_encrypted or not reader.pages:
                    raise PipelineError('PARSE_FAILED', '全文为加密或空 PDF。')
                text = '\n'.join((p.extract_text() or '') for p in reader.pages[:2])
                if unusable_text(text):
                    from .adapters import LocalEngines
                    from .normalize import block_text
                    with tempfile.TemporaryDirectory(prefix='reference-proof-') as directory:
                        pdf = Path(directory) / 'source.pdf'
                        pdf.write_bytes(raw)
                        proof = LocalEngines(cache_dir=self.root / 'models').ocr(pdf, [0], timeout=90)
                    proof_path = self._evidence / 'identity-ocr.json'
                    proof_path.write_text(json.dumps(proof, ensure_ascii=False, indent=2), encoding='utf-8')
                    text = ' '.join(block_text(b) for page in proof['pages'] for b in page['blocks'])
                    trace.append({'stage': 'pdf_font_encoding_ocr', 'status': 'completed',
                                  'evidence_file': str(proof_path.relative_to(self.root))})
                if title_key(reference['title']) not in title_key(text):
                    raise PipelineError('PAPER_NOT_FOUND', 'PDF 首页未核实到对应标题，未导入相似或无法核实的全文。')
                trace.append({'stage': 'pdf_identity', 'status': 'verified', 'pages': len(reader.pages),
                              'title': candidate['title'], 'pdf_url': final_url})
                source = final_url
                meta = {'schema_version': '1.0.0', 'id': 'public-' + hashlib.sha256(source.encode()).hexdigest(),
                    'title': candidate['title'], 'authors': candidate['authors'], 'institutions': [], 'abstract': None,
                    'year': candidate['year'], 'source': source, 'arxiv_id': candidate.get('arxiv_id'),
                    'doi': candidate.get('doi'), 'version': None, 'file_hash': None, 'page_count': None, 'has_text_layer': None}
                self.gate.record('PaperMeta', meta)
                result = fetcher.fetch_metadata(meta, pdf_loader=lambda _: raw)
                result['reference_resolution'] = {'method': 'verified_public_metadata_and_pdf',
                    'source_title': reference['title'], 'resolved_title': meta['title'], 'pdf_url': final_url,
                    'matched_surnames': sorted(surnames(reference['authors'])), 'source_year': reference['year']}
                if not result['succeeded']:
                    trace.append({'stage': 'public_pdf_ingestion', 'status': 'failed', **result['error']})
                    continue
                return result
            except PipelineError as error:
                trace.append({'stage': 'public_pdf_rejected', 'url': pdf_url, **error.envelope()})
            except (PdfReadError, ValueError, TypeError) as error:
                trace.append({'stage': 'public_pdf_rejected', 'url': pdf_url, 'error_code': 'PARSE_FAILED',
                              'message': '全文 PDF 无法安全读取。', 'exception_type': type(error).__name__})
        return None

    def fetch(self, fetcher, reference, *, arxiv_title):
        # The queue normally serializes batches; the lock also keeps evidence
        # attribution correct for direct concurrent callers of this instance.
        with self.lock:
            return self._fetch(fetcher, reference, arxiv_title=arxiv_title)

    def _fetch(self, fetcher, reference, *, arxiv_title):
        self._evidence = self.root / 'acquisition-evidence' / uuid4().hex
        self._evidence.mkdir(parents=True, exist_ok=True)
        trace = [{'stage': 'arxiv_id', 'status': 'attempted_before_fallback' if reference.get('arxiv_id') else 'skipped_missing_identifier'}]
        result = None
        try:
            for resolver in (self._semantic, self._crossref):
                try:
                    candidate = resolver(reference, trace)
                    if candidate:
                        if candidate.get('landing'):
                            try:
                                publisher = self._publisher(reference, candidate['landing'], trace)
                                if publisher:
                                    candidate['pdf_urls'] = publisher['pdf_urls'] + candidate['pdf_urls']
                            except PipelineError:
                                pass
                        result = self._import(fetcher, reference, candidate, trace)
                        if result and result['succeeded']:
                            return result
                except PipelineError as error:
                    trace.append({'stage': resolver.__name__[1:] + '_unavailable', **error.envelope()})
            for candidate in self._title_sources(reference, trace):
                result = self._import(fetcher, reference, candidate, trace)
                if result and result['succeeded']:
                    return result
            # Keep the existing guarded abbreviation support at the title stage.
            result = arxiv_title()
            trace.append({'stage': 'title_search_arxiv', 'succeeded': result['succeeded'], 'error': result.get('error')})
            if result['succeeded']:
                return result
            specific = [t for t in trace if t.get('stage') in ('public_pdf_rejected', 'public_pdf_ingestion') and t.get('error_code')]
            code, message, reason = 'PAPER_NOT_FOUND', '各公开来源均未取得唯一核验的全文。', 'NO_UNIQUE_PUBLIC_FULLTEXT'
            if specific:
                code = specific[-1]['error_code']
                message = '已发现全文候选，但下载或解析未完成：' + specific[-1]['message']
                reason = 'PUBLIC_FULLTEXT_FAILED'
            elif not any(t.get('http_status') == 200 for t in trace):
                code, message, reason = 'UPSTREAM_ERROR', '公开来源访问受限或请求未完成，不能据此判断论文不存在。', 'PUBLIC_SOURCES_UNAVAILABLE'
            error = PipelineError(code, message, details={'reason': reason, 'attempt_count': len(trace),
                'evidence_file': str((self._evidence / 'trace.json').relative_to(self.root))})
            result = fetcher._failure(error)
            return result
        finally:
            path = self._evidence / 'trace.json'
            path.write_text(json.dumps({'reference': reference, 'attempts': trace}, ensure_ascii=False, indent=2), encoding='utf-8')
            if result is not None:
                result['acquisition_evidence'] = str(path.relative_to(self.root))
