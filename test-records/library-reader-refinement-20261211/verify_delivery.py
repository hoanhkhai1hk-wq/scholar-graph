"""Audit tested source identity and the bounded, read-only corpus used for UI QA."""
from contextlib import closing
import hashlib
import json
from pathlib import Path
import sqlite3
import subprocess
import xml.etree.ElementTree as ET


ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent
SCRATCH = Path('C:/Users/1234/AppData/Local/Temp/scholar-graph-ui-refine-20261211-6wbfhzk8')


def sha(path):
    with Path(path).open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def main():
    before = json.loads((SCRATCH / 'before.json').read_text())
    files = json.loads((SCRATCH / 'changed-files.json').read_text())
    frontend = Path((SCRATCH / 'frontend-runtime-path.txt').read_text().strip())
    sources = []
    for relative in files:
        digest = sha(ROOT / relative)
        item = {'path': relative, 'sha256': digest,
                'regression_checkout_matches': sha(SCRATCH / 'checkout' / relative) == digest,
                'browser_build_checkout_matches': sha(frontend / relative) == digest}
        assert item['regression_checkout_matches'] and item['browser_build_checkout_matches'], item
        sources.append(item)
    protected = [{'path': p, 'unchanged_from_start': sha(ROOT / p) == expected}
                 for p, expected in before['protected'].items()]
    assert all(p['unchanged_from_start'] for p in protected)
    unrelated_diff = subprocess.check_output(
        ['git', 'diff', '--name-only', '--', 'backend', 'contracts', '.env', 'pdf', 'data',
         'frontend/components/RetrievalWorkspace.tsx', 'frontend/components/ResearchChat.tsx'],
        cwd=ROOT, text=True).splitlines()
    assert not unrelated_diff, unrelated_diff
    manifest = json.loads((SCRATCH / 'runtime-manifest.json').read_text(encoding='utf-8'))
    names = ['paper-meta.json', 'chunks.json', 'reference-entries.json', 'citation-links.json']
    corpus = []
    with closing(sqlite3.connect((SCRATCH / 'runtime/original-pdfs/index.sqlite3').resolve().as_uri()
                                + '?mode=ro&immutable=1', uri=True)) as conn:
        originals = {pid: (name, digest) for pid, name, digest in conn.execute(
            'SELECT paper_id,storage_name,sha256 FROM originals')}
    source_pdfs = {sha(p) for p in (ROOT / 'pdf').glob('*.pdf')}
    for entry in manifest:
        source = Path(entry['source_directory'])
        copied = SCRATCH / 'runtime/papers' / entry['paper_id']
        matches = all(json.loads((source / n).read_text(encoding='utf-8')) ==
                      json.loads((copied / n).read_text(encoding='utf-8')) for n in names)
        name, digest = originals[entry['paper_id']]
        pdf_matches = sha(SCRATCH / 'runtime/original-pdfs' / name) == digest and digest in source_pdfs
        assert matches and pdf_matches, entry['paper_id']
        corpus.append({'paper_id': entry['paper_id'], 'four_json_documents_match': matches,
                       'retained_pdf_matches_source_sha256': pdf_matches,
                       'has_text_layer': entry['has_text_layer']})
    counts = {}
    for key, filename in [('regression', 'fast-223.xml'), ('preferences', 'preferences.xml')]:
        suite = ET.parse(OUT / filename).getroot().find('testsuite')
        counts[key] = {k: int(suite.attrib.get(k, 0)) for k in ('tests', 'failures', 'errors', 'skipped')}
        assert counts[key] == {'tests': 223 if key == 'regression' else 5,
                               'failures': 0, 'errors': 0, 'skipped': 0}
    browser = json.loads((OUT / 'browser-sticky-review/acceptance.json').read_text(encoding='utf-8'))
    assert len(browser['results']) == 13 and all(r['passed'] for r in browser['results'])
    assert not browser['pageErrors'] and not browser['modelCallsPerformed']
    report = {'date': '2026-12-11', 'baseline_head': before['head'], 'source_files': sources,
              'protected_files': protected, 'protected_tracked_diff': unrelated_diff,
              'corpus_verification_scope': '22 saved papers, four JSON documents each, and their retained PDFs; not a full before/after snapshot of data/',
              'corpus': corpus, 'tests': counts,
              'browser': {'passed': 13, 'failed': 0, 'fresh_model_calls': False,
                          'authoritative_directory': 'browser-sticky-review'},
              'production_build': 'passed; see frontend-build.log',
              'production_browser_preview': 'not verified: npm run start rejected by automatic approval review with blocked by policy; no detailed reason returned'}
    (OUT / 'manifest.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(json.dumps({'source_files_match_both_test_checkouts': len(sources),
                      'protected_files_unchanged': len(protected),
                      'corpus_json_documents_equal': len(corpus) * len(names),
                      'retained_pdfs_equal': len(corpus), 'tests': counts,
                      'browser_passed': 13}, ensure_ascii=False))


if __name__ == '__main__':
    main()
