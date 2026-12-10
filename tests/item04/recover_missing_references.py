"""Replay all 40 real citations through the acquisition task, in an isolated library.

The previous 32 PDFs are hash-checked and reused explicitly. The missing eight
must be obtained through actual public HTTP requests and the real parser/OCR.
"""
import datetime
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import sys
import time

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'backend'))
parser = argparse.ArgumentParser()
parser.add_argument('--run-root', default='data/item04-recovery-20261209-run')
arguments = parser.parse_args()
RUN = (ROOT / arguments.run_root).resolve()
EVIDENCE = ROOT / 'test-records/item04-recovery-20261209'
os.environ.update(SCHOLAR_GRAPH_GROBID_ENABLED='false', SCHOLAR_GRAPH_TRACKING_ENABLED='false',
                  SCHOLAR_GRAPH_QA_RETRIEVAL_MODE='lexical', SCHOLAR_GRAPH_RETRIEVAL_MODE='lexical',
                  SCHOLAR_GRAPH_DEDUP_MODE='off', SCHOLAR_GRAPH_QA_MODE='extractive',
                  SCHOLAR_GRAPH_OCR_CACHE_DIR=str(ROOT / 'data/repair-ocr-model-smoke/models/paddlex'),
                  PADDLE_PDX_MODEL_SOURCE='BOS')

from fastapi.testclient import TestClient
from scholar_graph.api import create_app
from scholar_graph.api_repository import ApiRepository
from scholar_graph.arxiv_fetch import ArxivFetcher
from scholar_graph.pdf_files import PdfFiles
from scholar_graph.reference_acquisition import remember_resolution
from scholar_graph.validation import ContractGate


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2), encoding='utf-8')


old = ROOT / 'data/item04-20261028/records'
source = ApiRepository(old, ContractGate())
records = RUN / 'records'
records.mkdir(parents=True, exist_ok=True)
repository = ApiRepository(records, ContractGate())
fetcher = ArxivFetcher(repository)
historical = json.loads((ROOT / 'test-records/item04-20261028/batch-one-click-final.json').read_text(encoding='utf-8'))
plan = json.loads((ROOT / 'data/item04-20261028/reference-plan-before.json').read_text(encoding='utf-8'))
refs = [row['reference'] for row in plan]
seed = refs[0]['paper_id']
successes = historical['result']['succeeded']
missing = {r['number'] for r in refs if r['title'] not in {s['filename'] for s in successes}}
assert len(refs) == 40 and len(successes) == 32 and missing == {12, 13, 14, 25, 26, 29, 33, 40}
copied = []
for paper_id in dict.fromkeys([seed] + [s['paper_id'] for s in successes]):
    bundle = source.paper(paper_id)
    destination = records / 'papers' / paper_id
    if not destination.exists():
        shutil.copytree(old / 'papers' / paper_id, destination)
    raw = PdfFiles(old).locate(paper_id)
    PdfFiles(records).retain(raw, bundle['paper_meta'])
    copied.append({'paper_id': paper_id, 'sha256': bundle['paper_meta']['file_hash'], 'bytes': raw.stat().st_size})
for item in successes:
    reference = next(r for r in refs if r['title'] == item['filename'])
    remember_resolution(fetcher, reference, {'succeeded': True, 'paper': repository.paper(item['paper_id'])['paper_meta']},
                        provenance={'historical_task_id': historical['id'],
                                    'historical_record': 'test-records/item04-20261028/batch-one-click-final.json',
                                    'current_pdf_hash_verified': True})
write(RUN / 'reused-publications.json', copied)
write(EVIDENCE / 'historical-eight.json', sorted([r for r in refs if r['number'] in missing], key=lambda r: r['number']))
print(json.dumps({'stage': 'prepared', 'reused_reference_pdfs': 32, 'seed_pdf': 1, 'missing_numbers': sorted(missing)}, ensure_ascii=False), flush=True)

with TestClient(create_app(data_dir=records)) as client:
    # Do the short public papers first; the old LSTM PDF may need genuine OCR.
    order = sorted(set(range(1, 41)) - missing) + [14, 25, 26, 29, 33, 40, 12, 13]
    response = client.post(f'/api/v2/papers/{seed}/reference-tasks', json={'reference_numbers': order})
    response.raise_for_status()
    task = response.json()
    write(RUN / 'submitted-task.json', task)
    started, previous = time.monotonic(), None
    while True:
        response = client.get('/api/v2/tasks/' + task['id'])
        response.raise_for_status()
        task = response.json()
        write(RUN / 'batch-task-latest.json', task)
        state = (task['status'], task['progress']['completed_units'], task['progress']['label'])
        if state != previous:
            print(json.dumps({'seconds': round(time.monotonic() - started, 2), 'task_id': task['id'],
                              'status': task['status'], 'progress': task['progress'],
                              'success': (task.get('result') or {}).get('succeeded_count'),
                              'failed': (task.get('result') or {}).get('failed_count')}, ensure_ascii=False), flush=True)
            previous = state
        if task['status'] not in ('queued', 'running', 'cancelling'):
            break
        if time.monotonic() - started > 3600:
            raise TimeoutError('Batch still active after one hour; evidence retained')
        time.sleep(2)
    write(RUN / 'batch-task-final.json', task)
    write(EVIDENCE / 'batch-summary.json', {'checked_at_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
          'task_id': task['id'], 'status': task['status'], 'elapsed_seconds': round(time.monotonic() - started, 2),
          'before_obtained': 32, 'before_missing': sorted(missing), 'result': task['result']})
    print(json.dumps({'stage': 'finished', 'status': task['status'], 'result': {k: v for k, v in task['result'].items()
                                    if k in ('succeeded_count', 'failed_count', 'duplicate_count', 'failed')}}, ensure_ascii=False), flush=True)
    if task['status'] != 'completed' or task['result']['succeeded_count'] != 40 or task['result']['failed_count']:
        raise SystemExit(1)
