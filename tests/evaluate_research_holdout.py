"""Frozen paper holdout. Read-only public corpus; do not send gold answers to the model."""
import argparse
import asyncio
import hashlib
import json
import os
from pathlib import Path
import re
import sys
from types import SimpleNamespace
import unicodedata
from unittest.mock import patch
import httpx

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "backend"))
from scholar_graph.deepseek_client import DeepSeekClient, connection_failure, local_https_proxy
from scholar_graph.errors import PipelineError
from scholar_graph.formula_quality import filter_formula_evidence
from scholar_graph.grounded_model import evidence_candidates
from scholar_graph.research_agents import candidate_depth, plan_query, prioritize_passages
from scholar_graph.validation import ContractGate
from scholar_graph.workspace_query import needs_bilingual_query
from scholar_graph.workspace_research import research_stream

FROZEN = "b7344b65ae8689f2d1e89893ea941db8e3cf0cc7644021fbb353622ab5a14e38"
BASE = ROOT / "test-records/research-live-20261220"
PAPERS = ROOT / "data/workbench-corpus-20261027/records/papers"


def compact(text):
    return re.sub('[^a-z0-9%]', '', unicodedata.normalize('NFKC', text).lower())


def prepare():
    import pypdfium2 as pdfium
    body = (BASE / 'frozen.json').read_bytes()
    if hashlib.sha256(body).hexdigest() != FROZEN:
        raise ValueError('Frozen cases changed')
    cases = json.loads(body)['cases']
    db, audit = {}, []
    for case in cases:
        for ref in case['papers']:
            pid, page = ref['paper_id'], ref['reference_page']
            if pid not in db:
                f = ROOT/'pdf'/ref['file']
                if 'paper-' + hashlib.sha256(f.read_bytes()).hexdigest() != pid:
                    raise ValueError('Wrong PDF revision')
                db[pid] = {k.replace('-', '_'): json.loads((PAPERS/pid/(k+'.json')).read_bytes())
                           for k in ['paper-meta', 'chunks', 'reference-entries', 'citation-links']}
                if db[pid]['paper_meta']['id'] != pid:
                    raise ValueError('Unexpected paper id')
            with pdfium.PdfDocument(str(ROOT/'pdf'/ref['file'])) as doc:
                hits = [n+1 for n in (range(len(doc)) if not page else [page-1])
                        if compact(ref['reference_phrase']) in compact(doc[n].get_textpage().get_text_bounded())]
                if hits != ([page] if page else []):
                    raise ValueError('Reference check failed')
                audit.append(dict(case=case['id'], file=ref['file'], matching_pages=hits,
                                  checked_pages=1 if page else len(doc)))
    return cases, db, audit


def lexical_audit(cases, db):
    """Check reference phrases after the lexical stage only. Never score answers here."""
    results = []
    for case in cases:
        question = case['question']
        query = plan_query(question)
        rows = []
        for ref in case['papers']:
            bundle = db[ref['paper_id']]
            depth = candidate_depth(question, 48)
            pool = evidence_candidates(bundle, query, limit=depth)
            ranked = prioritize_passages(pool, question)[:48]
            kept, _ = filter_formula_evidence([bundle], ranked)

            def matches(row):
                return (row['anchor']['page_number'] == ref['reference_page'] and
                        compact(ref['reference_phrase']) in compact(row['quote']))

            rank = next((i for i, row in enumerate(kept, 1) if matches(row)), None)
            entry = dict(file=ref['file'], candidates=len(kept),
                         needs_model_query_rewrite=needs_bilingual_query(question, [bundle], ranked),
                         reference_rank=rank)
            if ref['reference_page'] and rank is None:
                extended = evidence_candidates(bundle, query, limit=1500)
                entry.update(extended_raw_rank=next((i for i, row in enumerate(extended, 1) if matches(row)), None),
                             chunk_contains_phrase=any(
                                 c['page_number'] == ref['reference_page'] and
                                 compact(ref['reference_phrase']) in compact(c['text']) for c in bundle['chunks']))
            rows.append(entry)
        results.append(dict(id=case['id'], category=case['category'], papers=rows))
    return results


async def collect(db, ids, question):
    repo = SimpleNamespace(paper=db.__getitem__, gate=ContractGate())
    ws = SimpleNamespace(read=lambda *_: {}, paper=lambda _: {'author_profiles': []})
    stream = research_stream(ws, repo, ids, question)
    record = {}
    async for frame in stream.body_iterator:
        if '\ndata: ' not in frame:
            continue
        head, payload = frame.split('\ndata: ', 1)
        event = head.split('event: ')[-1].strip()
        if event in ('evidence_ready', 'error', 'final'):
            data = json.loads(payload)
            if event == 'final':
                record.update(refused=data['refused'], paragraphs=[{
                    'kind': p['kind'], 'text': p['text'], 'citations': [{
                        'paper': c['anchor']['paper_id'], 'page': c['anchor']['page_number'],
                        'chunk': c['anchor']['chunk_id'], 'quote': c['quote']}
                        for c in p['citations']]} for p in data['paragraphs']],
                    retrieval=data['metadata']['retrieval']['method'])
            elif event == 'error':
                record['error'] = {'code': data['error_code'], 'message': data['message']}
            else:
                record[event] = data
    return record


def probe(out, allow_proxy=False):
    """Only send an anonymous GET. Never change TLS verification or retry a POST."""
    attempts = []
    for mode in (['direct', 'loopback'] if allow_proxy else ['direct']):
        os.environ['SCHOLAR_GRAPH_DEEPSEEK_LOCAL_PROXY'] = '1' if mode == 'loopback' else '0'
        row = {'mode': mode}
        try:
            with httpx.Client(verify=True, trust_env=False, proxy=local_https_proxy(),
                              follow_redirects=False, timeout=10) as client:
                response = client.get('https://api.deepseek.com/models')
                tls = response.extensions['network_stream'].get_extra_info('ssl_object')
                row.update(http_status=response.status_code, tls=tls.version(), verified=True)
        except (httpx.HTTPError, PipelineError) as error:
            row.update(failure=connection_failure(error))
        attempts.append(row)
        print(row, flush=True)
        out.write_text(json.dumps(attempts, indent=2), encoding='utf8')
        if row.get('http_status') in (200, 401):
            return True
    return False


async def run(cases, db, out):
    client = DeepSeekClient.environment()
    os.environ.update(SCHOLAR_GRAPH_QA_MODE='deepseek', SCHOLAR_GRAPH_WORKSPACE_RETRIEVAL='lexical')
    calls, rows = [], []
    original = DeepSeekClient.stream_complete

    def bounded(self, *args, **kwargs):
        if len(calls) >= 32 or (calls and calls[-1]['http_status'] != 200):
            raise PipelineError('UPSTREAM_ERROR', '评测已暂停。')
        kwargs['max_tokens'] = min(1400, kwargs.get('max_tokens', 1400))
        try:
            return original(self, *args, **kwargs)
        finally:
            calls.append(dict(self.calls[-1]))

    with patch.object(DeepSeekClient, 'stream_complete', bounded):
        for case in cases:
            ids = [s['paper_id'] for s in case['papers']]
            start = len(calls)
            record = await collect(db, ids, case['question'])
            record.update(id=case['id'], calls=calls[start:])
            rows.append(record)
            print(case['id'], [c['http_status'] for c in calls[start:]], record.get('refused'),
                  record.get('error', {}).get('code'), flush=True)
            out.write_text(json.dumps(dict(frozen_sha256=FROZEN, model=client.model, planned=len(cases),
                                           attempted=len(rows), calls=len(calls), rows=rows),
                                      ensure_ascii=False, indent=2), encoding='utf8')
            if len(calls) >= 32 or any(c['http_status'] != 200 for c in calls[start:]):
                break


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--live', action='store_true')
    parser.add_argument('--probe', action='store_true')
    parser.add_argument('--allow-local-proxy', action='store_true',
                        help='Try an explicitly trusted loopback HTTPS_PROXY after direct failure')
    parser.add_argument('--output', type=Path, default=BASE/'live.json')
    args = parser.parse_args()
    items, bundles, verification = prepare()
    print(len(items), 'questions,', len(bundles), 'verified PDF hashes', flush=True)
    if args.live or args.probe:
        if args.output.exists():
            raise FileExistsError('Choose a fresh --output to preserve previous runs')
        if not probe(args.output.with_suffix('.tls.json'), args.allow_local_proxy):
            raise SystemExit('No verified connection. No model questions sent.')
        if args.live:
            asyncio.run(run(items, bundles, args.output))
    else:
        (BASE/'source-audit.json').write_text(json.dumps(verification, indent=2), encoding='utf8')
        (BASE/'lexical.json').write_text(json.dumps(lexical_audit(items, bundles), indent=2), encoding='utf8')
