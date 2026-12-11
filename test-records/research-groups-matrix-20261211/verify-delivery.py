import hashlib
import json
from pathlib import Path
import subprocess
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent
TEMP = Path('D:/AI_Workspace/Temp/scholar-groups-20261211-ee4ntgph')


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


before = json.loads((TEMP / 'before.json').read_text(encoding='utf-8'))
sources = []
for name in json.loads((TEMP / 'changed-files.json').read_text()):
    assert sha(ROOT / name) == sha(TEMP / 'checkout' / name), name
    sources.append(dict(path=name, sha256=sha(ROOT / name), tested_checkout_identical=True))
protected = [{'path': p, 'unchanged': sha(ROOT / p) == digest} for p, digest in before['protected'].items()]
assert all(v['unchanged'] for v in protected)
assert not subprocess.check_output(['git', 'diff', '--name-only', '--', 'contracts', 'pdf', 'data',
    'backend/scholar_graph/workspace_research.py', 'backend/scholar_graph/rank_fusion.py',
    'backend/scholar_graph/evidence_location.py', 'frontend/components/LayoutViewer.tsx'], cwd=ROOT).strip()
tests = {}
for name, expected in [('fast-223', 223), ('related', 57)]:
    suite = ET.parse(OUT / (name + '.xml')).getroot().find('testsuite')
    tests[name] = {key: int(suite.attrib.get(key, 0)) for key in ['tests', 'failures', 'errors', 'skipped']}
    assert tests[name] == dict(tests=expected, failures=0, errors=0, skipped=0)
previous = ET.parse(ROOT / 'test-records/evidence-notes-export-20261211/publish-fast-223.xml').getroot().find('testsuite')
fresh = ET.parse(OUT / 'fast-223.xml').getroot().find('testsuite')
ids = lambda s: [(c.attrib['classname'], c.attrib['name']) for c in s.findall('testcase')]
assert ids(previous) == ids(fresh)
browser = json.loads((OUT / 'browser-layout-final/acceptance.json').read_text(encoding='utf-8'))
assert len(browser['results']) == 10 and all(r['passed'] for r in browser['results']) and not browser['errors']
matrix = json.loads((OUT / 'browser-layout-final/matrix.json').read_text(encoding='utf-8'))
filled = 0
for row in matrix['rows']:
    chunks = json.loads((TEMP / 'runtime/papers' / row['paper']['id'] / 'chunks.json').read_text(encoding='utf-8'))
    lookup = {c['chunk_id']: c for c in chunks}
    for cell in row['cells'].values():
        if cell['text'] is None:
            assert cell['status'] == 'pending' and not cell['citations']
            continue
        assert cell['citations'] and cell['text'] == cell['citations'][0]['quote']
        for source in cell['citations']:
            c = lookup[source['anchor']['chunk_id']]
            assert source['quote'] in c['text'] and source['location']['bbox'] == c['bbox']
        filled += 1
corpus = json.loads((TEMP / 'runtime-manifest.json').read_text(encoding='utf-8'))
for row in corpus:
    for name in ['paper-meta.json', 'chunks.json', 'reference-entries.json', 'citation-links.json']:
        assert json.loads((Path(row['source_directory']) / name).read_text(encoding='utf-8')) == json.loads((TEMP / 'runtime/papers' / row['paper_id'] / name).read_text(encoding='utf-8'))
result = {'date': '2026-12-11', 'baseline_head': before['head'], 'sources': sources, 'protected': protected,
          'tests': tests, 'fast_case_identities_unchanged': True,
          'browser': {'passed': 10, 'failed': 0, 'directory': 'browser-layout-final'},
          'matrix': {'real_paper_rows': len(matrix['rows']), 'verified_nonempty_cells': filled,
                     'cell_mode': 'source excerpts, semantic categorization not manually reviewed'},
          'data_scope': {'copied_real_papers': len(corpus), 'frozen_json_documents_match': len(corpus) * 4,
                         'not_full_original_data_tree_snapshot': True},
          'model_calls_performed': False, 'production_build': 'passed', 'commit_push_deploy_performed': False}
distinct = json.loads((OUT / 'distinct-study-matrix.json').read_text(encoding='utf-8'))
assert distinct['passed'] and len({p['title'] for p in distinct['papers']}) == 2
for row in distinct['matrix']['rows']:
    chunks = json.loads((TEMP / 'runtime/papers' / row['paper']['id'] / 'chunks.json').read_text(encoding='utf-8'))
    lookup = {c['chunk_id']: c for c in chunks}
    for cell in row['cells'].values():
        for source in cell['citations']:
            assert source['anchor']['paper_id'] == row['paper']['id']
            assert source['quote'] in lookup[source['anchor']['chunk_id']]['text']
result['distinct_studies_supplement'] = {'passed': True, 'independent_studies': 2,
                                         'verified_nonempty_cells': distinct['filled'], 'pending_cells': distinct['pending']}
(OUT / 'manifest.json').write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print(json.dumps({'source_files': len(sources), 'protected': len(protected), 'tests': tests,
                  'browser_passed': 10, 'verified_matrix_cells': filled}, ensure_ascii=False))
