"""Legacy metadata display fixes; no external services or frozen-record writes."""
import copy
import json
from pathlib import Path
import shutil
import subprocess

from fastapi.testclient import TestClient
import pytest

from scholar_graph.api import create_app
from scholar_graph.front_matter import local_front_matter
from scholar_graph.grobid import clean_abstract
from scholar_graph.reference_identity import recover_reference_fields
from test_validation_status import example_bundle


def legacy_bundle():
    bundle = example_bundle()
    ref = bundle['reference_entries'][0]
    ref.update(title=None, authors=[], year=None, venue=None, doi=None, arxiv_id=None)
    chunk = copy.deepcopy(bundle['chunks'][0])
    chunk.update(chunk_id='bibliography', section_path=['References'], heading_1='References',
                 heading_2=None, heading_3=None,
                 text=f"[{ref['number']}] Alice Smith. A Grounded Research Method. Example Journal, 2024. doi:10.5555/method")
    bundle['chunks'].append(chunk)
    return bundle


def test_missing_title_recovers_from_source_without_mutating_input():
    bundle = legacy_bundle()
    before = copy.deepcopy(bundle)
    result = recover_reference_fields(bundle['reference_entries'], bundle['chunks'])
    assert result[0]['title'] == 'A Grounded Research Method'
    assert result[0]['authors'] == ['Alice Smith'] and result[0]['year'] == 2024
    assert result[0]['doi'] == '10.5555/method'
    assert result[0]['ref_id'] == before['reference_entries'][0]['ref_id']
    assert bundle == before


@pytest.mark.parametrize('damage', ['missing_source', 'duplicate_source', 'doi_conflict', 'year_conflict', 'author_conflict'])
def test_ambiguous_source_never_fills_a_title(damage):
    bundle = legacy_bundle()
    ref = bundle['reference_entries'][0]
    if damage == 'missing_source':
        bundle['chunks'].pop()
    elif damage == 'duplicate_source':
        bundle['chunks'].append({**bundle['chunks'][-1], 'chunk_id': 'other-reference'})
    else:
        ref.update({'doi_conflict': {'doi': '10.5555/other'}, 'year_conflict': {'year': 2023},
                    'author_conflict': {'authors': ['Bob Jones']}}[damage])
    assert recover_reference_fields(bundle['reference_entries'], bundle['chunks']) == bundle['reference_entries']


def test_known_title_and_identifiers_remain_authoritative():
    bundle = legacy_bundle()
    ref = bundle['reference_entries'][0]
    ref.update(title='Manually verified title', doi='10.5555/manual')
    assert recover_reference_fields(bundle['reference_entries'], bundle['chunks'])[0] == ref
    ref.update(title='  ', doi='10.5555/method', authors=['A. Smith'])
    result = recover_reference_fields(bundle['reference_entries'], bundle['chunks'])[0]
    assert result['title'] == 'A Grounded Research Method'
    assert result['authors'] == ['A. Smith']


def test_question_title_excludes_conference_venue():
    bundle = legacy_bundle()
    number = bundle['reference_entries'][0]['number']
    bundle['chunks'][-1]['text'] = (f'[{number}] Łukasz Kaiser and Samy Bengio. '
        'Can active memory replace attention? In Advances in Neural Information Processing Systems, (NIPS), 2016.')
    result = recover_reference_fields(bundle['reference_entries'], bundle['chunks'])[0]
    assert result['title'] == 'Can active memory replace attention?'
    assert result['venue'].startswith('In Advances in Neural Information Processing Systems')


@pytest.mark.parametrize('suffix', ['* Equal contribution. Listing order is random.',
    '† Work performed while at Google Brain.', '‡ Work was done during an internship.',
    '∗ These authors contributed equally.', '¹ Corresponding author: Alice Smith.',
    '[^note] 通讯作者：张三。'])
def test_explicit_author_footnote_tail_is_removed(suffix):
    assert clean_abstract('We obtain 28.4 BLEU with eight GPUs.' + suffix) == 'We obtain 28.4 BLEU with eight GPUs.'


@pytest.mark.parametrize('text', [None, '', 'We define x*y and x², with cm² and H†.',
    'We improve by 2% [1] and 0.5 ± 0.1, with p < 0.05.',
    'Our code is at https://github.com/OpenAI/CLIP.',
    'Work performed by the model improves accuracy.', 'An asterisk* indicates significance.'])
def test_scientific_content_is_preserved(text):
    assert clean_abstract(text) == text


def test_explicit_markdown_markers_are_filtered_without_losing_body():
    assert clean_abstract('A result[^1] improves accuracy[^source].\n[^1]: Author affiliation.') == 'A result improves accuracy.'


def test_first_page_recovery_filters_merged_notes():
    bundle = example_bundle()
    bundle['paper_meta']['abstract'] = None
    template = bundle['chunks'][0]
    body = 'A scientific result with 28.4 BLEU is reported and can be verified. ' * 3
    bundle['chunks'] = [{**template, 'chunk_id': str(i), 'section_path': [],
                         'heading_1': None, 'heading_2': None, 'heading_3': None, 'text': text,
                         'bbox': [.2, y, .8, y+.02]} for i, (y, text) in enumerate([
                             (.3, 'Abstract'), (.4, body + '* Equal contribution. Author notes.'),
                             (.7, '1 Introduction')])]
    assert local_front_matter(bundle)[0]['abstract'] == body.strip()


def test_v2_reading_plan_and_metadata_clean_legacy_records_but_v1_and_files_stay_frozen(tmp_path):
    app = create_app(data_dir=tmp_path)
    bundle = legacy_bundle()
    body = 'We obtain 28.4 BLEU.'
    bundle['paper_meta']['abstract'] = body + '* Equal contribution. Author notes.'
    directory = app.state.repository.store.paper(bundle)
    before = {p.name: p.read_bytes() for p in directory.glob('*.json')}
    pid = bundle['paper_meta']['id']
    with TestClient(app) as client:
        for _ in range(2):  # cached reading must retain the same recovered values
            reading = client.get(f'/api/v2/papers/{pid}/reading').json()
            assert reading['references'][0]['title'] == 'A Grounded Research Method'
            assert reading['paper']['abstract'] == body
        view = client.get(f'/api/v2/papers/{pid}').json()
        assert view['paper']['abstract'] == body
        assert view['original']['abstract'] == bundle['paper_meta']['abstract']
        assert client.get(f'/api/v1/papers/{pid}').json() == bundle['paper_meta']
        plan = client.get(f'/api/v2/papers/{pid}/reference-plan').json()
        assert plan[0]['reference']['title'] == 'A Grounded Research Method'
        assert app.state.repository.paper(pid)['reference_entries'] == bundle['reference_entries']
        assert reading['chunks'][0]['text'] == bundle['chunks'][0]['text']
    assert {p.name: p.read_bytes() for p in directory.glob('*.json')} == before


def test_frontend_fallback_order_and_reference_data_are_unchanged():
    root = Path(__file__).resolve().parents[1]
    node = shutil.which('node')
    assert node, 'Node is required to verify the real frontend label helper'
    script = r'''
const fs=require('fs'),ts=require('./frontend/node_modules/typescript'),assert=require('node:assert/strict');
const moduleView={exports:{}};
new Function('exports',ts.transpileModule(fs.readFileSync('frontend/lib/reference-label.ts','utf8'),
  {compilerOptions:{module:ts.ModuleKind.CommonJS}}).outputText)(moduleView.exports);
const label=moduleView.exports.referenceLabel;
const cases=[
 [{title:'  Actual title  ',arxiv_id:'1706.03762'},'Actual title'],
 [{title:' ',arxiv_id:'1706.03762v7',doi:'10.5555/test'},'arXiv: 1706.03762v7'],
 [{title:null,doi:'https://doi.org/10.5555/test'},'DOI: 10.5555/test'],
 [{authors:['Alice Smith'],year:2024,venue:'Journal'},'Alice Smith · 2024 · Journal（题名待核对）'],
 [{},'参考文献信息待核对']];
for(const [reference,expected] of cases){const before=JSON.stringify(reference);assert.equal(label(reference),expected);assert.equal(JSON.stringify(reference),before);}
console.log('5 frontend fallback cases passed');
'''
    result = subprocess.run([node, '-e', script], cwd=root, capture_output=True, encoding='utf-8')
    assert result.returncode == 0, result.stdout + result.stderr
