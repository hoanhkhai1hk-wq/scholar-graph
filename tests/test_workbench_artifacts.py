import copy
import json

from fastapi.testclient import TestClient
import pytest
from scholar_graph.api import create_app
from scholar_graph.author_metadata import source_author_profiles
from scholar_graph.workspace_charts import make_chart, preview
from scholar_graph.errors import PipelineError
from test_validation_status import example_bundle


def test_author_contacts_do_not_share_an_unproven_institution():
    bundle = example_bundle(); source = bundle['chunks'][0]
    bundle['chunks'] = [{**source, 'chunk_id': 'contacts', 'page_number': 1,
        'text': 'Alice Smith ∗ Google Brain alice@google.com Bob Chen ∗ University of Toronto bob@utoronto.ca',
        'bbox': [.1, .1, .3, .3]}]
    profiles = source_author_profiles(bundle, ['Alice Smith', 'Google Brain', 'Bob Chen'])
    assert [p['name'] for p in profiles] == ['Alice Smith', 'Bob Chen']
    assert profiles[0]['institutions'] == ['Google Brain']
    assert profiles[1]['institutions'] == ['University of Toronto']
    assert profiles[0]['emails'] == ['alice@google.com']


def test_csv_preview_and_radar_are_real_and_traceable():
    raw = b'name,a,b,c\nfirst,1,2,3\nsecond,2,4,6\nthird,4,8,12\n'
    assert preview(raw)['total_rows'] == 3
    value = make_chart(raw, 'radar3d', ['a', 'b', 'c'], 'name')
    assert value['image'].startswith('data:image/png;base64,iVBOR')
    assert value['data_table']['rows'][2]['values']['c'] == 12
    assert len(value['numeric_checks']) == 9
    assert all(c['shape'] == 'accelerating' for c in value['captions'])
    assert value['captions'][0]['csv_anchors'][-1]['row_number'] == 4


def test_radar_does_not_silently_accept_negative_values():
    with pytest.raises(PipelineError, match='非负'):
        make_chart(b'a,b,c\n1,-2,3\n2,4,6\n', 'radar3d', ['a', 'b', 'c'])


def test_optional_service_boundary_and_demo_root_are_enforced(tmp_path, monkeypatch):
    monkeypatch.setenv('SG_SERVICE_TOKEN', 'unit-test-internal-token')
    client = TestClient(create_app(data_dir=tmp_path / 'personal'))
    assert client.get('/api/v2/system').status_code == 401
    assert client.get('/api/v2/system', headers={'x-scholargraph-service': 'unit-test-internal-token'}).status_code == 200
    monkeypatch.setenv('SG_DEMO_MODE', 'true')
    with pytest.raises(ValueError, match='Public demo'):
        create_app(data_dir=tmp_path / 'module-one')


def test_reference_plan_uses_local_occurrences_and_rejects_unknown_numbers(tmp_path):
    app = create_app(data_dir=tmp_path / 'records'); bundle = example_bundle(); app.state.repository.store.paper(bundle)
    client = TestClient(app); pid = bundle['paper_meta']['id']
    plan = client.get(f'/api/v2/papers/{pid}/reference-plan').json()
    assert all(row['importance'] == len(row['citation_chunks']) for row in plan)
    assert client.post(f'/api/v2/papers/{pid}/reference-tasks', json={'reference_numbers': [9999]}).status_code == 422
