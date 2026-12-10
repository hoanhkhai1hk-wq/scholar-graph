"""Read real saved papers into an isolated UI verification library; no source writes."""
import argparse
from contextlib import closing
import hashlib
import json
from pathlib import Path
import sqlite3
import sys


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--source', type=Path, required=True)
    parser.add_argument('--runtime', type=Path, required=True)
    args = parser.parse_args()
    sys.path.insert(0, str(args.source / 'backend'))
    from scholar_graph.api_repository import ApiRepository
    from scholar_graph.validation import ContractGate
    from scholar_graph.workspace import Workspace
    from scholar_graph.pdf_files import PdfFiles
    repository = ApiRepository(args.runtime, ContractGate())
    workspace = Workspace(repository)
    files = PdfFiles(args.runtime)
    pdfs = {}
    for p in (args.source / 'pdf').glob('*.pdf'):
        pdfs[hashlib.sha256(p.read_bytes()).hexdigest()] = p
    source = args.source / 'data/workbench-review/records'
    db = source / 'workspace.sqlite3'
    wal = Path(str(db) + '-wal')
    assert not wal.exists() or wal.stat().st_size == 0, 'Cannot inspect live WAL as a static snapshot'
    with closing(sqlite3.connect(db.resolve().as_uri() + '?mode=ro&immutable=1', uri=True)) as connection:
        overlays = {pid: json.loads(raw) for pid, raw in connection.execute("select id,value from records where kind='paper'")}
    directories = list((source / 'papers').iterdir())
    scan = args.source / 'data/workbench-runtime/records/papers/paper-64094fe169dd4ff454f579e9f197298df1c118c24b71b1f1ca8bb218c9e4801d'
    if scan.is_dir():
        directories.append(scan)
    summaries = []
    for directory in directories:
        if not directory.is_dir():
            continue
        mapping = {'paper_meta': 'paper-meta.json', 'chunks': 'chunks.json',
                   'reference_entries': 'reference-entries.json', 'citation_links': 'citation-links.json'}
        bundle = {key: json.loads((directory / name).read_text(encoding='utf-8')) for key, name in mapping.items()}
        paper = bundle['paper_meta']
        repository.store.paper(bundle)
        if paper['id'] in overlays:
            workspace.put('paper', paper['id'], overlays[paper['id']])
        pdf = pdfs.get(paper['file_hash'])
        if pdf:
            files.retain(pdf, paper)
        candidates = [chunk for chunk in bundle['chunks'] if chunk.get('bbox') and
                      ('encoder is composed' in chunk['text'].lower() or 'n = 6' in chunk['text'].lower())]
        summaries.append({'paper_id': paper['id'], 'title': workspace.paper(paper['id'])['paper']['title'],
            'has_text_layer': paper['has_text_layer'], 'original_retained': bool(pdf),
            'source_directory': str(directory),
            'evidence': [{'chunk_id': c['chunk_id'], 'page_number': c['page_number'], 'bbox': c['bbox'], 'text': c['text']} for c in candidates[:2]]})
    (args.runtime.parent / 'runtime-manifest.json').write_text(json.dumps(summaries, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(json.dumps({'papers': len(summaries), 'originals_retained': sum(p['original_retained'] for p in summaries),
        'scanned': sum(not p['has_text_layer'] for p in summaries), 'runtime': str(args.runtime)}, ensure_ascii=False))


if __name__ == '__main__':
    main()
