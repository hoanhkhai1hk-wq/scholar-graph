"""Persistent notes verified against real retained PDF bytes and canonical chunks."""
import copy
import hashlib
from concurrent.futures import ThreadPoolExecutor

import pytest
from fastapi.testclient import TestClient
from pypdf import PdfWriter

from scholar_graph.api import create_app
from scholar_graph.evidence_notes import EvidenceNotes
from scholar_graph.pdf_files import PdfFiles
from test_validation_status import example_bundle


@pytest.fixture
def notes(tmp_path):
    app = create_app(data_dir=tmp_path / 'records')
    bundle = example_bundle()
    pdf = tmp_path / 'source.pdf'
    writer = PdfWriter()
    writer.add_blank_page(width=612, height=792)
    with pdf.open('wb') as stream:
        writer.write(stream)
    paper = bundle['paper_meta']
    paper.update(page_count=1, file_hash=hashlib.sha256(pdf.read_bytes()).hexdigest(),
                 title='Evidence {A} & 50%_test', authors=['Alice Smith', '王明'], doi='10.1234/example', year=2020)
    bundle['chunks'][0].update(page_number=1, text='The encoder consists of 6 layers. This is canonical source text.', bbox=[.1, .1, .8, .3])
    bundle['reference_entries'] = []
    bundle['citation_links'] = []
    app.state.repository.store.paper(bundle)
    PdfFiles(app.state.repository.root).retain(pdf, paper)
    return TestClient(app), app, bundle


def body(bundle, **extra):
    c = bundle['chunks'][0]
    return dict(paper_id=c['paper_id'], chunk_id=c['chunk_id'], page_number=c['page_number'], **extra)


def save(notes, **extra):
    return notes[0].post('/api/v2/notes', json=body(notes[2], **extra))


def test_snapshot_edit_restart_and_frozen_source_preserved(notes):
    client, app, bundle = notes
    folder = app.state.repository.root / 'papers'
    before = {p: p.read_bytes() for p in folder.rglob('*.json')}
    response = save(notes, quote='encoder consists of 6 layers.', annotation='我的判断：需比较其他模型。')
    assert response.status_code == 201, response.text
    note = response.json()['note']
    source = copy.deepcopy(note['source'])
    assert source['quote'] == 'encoder consists of 6 layers.'
    assert note['annotation'].startswith('我的判断') and '我的判断' not in str(source)
    assert source['anchor']['section'] == bundle['chunks'][0]['section_path']
    updated = client.patch('/api/v2/notes/' + note['id'], json={'annotation': '修改后的判断', 'expected_version': 1})
    assert updated.status_code == 200 and updated.json()['source'] == source
    assert updated.json()['human_review'] == 'unrecorded'
    fresh = TestClient(create_app(data_dir=app.state.repository.root))
    item = fresh.get('/api/v2/notes').json()['items'][0]
    assert item['annotation'] == '修改后的判断' and item['source_available'] is True and item['version'] == 2
    assert {p: p.read_bytes() for p in folder.rglob('*.json')} == before


def test_duplicate_never_overwrites_personal_annotation(notes):
    first = save(notes, annotation='保留批注').json()['note']
    response = save(notes, annotation='不能覆盖')
    assert response.status_code == 200 and response.json()['already_saved']
    assert response.json()['note']['id'] == first['id']
    assert response.json()['note']['annotation'] == '保留批注'
    assert notes[0].get('/api/v2/notes').json()['total'] == 1


def test_concurrent_saves_are_one_note(notes):
    _, app, bundle = notes
    service = EvidenceNotes(app.state.workspace)
    c = bundle['chunks'][0]
    with ThreadPoolExecutor(max_workers=4) as pool:
        values = list(pool.map(lambda _: service.save(c['paper_id'], c['chunk_id'], 1), range(8)))
    assert sum(not v['already_saved'] for v in values) == 1
    assert len({v['note']['id'] for v in values}) == 1


@pytest.mark.parametrize('patch', [{'paper_id': 'missing'}, {'chunk_id': 'missing'}, {'page_number': 2},
    {'page_number': 0}, {'page_number': True}, {'quote': 'Fabricated conclusion 42'}, {'quote': ' '},
    {'source': {'quote': 'invented'}}, {'human_review': 'verified'}, {'paper_id': '../escape'}])
def test_invalid_evidence_writes_nothing(notes, patch):
    request = {**body(notes[2]), **patch}
    assert notes[0].post('/api/v2/notes', json=request).status_code in (404, 422)
    assert notes[0].get('/api/v2/notes').json()['total'] == 0


def test_missing_coordinates_or_original_are_rejected(notes, monkeypatch):
    client, app, bundle = notes
    modified = copy.deepcopy(bundle)
    modified['chunks'][0]['bbox'] = None
    with monkeypatch.context() as patch:
        patch.setattr(app.state.repository, 'paper', lambda _: modified)
        assert save(notes).status_code == 422
    PdfFiles(app.state.repository.root).locate(bundle['paper_meta']['id']).unlink()
    assert save(notes).status_code == 404
    assert client.get('/api/v2/notes').json()['total'] == 0


def test_whitespace_quote_returns_actual_original(notes):
    value = save(notes, quote='encoder   consists\nof 6 layers.').json()['note']
    assert value['source']['quote'] == 'encoder consists of 6 layers.'


@pytest.mark.parametrize('extra', [{'source': {}}, {'human_review': 'verified'}, {'paper': {}}])
def test_source_and_review_flags_are_not_editable(notes, extra):
    note = save(notes).json()['note']
    response = notes[0].patch('/api/v2/notes/' + note['id'], json=dict(annotation='new', expected_version=1, **extra))
    assert response.status_code == 422


def test_stale_edit_is_rejected_and_empty_annotation_supported(notes):
    note = save(notes, annotation='initial').json()['note']
    path = '/api/v2/notes/' + note['id']
    assert notes[0].patch(path, json={'annotation': '', 'expected_version': 1}).status_code == 200
    assert notes[0].patch(path, json={'annotation': 'lost update', 'expected_version': 1}).status_code == 422
    assert notes[0].get('/api/v2/notes').json()['items'][0]['annotation'] == ''


def test_order_filter_pagination_and_registry(notes):
    client, _, bundle = notes
    first = save(notes, quote='encoder consists of 6 layers.').json()['note']
    second = save(notes, quote='canonical source text.').json()['note']
    assert client.get('/api/v2/notes?order=oldest&page_size=1').json()['items'][0]['id'] == first['id']
    assert client.get('/api/v2/notes?order=newest&page_size=1').json()['items'][0]['id'] == second['id']
    assert client.get('/api/v2/notes?paper_id=missing').json()['total'] == 0
    assert client.get('/api/v2/notes?order=paper').json()['total'] == 2
    assert client.get('/api/v2/notes?order=bad').status_code == 422
    assert client.get('/api/v2/notes/papers').json()['items'] == [dict(paper_id=bundle['paper_meta']['id'], title=bundle['paper_meta']['title'], count=2)]


def test_export_formats_deduplicate_books_and_keep_judgement_separate(notes):
    client, _, bundle = notes
    save(notes, quote='encoder consists of 6 layers.', annotation='个人推测 <script>alert(1)</script>\n# new section')
    save(notes, quote='canonical source text.')
    md = client.get('/api/v2/notes/export?format=markdown&origin=https://scholar.example').text
    assert md.count('### 原文依据') == 2 and md.count('### 个人批注（个人判断）') == 2
    assert '<script>' not in md and '&lt;script&gt;' in md
    assert '/read/' + bundle['paper_meta']['id'] + '?page=1&chunk=' in md
    assert md.index('个人推测') > md.index('### 个人批注')
    bib = client.get('/api/v2/notes/export?format=bibtex')
    assert bib.status_code == 200 and bib.text.count('@misc{') == 1
    assert r'\{A\} \& 50\%\_test' in bib.text
    assert 'author = {{Alice Smith} and {王明}}' in bib.text
    ris = client.get('/api/v2/notes/export?format=ris')
    assert ris.status_code == 200 and ris.text.count('TY  - GEN') == 1 and ris.text.count('ER  - ') == 1
    assert 'AU  - Alice Smith' in ris.text and 'DO  - 10.1234/example' in ris.text
    assert '个人推测' not in ris.text + bib.text
    assert 'attachment' in bib.headers['content-disposition']


@pytest.mark.parametrize('origin', ['javascript:alert(1)', 'https://a/x', 'https://user:password@a',
    'https://a:bad', 'https://[bad', 'https://a?q=x', 'https://a>x', 'https://a:0'])
def test_bad_export_origin_is_rejected(notes, origin):
    save(notes)
    response = notes[0].get('/api/v2/notes/export', params={'format': 'markdown', 'origin': origin})
    assert response.status_code == 422, response.text


def test_broken_source_is_shown_but_never_exported(notes):
    client, app, bundle = notes
    save(notes)
    PdfFiles(app.state.repository.root).locate(bundle['paper_meta']['id']).unlink()
    assert client.get('/api/v2/notes').json()['items'][0]['source_available'] is False
    for fmt in ['markdown', 'bibtex', 'ris']:
        result = client.get('/api/v2/notes/export', params={'format': fmt, 'origin': 'https://a'})
        assert result.status_code == 422 and '原文已不可定位' in result.json()['message']


def test_empty_export_rejected(notes):
    assert notes[0].get('/api/v2/notes/export?format=ris').status_code == 422


def test_changed_chunk_is_not_exported_as_current_evidence(notes, monkeypatch):
    client, app, bundle = notes
    save(notes)
    modified = copy.deepcopy(bundle)
    modified['chunks'][0]['text'] = 'Different unverified content.'
    monkeypatch.setattr(app.state.repository, 'paper', lambda _: modified)
    assert client.get('/api/v2/notes').json()['items'][0]['source_available'] is False
    assert client.get('/api/v2/notes/export?format=bibtex').status_code == 422


def test_unknown_bibliographic_fields_are_omitted(notes):
    from scholar_graph.note_exports import bibliography
    note = save(notes).json()['note']
    note['paper'].update(title=None, year=None, authors=[], doi=None, arxiv_id=None)
    bib = bibliography([note], 'bibtex')
    ris = bibliography([note], 'ris')
    for field in ['title =', 'year =', 'author =', 'doi =', 'url =']:
        assert field not in bib
    for tag in ['TI  -', 'PY  -', 'AU  -', 'DO  -', 'UR  -']:
        assert tag not in ris
