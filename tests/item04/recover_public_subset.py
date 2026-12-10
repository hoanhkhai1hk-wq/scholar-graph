"""Real isolated retry for publisher PDFs, independent of a running batch library."""
import json
import os
from pathlib import Path
import sys
import time

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'backend'))
RUN = ROOT / 'data/item04-recovery-20261209-subset'
os.environ.update(SCHOLAR_GRAPH_GROBID_ENABLED='false', SCHOLAR_GRAPH_TRACKING_ENABLED='false',
                  SCHOLAR_GRAPH_QA_RETRIEVAL_MODE='lexical', SCHOLAR_GRAPH_DEDUP_MODE='off',
                  SCHOLAR_GRAPH_OCR_CACHE_DIR=str(ROOT / 'data/repair-ocr-model-smoke/models/paddlex'),
                  PADDLE_PDX_MODEL_SOURCE='BOS')
from scholar_graph.api_repository import ApiRepository
from scholar_graph.arxiv_fetch import ArxivFetcher
from scholar_graph.reference_acquisition import fetch_reference
from scholar_graph.validation import ContractGate

RUN.mkdir(exist_ok=True)
refs = json.loads((ROOT / 'test-records/item04-20261028/remaining-references.json').read_text(encoding='utf-8'))
service = ArxivFetcher(ApiRepository(RUN / 'records', ContractGate()))
print(json.dumps({'cpu_count': os.cpu_count(), 'numbers': [25, 33, 40]}), flush=True)
for number in [25, 33, 40]:
    reference = {k: v for k, v in next(r for r in refs if r['number'] == number).items() if k != 'error'}
    started = time.monotonic()
    print(json.dumps({'number': number, 'stage': 'starting'}, ensure_ascii=False), flush=True)
    result = fetch_reference(service, reference)
    record = {'reference': reference, 'result': result, 'elapsed_seconds': round(time.monotonic() - started, 2)}
    (RUN / f'reference-{number}.json').write_text(json.dumps(record, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps({'number': number, 'succeeded': result['succeeded'], 'elapsed_seconds': record['elapsed_seconds'],
                      'error': result.get('error')}, ensure_ascii=False), flush=True)
