"""Verify current-source identity, protected files and final evidence counts."""
import hashlib
import json
from pathlib import Path
import subprocess
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent
TEMP = Path('D:/AI_Workspace/Temp/scholar-graph-notes-20261211-fzu39j96')


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


before = json.loads((TEMP / 'before.json').read_text(encoding='utf-8'))
paths = json.loads((TEMP / 'changed-files.json').read_text())
sources = []
for name in paths:
    assert sha(ROOT / name) == sha(TEMP / 'checkout' / name), name
    sources.append({'path': name, 'sha256': sha(ROOT / name), 'tested_checkout_identical': True})
protected = [{'path': name, 'unchanged': sha(ROOT / name) == value} for name, value in before['protected'].items()]
assert all(p['unchanged'] for p in protected)
untouched = ['contracts', 'pdf', 'data', 'frontend/components/LayoutViewer.tsx',
             'backend/scholar_graph/evidence_location.py', 'backend/scholar_graph/rank_fusion.py']
assert not subprocess.check_output(['git', 'diff', '--name-only', '--', *untouched], cwd=ROOT).strip()
tests = {}
for name, count in [('fast-223', 223), ('notes-unit', 33)]:
    suite = ET.parse(OUT / (name + '.xml')).getroot().find('testsuite')
    tests[name] = {k: int(suite.attrib.get(k, 0)) for k in ('tests', 'failures', 'errors', 'skipped')}
    assert tests[name] == dict(tests=count, failures=0, errors=0, skipped=0)
old = ET.parse(ROOT / 'test-records/library-reader-refinement-20261211/publish-fast-223.xml').getroot().find('testsuite')
fresh = ET.parse(OUT / 'fast-223.xml').getroot().find('testsuite')
ids = lambda suite: [(c.attrib['classname'], c.attrib['name']) for c in suite.findall('testcase')]
assert ids(old) == ids(fresh)
browser = json.loads((OUT / 'browser-final/acceptance.json').read_text(encoding='utf-8'))
assert len(browser['results']) == 12 and all(r['passed'] for r in browser['results']) and not browser['errors']
mobile = json.loads((OUT / 'mobile-save-confirmation.json').read_text(encoding='utf-8'))
assert mobile['passed'] and mobile['savedAfterReload'] and mobile['httpStatus'] == 200
corpus = json.loads((TEMP / 'runtime-manifest.json').read_text(encoding='utf-8'))
for entry in corpus:
    for name in ['paper-meta.json', 'chunks.json', 'reference-entries.json', 'citation-links.json']:
        assert json.loads((Path(entry['source_directory']) / name).read_text(encoding='utf-8')) == json.loads((TEMP / 'runtime/papers' / entry['paper_id'] / name).read_text(encoding='utf-8'))
result = {'date': '2026-12-11', 'baseline_head': before['head'], 'sources': sources,
          'protected_files': protected, 'tests': tests, 'fast_223_case_identities_unchanged': True,
          'browser': {'passed': 12, 'failed': 0, 'directory': 'browser-final', 'fresh_model_calls': False},
          'mobile_save_confirmation': mobile, 'production_build': 'passed; frontend-build.log',
          'bounded_corpus_check': {'papers': len(corpus), 'frozen_json_documents_match': len(corpus) * 4,
                                    'not_full_original_data_tree_snapshot': True},
          'git_commit_or_push_performed_for_this_feature': False}
(OUT / 'manifest.json').write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print(json.dumps({'source_files_identical': len(sources), 'protected_files_unchanged': len(protected),
                  'tests': tests, 'browser_passed': 12, 'mobile_save_confirmed': True}, ensure_ascii=False))
