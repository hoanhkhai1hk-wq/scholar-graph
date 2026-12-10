"""Synthetic HTTP protocol tests, separate from the real 40-citation replay."""
import copy
import json
from types import SimpleNamespace

import httpx
import pytest

from sample_pdfs import make_pdf
from scholar_graph.errors import PipelineError
from scholar_graph.reference_sources import PublicReferenceSources, identity_matches, Page
from scholar_graph.text_quality import unusable_text
from scholar_graph.validation import ContractGate
from scholar_graph.adapters import LocalEngines
from scholar_graph.pipeline import Pipeline
from scholar_graph.reference_acquisition import fetch_reference

REF = {'title': 'Synthetic ScholarGraph Study', 'authors': ['Demo Author'], 'year': 2026,
       'doi': None, 'arxiv_id': None, 'venue': 'Journal of Machine Learning Research'}
HTML = '''<meta name="citation_title" content="Synthetic ScholarGraph Study">
<meta name="citation_author" content="Demo Author"><meta name="citation_date" content="2026/01">
<meta name="citation_pdf_url" content="https://jmlr.org/papers/study.pdf">'''


def failure(error):
    return {'succeeded': False, 'metadata': None, 'paper': None, 'error': error.envelope()}


@pytest.mark.parametrize('change', [
    {'title': 'Another Synthetic ScholarGraph Study'}, {'year': 2025},
    {'authors': ['Someone Else']}, {'authors': ['Demo Author', 'Extra Person']},
])
def test_title_author_set_and_year_are_mandatory(change):
    assert not identity_matches(REF, {**REF, **change})
    assert identity_matches(REF, copy.deepcopy(REF))


@pytest.mark.parametrize('provider', ['semantic', 'crossref', 'publisher'])
def test_real_pdf_required_and_fallback_order(tmp_path, provider):
    raw = make_pdf(tmp_path / 'source.pdf').read_bytes()
    requested = []

    def handle(request):
        requested.append(request.url.host + request.url.path)
        if request.url.host == 'api.semanticscholar.org':
            if provider != 'semantic':
                return httpx.Response(429, json={'message': 'Synthetic rate limit'})
            return httpx.Response(200, json={'data': [{**REF, 'authors': [{'name': 'Demo Author'}],
                'externalIds': {}, 'url': 'https://jmlr.org/papers/study.html',
                'openAccessPdf': {'url': 'https://jmlr.org/papers/study.pdf'}}]})
        if request.url.host == 'api.crossref.org':
            items = [] if provider != 'crossref' else [{'title': [REF['title']],
                'author': [{'given': 'Demo', 'family': 'Author'}], 'published': {'date-parts': [[2026]]},
                'DOI': '10.5555/synthetic', 'URL': 'https://jmlr.org/papers/study.html',
                'link': [{'URL': 'https://jmlr.org/papers/study.pdf', 'content-type': 'application/pdf'}]}]
            return httpx.Response(200, json={'message': {'items': items}})
        if request.url.path == '/papers/v27/':
            return httpx.Response(200, text='<dl><dt>Synthetic ScholarGraph Study</dt><dd><a href="/papers/study.html">abs</a></dd></dl>')
        if request.url.path.endswith('.html'):
            return httpx.Response(200, text=HTML)
        if request.url.path.endswith('.pdf'):
            return httpx.Response(200, content=raw)
        raise AssertionError(request.url)

    imported = []
    def publish(meta, *, pdf_loader):
        assert pdf_loader(meta) == raw
        imported.append(meta)
        return {'succeeded': True, 'paper': meta, 'error': None}
    fetcher = SimpleNamespace(fetch_metadata=publish, _failure=failure)
    sources = PublicReferenceSources(tmp_path / 'records', ContractGate(), transport=httpx.MockTransport(handle))
    result = sources.fetch(fetcher, REF, arxiv_title=lambda: failure(PipelineError('PAPER_NOT_FOUND', 'Synthetic missing')))
    assert result['succeeded'] and len(imported) == 1
    assert requested[0].startswith('api.semanticscholar.org/')
    if provider == 'semantic':
        assert not any(p.startswith('api.crossref.org/') for p in requested)
    else:
        assert requested[1].startswith('api.crossref.org/')
    trace = json.loads((tmp_path / 'records' / result['acquisition_evidence']).read_text(encoding='utf-8'))
    assert any(t['stage'] == 'pdf_identity' and t['status'] == 'verified' for t in trace['attempts'])


@pytest.mark.parametrize('payload', [b'<html>Login required</html>', b'%PDF-not-a-readable-pdf'])
def test_html_or_invalid_pdf_never_counts_as_acquired(tmp_path, payload):
    def handle(request):
        if request.url.host == 'api.semanticscholar.org':
            return httpx.Response(200, json={'data': [{**REF, 'authors': [{'name': 'Demo Author'}],
                'externalIds': {}, 'url': 'https://jmlr.org/papers/study.html',
                'openAccessPdf': {'url': 'https://jmlr.org/papers/study.pdf'}}]})
        if request.url.host == 'api.crossref.org':
            return httpx.Response(200, json={'message': {'items': []}})
        if request.url.path.endswith('.pdf'):
            return httpx.Response(200, content=payload)
        return httpx.Response(200, text='No matching publication')
    fetcher = SimpleNamespace(fetch_metadata=lambda *a, **k: pytest.fail('Must not import bad PDF'), _failure=failure)
    source = PublicReferenceSources(tmp_path, ContractGate(), transport=httpx.MockTransport(handle))
    result = source.fetch(fetcher, REF, arxiv_title=lambda: failure(PipelineError('PAPER_NOT_FOUND', 'Synthetic missing')))
    assert not result['succeeded'] and result['paper'] is None
    ContractGate().error(result['error'])


def test_cross_origin_redirect_cannot_read_private_host(tmp_path):
    def handle(request):
        return httpx.Response(302, headers={'location': 'https://127.0.0.1/private'})
    source = PublicReferenceSources(tmp_path, ContractGate(), transport=httpx.MockTransport(handle))
    source._evidence = tmp_path
    with pytest.raises(PipelineError) as raised:
        source._get('https://jmlr.org/papers/study.pdf', [], 'test')
    assert raised.value.details['reason'] == 'UNSUPPORTED_PUBLIC_HOST'


def test_unusable_font_encoding_is_not_confused_with_unicode():
    assert unusable_text(('\x01\x02\x03wrong glyphs\x80\x81 ' * 30))
    assert not unusable_text('合法中文、数学 α β 和英文 PDF text.\n' * 30)
    assert not unusable_text('ordinary text\n\r\t' * 30)
    assert not unusable_text('نیم\u200cفاصله می\u200cروم ' * 30)
    assert not unusable_text('x')


def test_publisher_native_script_alias_does_not_replace_surname():
    ref = {**REF, 'authors': ['Wenliang Chen', 'Jingbo Zhu']}
    candidate = {**ref, 'authors': ['Wenliang Chen (陈文亮)', 'JingBo Zhu (朱靖波)']}
    assert identity_matches(ref, candidate)
    assert not identity_matches(ref, {**candidate, 'authors': ['Wrong Person (陈文亮)', 'JingBo Zhu (朱靖波)']})


def test_repeated_author_surname_does_not_hide_missing_author():
    ref = {**REF, 'authors': ['Alice Smith', 'Bob Smith']}
    assert not identity_matches(ref, {**ref, 'authors': ['Alice Smith']})


def test_native_image_only_pages_enter_checkpointed_ocr_without_progress_regression(tmp_path):
    class ImageOnly(LocalEngines):
        def text(self, pdf, **kwargs):
            return {'schema': 'docvortex.middle', 'is_full_document': True,
                    'pages': [{'page_idx': n, 'blocks': [{'type': 'image', 'content': []}]} for n in range(2)]}

        def ocr(self, pdf, pages, **kwargs):
            return {'pages': [{'page_idx': n, 'blocks': [{'type': 'text', 'index': 0,
                    'bbox': [.1, .1, .8, .2], 'content': [{'type': 'text', 'content': 'Synthetic recovered page text.'}]}]} for n in pages]}

    service = Pipeline(tmp_path / 'records', engines=ImageOnly(cache_dir=tmp_path / 'models'))
    bundle = service.parse(make_pdf(tmp_path / 'source.pdf'))
    assert {c['page_number'] for c in bundle['chunks']} == {1, 2}
    progress = [s['progress'] for s in service.last_job.history]
    assert progress == sorted(progress) and progress[-1] == 100
    assert service.last_metrics['completed_pages'] == [1, 2]
    assert not service.last_metrics['failed_pages']


def test_invalid_arxiv_identifier_does_not_abort_other_reference_sources(tmp_path):
    reference = {'schema_version': '1.0.0', 'ref_id': 'ref-invalid', 'paper_id': 'paper-parent',
                 'number': 1, **REF, 'arxiv_id': 'not-an-arxiv-id'}
    missing = failure(PipelineError('VALIDATION_ERROR', 'Synthetic invalid identifier'))
    calls = []
    paper = {**REF, 'id': 'old-paper', 'arxiv_id': '1706.03762v7'}
    source = SimpleNamespace(fetch=lambda *a, **k: calls.append(True) or missing)
    repository = SimpleNamespace(root=tmp_path, gate=ContractGate(), papers=lambda: [paper])
    service = SimpleNamespace(repository=repository, public_references=source, fetch=lambda **k: missing)
    assert fetch_reference(service, reference) == missing
    assert calls == [True]


def test_network_only_failure_is_not_reported_as_missing_paper(tmp_path):
    source = PublicReferenceSources(tmp_path, ContractGate(), transport=httpx.MockTransport(
        lambda request: httpx.Response(429, json={'message': 'Synthetic rate limit'})))
    fetcher = SimpleNamespace(_failure=failure)
    result = source.fetch(fetcher, REF, arxiv_title=lambda: failure(PipelineError('UPSTREAM_ERROR', 'Synthetic unavailable')))
    assert not result['succeeded'] and result['error']['error_code'] == 'UPSTREAM_ERROR'
    assert result['error']['details']['reason'] == 'PUBLIC_SOURCES_UNAVAILABLE'
    ContractGate().error(result['error'])


@pytest.mark.parametrize('extra', ['', ', A. Other'])
def test_author_index_requires_the_complete_author_list(tmp_path, extra):
    reference = {**REF, 'authors': ['Sepp Hochreiter', 'Jürgen Schmidhuber'], 'title': 'Long Short-Term Memory',
                 'year': 1997, 'venue': 'Neural Computation'}
    entry = f'<p><b>14.</b>\nS. Hochreiter and J. Schmidhuber{extra}.\nLong Short-Term Memory.\nNeural Computation, 1997.\n<a href="lstm.pdf">PDF</a>'
    def handle(request):
        if request.url.host == 'www.bioinf.jku.at':
            return httpx.Response(404)
        return httpx.Response(200, text=entry)
    source = PublicReferenceSources(tmp_path, ContractGate(), transport=httpx.MockTransport(handle))
    source._evidence = tmp_path
    candidates = list(source._title_sources(reference, []))
    assert len(candidates) == (0 if extra else 1)
