"""Reproduce comparisons from read-only local samples in an isolated temporary store.

Run with the project venv; arguments: --source-root PATH --output PATH.
No network, original-record writes, or original SQLite connections that create WAL.
"""
import argparse
from contextlib import closing
import hashlib
import json
import os
from pathlib import Path
import sqlite3
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'backend'))
from fastapi.testclient import TestClient
from scholar_graph.api import create_app
from scholar_graph.reference_identity import recover_reference_fields


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--source-root', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    os.environ.update(SCHOLAR_GRAPH_TRACKING_ENABLED='false', SCHOLAR_GRAPH_DEDUP_MODE='off',
                      SCHOLAR_GRAPH_QA_MODE='extractive', SCHOLAR_GRAPH_GROBID_ENABLED='false')
    library = args.source_root / 'data/workbench-review/records'
    database = library / 'workspace.sqlite3'
    wal = Path(str(database) + '-wal')
    assert not wal.exists() or wal.stat().st_size == 0, 'Live WAL: do not inspect a potentially stale snapshot'
    with closing(sqlite3.connect(database.resolve().as_uri() + '?mode=ro&immutable=1', uri=True)) as con:
        changes = {pid: json.loads(raw) for pid, raw in con.execute("select id,value from records where kind='paper'")}
    ids = ['paper-bdfaa68d8984f0dc02beaca527b76f207d99b666d31d1da728ee0728182df697',
           'paper-e9a0d3128767db616085dc0f4e6e455e672e89af823e8ed1282793682787395a']
    isolated = Path(tempfile.mkdtemp(prefix='scholar-graph-metadata-comparison-'))
    app = create_app(data_dir=isolated)
    before_hashes = {str(database): digest(database)}
    examples = []
    for pid in ids:
        directory = library / 'papers' / pid
        paths = {key: directory / name for key, name in [('paper_meta', 'paper-meta.json'),
            ('chunks', 'chunks.json'), ('reference_entries', 'reference-entries.json'), ('citation_links', 'citation-links.json')]}
        before_hashes.update({str(p): digest(p) for p in paths.values()})
        bundle = {key: json.loads(path.read_text(encoding='utf-8')) for key, path in paths.items()}
        app.state.repository.store.paper(bundle)
        if changes.get(pid):
            app.state.workspace.put('paper', pid, changes[pid])
        examples.append({'paper_id': pid, 'paper_title': bundle['paper_meta']['title'],
                         'before_abstract': changes.get(pid, {}).get('metadata', {}).get('abstract', bundle['paper_meta']['abstract']),
                         'before_references': bundle['reference_entries']})
    with TestClient(app) as client:
        for example in examples:
            pid = example['paper_id']
            response = client.get(f'/api/v2/papers/{pid}/reading')
            assert response.status_code == 200, response.text
            value = response.json()
            example['paper_title'] = value['paper']['title'] or pid
            example['after_abstract'] = value['paper']['abstract']
            example['reference_changes'] = [{'number': before['number'], 'ref_id': before['ref_id'],
                'before': before, 'after': after} for before, after in zip(example.pop('before_references'), value['references'])
                if before != after]
            example['remaining_missing_titles'] = sum(not (ref.get('title') or '').strip() for ref in value['references'])
            assert len(example['after_abstract']) < len(example['before_abstract'])
            assert example['before_abstract'].startswith(example['after_abstract'])
            assert 'Equal contribution' not in example['after_abstract']
            # Scientific measurements and genuine code links survive cleanup.
            if '41.8' in example['before_abstract']:
                assert '41.8' in example['after_abstract'] and '28.4' in example['after_abstract']
            if 'https://github.com/microsoft/LoRA.' in example['before_abstract']:
                assert example['after_abstract'].endswith('https://github.com/microsoft/LoRA.')
            view = client.get(f'/api/v2/papers/{pid}').json()
            assert view['paper']['abstract'] == example['after_abstract']
    # A second local corpus exercises three old native/scanned Attention versions.
    corpus_rows = []
    for path in sorted((args.source_root / 'data/workbench-runtime/records/papers').glob('*/reference-entries.json')):
        before = json.loads(path.read_text(encoding='utf-8'))
        if not any(not (ref.get('title') or '').strip() for ref in before):
            continue
        chunks_path = path.with_name('chunks.json')
        before_hashes.update({str(p): digest(p) for p in (path, chunks_path)})
        after = recover_reference_fields(before, json.loads(chunks_path.read_text(encoding='utf-8')))
        corpus_rows.append({'paper_id': path.parent.name,
            'missing_before': sum(not (r.get('title') or '').strip() for r in before),
            'missing_after': sum(not (r.get('title') or '').strip() for r in after),
            'changed': [{'number': a['number'], 'before': a['title'], 'after': b['title']}
                        for a, b in zip(before, after) if a['title'] != b['title']]})
    assert all(digest(Path(path)) == sha for path, sha in before_hashes.items())
    result = {'scope': 'Local saved records and metadata overlays; not a cloud deployment check',
              'source_library': str(library), 'isolated_runtime': str(isolated),
              'summary': {'review_titles_recovered': sum(len(e['reference_changes']) for e in examples),
                  'review_remaining_missing': sum(e['remaining_missing_titles'] for e in examples),
                  'abstracts_cleaned': len(examples),
                  'runtime_missing_before': sum(r['missing_before'] for r in corpus_rows),
                  'runtime_missing_after': sum(r['missing_after'] for r in corpus_rows)},
              'examples': examples, 'additional_local_corpus': corpus_rows,
              'original_files_unchanged': True, 'source_sha256': before_hashes}
    args.output.mkdir(parents=True, exist_ok=True)
    (args.output / 'before-after.json').write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    lines = [json.dumps(result['summary'], ensure_ascii=False), 'Original source JSON and SQLite hashes: unchanged']
    for e in examples:
        lines += [e['paper_title'], f"abstract chars: {len(e['before_abstract'])} -> {len(e['after_abstract'])}",
                  'after abstract tail: ' + e['after_abstract'][-180:],
                  'removed author-note start: ' + e['before_abstract'][len(e['after_abstract']):][:180]]
        lines += [f"ref [{r['number']}]: {r['before']['title']!r} -> {r['after']['title']}" for r in e['reference_changes']]
    (args.output / 'before-after.log').write_text('\n'.join(lines) + '\n', encoding='utf-8')
    print(json.dumps(result['summary'], ensure_ascii=False))
    print('Original source JSON and SQLite hashes: unchanged')


if __name__ == '__main__':
    main()
