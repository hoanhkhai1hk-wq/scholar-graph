"""Join independently verified downloads, then replay and audit all forty citations."""
import datetime
import hashlib
import json
import os
from pathlib import Path
import shutil
import sys
import time

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'backend'))
RUN = ROOT / 'data/item04-recovery-20261209-run'
SUBSET = ROOT / 'data/item04-recovery-20261209-subset'
OUT = ROOT / 'test-records/item04-recovery-20261209'
os.environ.update(SCHOLAR_GRAPH_TRACKING_ENABLED='false', SCHOLAR_GRAPH_GROBID_ENABLED='false',
                  SCHOLAR_GRAPH_DEDUP_MODE='off', SCHOLAR_GRAPH_QA_RETRIEVAL_MODE='lexical',
                  SCHOLAR_GRAPH_QA_MODE='extractive',
                  SCHOLAR_GRAPH_OCR_CACHE_DIR=str(ROOT / 'data/repair-ocr-model-smoke/models/paddlex'),
                  PADDLE_PDX_MODEL_SOURCE='BOS')

from fastapi.testclient import TestClient
from scholar_graph.api import create_app
from scholar_graph.api_repository import ApiRepository
from scholar_graph.arxiv_fetch import ArxivFetcher
from scholar_graph.pdf_files import PdfFiles
from scholar_graph.reference_acquisition import remember_resolution, resolution_key
from scholar_graph.reference_sources import identity_matches
from scholar_graph.text_quality import unusable_text
from scholar_graph.validation import ContractGate


def read(path):
    return json.loads(path.read_text(encoding='utf-8'))


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2), encoding='utf-8')


def copy_folder(source, target):
    if not target.exists():
        shutil.copytree(source, target)


started, previous = time.monotonic(), None
while True:
    task = read(RUN / 'batch-task-latest.json')
    subset_results = [SUBSET / f'reference-{n}.json' for n in (25, 33, 40)]
    for path in subset_results:
        if path.exists() and not read(path)['result']['succeeded']:
            raise SystemExit('SUBSET_FAILED: ' + str(path))
    state = [task['status'], task['progress']['completed_units'], sum(p.exists() for p in subset_results)]
    if state != previous:
        print(json.dumps({'stage': 'waiting_for_real_ocr', 'batch_state': state}, ensure_ascii=False), flush=True)
        previous = state
    if task['status'] not in ('queued', 'running', 'cancelling') and all(p.exists() for p in subset_results):
        break
    if time.monotonic() - started > 3600:
        raise TimeoutError('Real parsing still active; no final success claimed')
    time.sleep(10)

gate = ContractGate()
target = ApiRepository(RUN / 'records', gate)
source = ApiRepository(SUBSET / 'records', gate)
fetcher = ArxivFetcher(target)
write(RUN / 'batch-before-final-replay.json', task)
for path in subset_results:
    item = read(path)
    result, reference = item['result'], item['reference']
    paper_id = result['paper']['id']
    bundle = source.paper(paper_id)
    gate.bundle(bundle)
    copy_folder(source.root / 'papers' / paper_id, target.root / 'papers' / paper_id)
    PdfFiles(target.root).retain(PdfFiles(source.root).locate(paper_id), bundle['paper_meta'])
    for history in (source.root / 'jobs').glob('job-*/parse-status.json'):
        if read(history)[-1]['paper_id'] == paper_id:
            copy_folder(history.parent, target.root / 'jobs' / history.parent.name)
    proof_value = result.get('acquisition_evidence') or result.get('reference_resolution', {}).get('provenance')
    assert isinstance(proof_value, str), 'Recovered publication lacks its original HTTP evidence'
    proof = Path(proof_value).parent
    copy_folder(source.root / proof, target.root / proof)
    remember_resolution(fetcher, reference, result, provenance=proof_value)
    print(json.dumps({'stage': 'merged_verified_publication', 'reference_number': reference['number'],
                      'paper_id': paper_id, 'pages': bundle['paper_meta']['page_count']}, ensure_ascii=False), flush=True)

refs = [r['reference'] for r in read(ROOT / 'data/item04-20261028/reference-plan-before.json')]
by_number = {r['number']: r for r in refs}
seed = refs[0]['paper_id']
with TestClient(create_app(data_dir=target.root)) as client:
    response = client.post(f'/api/v2/papers/{seed}/reference-tasks', json={'reference_numbers': list(range(1, 41))})
    response.raise_for_status()
    final = response.json()
    print(json.dumps({'stage': 'final_40_submitted', 'task_id': final['id']}), flush=True)
    replay_started = time.monotonic()
    previous = None
    while True:
        response = client.get('/api/v2/tasks/' + final['id'])
        response.raise_for_status()
        final = response.json()
        state = (final['status'], final['progress']['completed_units'], final['progress']['label'])
        if state != previous:
            print(json.dumps({'stage': 'final_40_progress', 'task_id': final['id'], 'status': final['status'],
                              'progress': final['progress']}, ensure_ascii=False), flush=True)
            previous = state
        write(RUN / 'batch-40-progress.json', final)
        if final['status'] not in ('queued', 'running', 'cancelling'):
            break
        if time.monotonic() - replay_started > 3600:
            raise TimeoutError('Forty-citation final replay did not finish')
        time.sleep(1)
    write(RUN / 'batch-40-final.json', final)
    assert final['status'] == 'completed', final
    assert final['result']['succeeded_count'] == 40 and final['result']['failed_count'] == 0
    assert final['progress']['completed_units'] == final['progress']['total_units'] == 40

audit = []
all_ids = []
for number, item in enumerate(final['result']['items'], 1):
    assert item['succeeded']
    pid = item['paper']['id']
    bundle = target.paper(pid)
    gate.bundle(bundle)
    raw = PdfFiles(target.root).locate(pid)
    all_ids.append(pid)
    row = {'number': number, 'source_title': by_number[number]['title'], 'paper_id': pid,
           'parsed_title': bundle['paper_meta']['title'], 'sha256': bundle['paper_meta']['file_hash'],
           'pdf_bytes': raw.stat().st_size, 'page_count': bundle['paper_meta']['page_count'],
           'chunk_count': len(bundle['chunks']), 'pdf_hash_verified': True}
    if number in (12, 13, 14, 25, 26, 29, 33, 40):
        assert identity_matches(by_number[number], bundle['paper_meta']), row
        status = target.status(pid)
        assert status['status'] == 'completed' and status['progress'] == 100, status
        assert not any(unusable_text(c['text']) for c in bundle['chunks'])
        saved = read(target.root / 'reference-resolutions' / (resolution_key(by_number[number]) + '.json'))
        trace_path = target.root / saved['provenance']
        trace = read(trace_path)
        downloads = [r for r in trace['attempts'] if r.get('stage') == 'public_pdf' and
                     r.get('http_status') == 200 and r.get('sha256') == row['sha256']]
        assert downloads, 'No real successful PDF request for reference ' + str(number)
        row.update(parse_status=status['status'], progress=status['progress'], pdf_url=downloads[-1]['url'],
                   trace_file=str(trace_path.relative_to(ROOT)),
                   provider_http_statuses=[{'stage': r['stage'], 'status': r['http_status'], 'url': r['url']}
                                           for r in trace['attempts'] if r.get('http_status')],
                   resolution_proof=[r for r in trace['attempts'] if r['stage'] in (
                       'publication_identity', 'author_index_identity', 'pdf_identity', 'pdf_font_encoding_ocr')],
                   old_error=next(r['error'] for r in read(ROOT / 'test-records/item04-20261028/remaining-references.json') if r['number'] == number))
    audit.append(row)
assert len(all_ids) == len(set(all_ids)) == 40
summary = {'checked_at_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
           'scope': 'real_public_HTTP_and_real_parser_in_isolated_local_library',
           'before_obtained': 32, 'after_obtained': 40, 'historical_verified_reused': 32,
           'newly_downloaded_and_parsed_this_recovery': 8,
           'final_batch': {'task_id': final['id'], 'status': final['status'],
                           'succeeded_count': 40, 'failed_count': 0,
                           'already_present_on_final_replay': final['result']['duplicate_count'],
                           'elapsed_seconds': round(time.monotonic() - replay_started, 2)},
           'library_papers_including_seed': len(target.papers()), 'references': audit}
write(OUT / 'recovery-audit.json', summary)
write(OUT / 'eight-reference-diagnosis.json', [r for r in audit if r['number'] in (12, 13, 14, 25, 26, 29, 33, 40)])
print(json.dumps({k: v for k, v in summary.items() if k != 'references'}, ensure_ascii=False, indent=2), flush=True)
