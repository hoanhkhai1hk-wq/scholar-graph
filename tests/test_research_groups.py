import copy
import json
from concurrent.futures import ThreadPoolExecutor

import pytest
from fastapi.testclient import TestClient

from scholar_graph.api import create_app
from scholar_graph.pdf_files import PdfFiles
from scholar_graph.research_groups import ResearchGroups
from test_evidence_notes import notes, body


def group(notes, name='低资源机器翻译', ids=None):
    response = notes[0].post('/api/v2/groups', json={'name': name,
        'paper_ids': [notes[2]['paper_meta']['id']] if ids is None else ids})
    assert response.status_code == 201, response.text
    return response.json()


def update(notes, value, **patch):
    return notes[0].patch('/api/v2/groups/' + value['id'], json={
        'name': value['name'], 'description': value['description'], 'paper_ids': value['paper_ids'],
        'expected_version': value['version'], **patch})


def test_group_materials_questions_and_notes_survive_restart(notes):
    client, app, bundle = notes
    g = group(notes)
    q = client.post(f'/api/v2/groups/{g["id"]}/questions', json={'text': '编码器有多少层？'})
    assert q.status_code == 201
    note = client.post('/api/v2/notes', json=body(bundle, group_id=g['id'], annotation='个人观点'))
    assert note.status_code == 201
    fresh = TestClient(create_app(data_dir=app.state.repository.root))
    assert fresh.get('/api/v2/groups').json()['items'][0]['paper_ids'] == g['paper_ids']
    assert fresh.get(f'/api/v2/groups/{g["id"]}/questions').json()['items'][0]['text'] == '编码器有多少层？'
    assert fresh.get('/api/v2/notes', params={'group_id': g['id']}).json()['items'][0]['annotation'] == '个人观点'


def test_identical_papers_in_different_groups_have_independent_sessions(notes):
    client = notes[0]
    a, b = group(notes, '主题 A'), group(notes, '主题 B')
    get = lambda g: client.post(f'/api/v2/groups/{g["id"]}/session', json={}).json()
    first, second = get(a), get(b)
    assert first['id'] != second['id'] and get(a)['id'] == first['id']
    notes[1].state.workspace.append_message(first['id'], {'question': '只属于 A', 'status': 'cancelled'})
    assert get(b)['messages'] == [] and get(a)['messages'][0]['question'] == '只属于 A'


def test_material_change_preserves_questions_notes_and_old_scope_session(notes):
    c = notes[0]; a = group(notes)
    before = c.post(f'/api/v2/groups/{a["id"]}/questions', json={'text': '旧问题'}).json()
    n = c.post('/api/v2/notes', json=body(notes[2], group_id=a['id'])).json()['note']
    changed = update(notes, a, paper_ids=[]).json()
    assert c.get(f'/api/v2/groups/{a["id"]}/questions').json()['total'] == 1
    assert c.get('/api/v2/notes', params={'group_id': a['id']}).json()['items'][0]['id'] == n['id']
    assert c.post(f'/api/v2/groups/{a["id"]}/session', json={}).status_code == 422
    restored = update(notes, changed, paper_ids=a['paper_ids']).json()
    assert c.post(f'/api/v2/groups/{restored["id"]}/session', json={}).json()['id'] == before['session_id']


@pytest.mark.parametrize('patch', [{'name': ' '}, {'paper_ids': ['missing']}, {'paper_ids': ['x'] * 11},
    {'paper_ids': ['paper-demo-001'] * 2}, {'sessions': {}}, {'id': 'escape'}])
def test_invalid_group_writes_nothing(notes, patch):
    response = notes[0].post('/api/v2/groups', json={'name': 'test', 'paper_ids': [], **patch})
    assert response.status_code in (404, 422)
    assert notes[0].get('/api/v2/groups').json()['items'] == []


def test_optimistic_edit_and_blank_group(notes):
    g = group(notes, ids=[])
    assert update(notes, g, name='新课题').status_code == 200
    assert update(notes, g, name='过期更新').status_code == 422
    assert notes[0].get('/api/v2/groups/' + g['id']).json()['name'] == '新课题'


def test_note_grouping_is_atomic_and_does_not_accept_other_paper(notes):
    c = notes[0]; empty = group(notes, ids=[])
    response = c.post('/api/v2/notes', json=body(notes[2], group_id=empty['id']))
    assert response.status_code == 422 and c.get('/api/v2/notes').json()['total'] == 0
    assert c.post('/api/v2/notes', json=body(notes[2], group_id='missing')).status_code == 404
    assert c.get('/api/v2/notes').json()['total'] == 0


def test_shared_note_attach_unlink_and_export_scope(notes):
    c = notes[0]; a, b = group(notes, 'a'), group(notes, 'b')
    n = c.post('/api/v2/notes', json=body(notes[2], group_id=a['id'], annotation='共享批注')).json()['note']
    assert c.get('/api/v2/notes', params={'group_id': b['id']}).json()['total'] == 0
    url = f'/api/v2/groups/{b["id"]}/notes/{n["id"]}'
    assert c.post(url, json={}).status_code == 200
    assert c.post(url, json={}).status_code == 200
    assert c.get('/api/v2/notes', params={'group_id': b['id']}).json()['total'] == 1
    exported = c.get('/api/v2/notes/export', params={'format': 'markdown', 'group_id': b['id'], 'origin': 'https://example.com'})
    assert exported.status_code == 200 and '共享批注' in exported.text
    assert c.delete(url).json()['original_note_preserved'] is True
    assert c.get('/api/v2/notes', params={'group_id': b['id']}).json()['total'] == 0
    assert c.get('/api/v2/notes').json()['total'] == 1
    assert c.get('/api/v2/notes', params={'group_id': a['id']}).json()['total'] == 1
    assert c.get('/api/v2/notes/export', params={'format': 'bibtex', 'group_id': b['id']}).status_code == 422


def test_duplicate_collect_can_add_link_without_overwriting_annotation(notes):
    c = notes[0]; a, b = group(notes, 'a'), group(notes, 'b')
    first = c.post('/api/v2/notes', json=body(notes[2], annotation='保留', group_id=a['id'])).json()['note']
    duplicate = c.post('/api/v2/notes', json=body(notes[2], annotation='覆盖', group_id=b['id']))
    assert duplicate.status_code == 200 and duplicate.json()['note']['annotation'] == '保留'
    assert c.get('/api/v2/notes', params={'group_id': b['id']}).json()['items'][0]['id'] == first['id']


def test_concurrent_group_session_creation_is_idempotent(notes):
    g = group(notes); service = ResearchGroups(notes[1].state.workspace)
    with ThreadPoolExecutor(max_workers=4) as pool:
        values = list(pool.map(lambda _: service.open_session(g['id'])['id'], range(8)))
    assert len(set(values)) == 1


def test_material_race_does_not_save_question_to_wrong_scope(notes):
    g = group(notes)
    r = notes[0].post(f'/api/v2/groups/{g["id"]}/questions', json={'text': 'new', 'expected_paper_ids': []})
    assert r.status_code == 422
    assert notes[0].get(f'/api/v2/groups/{g["id"]}/questions').json()['total'] == 0


def test_question_pagination_and_group_isolation(notes):
    c = notes[0]; a, b = group(notes, 'a'), group(notes, 'b')
    for i in range(3):
        assert c.post(f'/api/v2/groups/{a["id"]}/questions', json={'text': f'问题{i}'}).status_code == 201
    assert c.get(f'/api/v2/groups/{a["id"]}/questions?page_size=2').json()['has_next']
    assert c.get(f'/api/v2/groups/{b["id"]}/questions').json()['total'] == 0


def test_matrix_is_exact_source_excerpt_and_unknown_cells_are_empty(notes):
    c, app, bundle = notes
    g = group(notes)
    before = {p: p.read_bytes() for p in (app.state.repository.root / 'papers').rglob('*.json')}
    matrix = c.get(f'/api/v2/groups/{g["id"]}/matrix').json()
    cells = matrix['rows'][0]['cells']
    assert cells['method']['status'] == 'source_excerpt'
    source = cells['method']['citations'][0]
    assert cells['method']['text'] == source['quote'] and source['quote'] in bundle['chunks'][0]['text']
    assert source['location']['bbox'] == bundle['chunks'][0]['bbox']
    for key in ['dataset', 'result', 'limitation']:
        assert cells[key] == dict(status='pending', text=None, citations=[], human_review='unrecorded')
    assert {p: p.read_bytes() for p in before} == before


def test_matrix_missing_original_has_no_filled_cells(notes):
    c, app, bundle = notes; g = group(notes)
    PdfFiles(app.state.repository.root).locate(bundle['paper_meta']['id']).unlink()
    cells = c.get(f'/api/v2/groups/{g["id"]}/matrix').json()['rows'][0]['cells']
    assert all(cell['text'] is None and not cell['citations'] for cell in cells.values())


@pytest.mark.parametrize('text', ['A formula $x=7$ encoder method. This equation has not been verified and must not enter the matrix.', 'No topical match here.'])
def test_matrix_never_guesses_from_formulas_or_unrelated_text(notes, monkeypatch, text):
    c, app, bundle = notes; g = group(notes)
    changed = copy.deepcopy(bundle); changed['chunks'][0]['text'] = text
    monkeypatch.setattr(app.state.repository, 'paper', lambda _: changed)
    cells = c.get(f'/api/v2/groups/{g["id"]}/matrix').json()['rows'][0]['cells']
    assert all(cell['status'] == 'pending' for cell in cells.values())


def test_matrix_does_not_turn_bibliography_into_method(notes, monkeypatch):
    c, app, bundle = notes; g = group(notes)
    changed = copy.deepcopy(bundle); changed['chunks'][0]['section_path'] = ['References']
    monkeypatch.setattr(app.state.repository, 'paper', lambda _: changed)
    cells = c.get(f'/api/v2/groups/{g["id"]}/matrix').json()['rows'][0]['cells']
    assert all(cell['status'] == 'pending' for cell in cells.values())


@pytest.mark.parametrize('text', ['3 Model Architecture', '5.1 Training Data and Batching'])
def test_matrix_headings_are_not_substituted_for_factual_cells(notes, monkeypatch, text):
    c, app, bundle = notes; g = group(notes)
    changed = copy.deepcopy(bundle); changed['chunks'][0]['text'] = text
    monkeypatch.setattr(app.state.repository, 'paper', lambda _: changed)
    cells = c.get(f'/api/v2/groups/{g["id"]}/matrix').json()['rows'][0]['cells']
    assert all(cell['status'] == 'pending' for cell in cells.values())


def test_matrix_missing_paper_metadata_is_pending_row(notes, monkeypatch):
    from scholar_graph.errors import PipelineError
    c, app, _ = notes; g = group(notes)
    def unavailable(_):
        raise PipelineError('PAPER_NOT_FOUND', 'Missing source')
    monkeypatch.setattr(app.state.workspace, 'paper', unavailable)
    r = c.get(f'/api/v2/groups/{g["id"]}/matrix')
    assert r.status_code == 200
    assert all(cell['text'] is None for cell in r.json()['rows'][0]['cells'].values())
