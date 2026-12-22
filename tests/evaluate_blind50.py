"""First pass over frozen questions. Only selected documents and the question reach collect()."""
import argparse
import asyncio
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
from unittest.mock import patch

from evaluate_research_holdout import ROOT, DeepSeekClient, PipelineError, collect, probe

OUT = ROOT / "test-records/research-blind50-20261220"
GOLD = "f1ea1e6d066045d4e8efdfdf16282113e3fb0bc7b22470e0325bb32f0b47f8ea"
INPUTS = "c44cdd161a42c0c0f8246e47b91082c8473c6e470557549071bd094255eee91c"


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def now():
    return datetime.now(timezone.utc).isoformat()


def prepare():
    if digest(OUT/'frozen.json') != GOLD or digest(OUT/'inputs.json') != INPUTS:
        raise ValueError('Frozen inputs changed')
    for path, expected in json.loads((OUT/'inputs.json').read_bytes()).items():
        if digest(ROOT/path) != expected:
            raise ValueError('Changed input: '+path)
    data = json.loads((OUT/'frozen.json').read_bytes())
    tasks, db = [], {}
    for case in data['cases']:
        ids = []
        for ref in case['refs']:
            pid = ref['paper_id']
            if pid in data['excluded_paper_ids']:
                raise ValueError('Previous development paper')
            ids.append(pid)
            if pid not in db:
                if 'paper-'+digest(ROOT/'pdf'/ref['file']) != pid:
                    raise ValueError('Wrong PDF')
                d = ROOT/ref['records']/pid
                db[pid] = {k.replace('-', '_'):json.loads((d/(k+'.json')).read_bytes())
                           for k in ('paper-meta','chunks','reference-entries','citation-links')}
                if db[pid]['paper_meta']['id'] != pid:
                    raise ValueError('Wrong metadata')
        tasks.append((case['id'], ids, case['question']))
    if len(tasks) != 50 or len(db) != 13:
        raise ValueError('Incomplete sample')
    return tasks, db


async def run(tasks, db, path):
    os.environ.update(SCHOLAR_GRAPH_QA_MODE='deepseek', SCHOLAR_GRAPH_WORKSPACE_RETRIEVAL='lexical')
    client = DeepSeekClient.environment()
    original = DeepSeekClient.stream_complete
    calls = []
    result = dict(frozen_sha256=GOLD, inputs_sha256=INPUTS, runner_sha256=digest(Path(__file__)),
                  started_utc=now(), model=client.model, planned=len(tasks), rows=[])
    def bounded(self, *args, **kwargs):
        if len(calls) >= 100 or (calls and calls[-1]['http_status'] in (401,402,403,429)):
            raise PipelineError("UPSTREAM_ERROR", "达到评测调用限制或上游不可用。")
        kwargs['max_tokens'] = min(1400, kwargs.get('max_tokens', 1400))
        try:
            return original(self, *args, **kwargs)
        finally:
            calls.append(dict(self.calls[-1]))
    with patch.object(DeepSeekClient,'stream_complete',bounded):
        for qid, ids, question in tasks:
            start = len(calls)
            record = await collect({pid:db[pid] for pid in ids}, ids, question)
            record.update(id=qid, calls=calls[start:], completed_utc=now())
            result['rows'].append(record)
            result.update(attempted=len(result['rows']), calls=len(calls))
            temp = path.with_suffix('.partial')
            temp.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding='utf8')
            temp.replace(path)
            print(qid, [c['http_status'] for c in calls[start:]], record.get('refused'),
                  record.get('error',{}).get('code'), flush=True)
            if (len(calls) >= 100 or any(c['http_status'] in (401,402,403,429) for c in calls[start:])
                    or len(calls) >= 3 and all(c['http_status'] is None for c in calls[-3:])):
                break


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--live', action='store_true')
    args = parser.parse_args()
    tasks, db = prepare()
    print(GOLD, len(tasks), len(db), flush=True)
    if args.live:
        path = OUT/'live.json'
        if path.exists() or path.with_suffix('.partial').exists():
            raise FileExistsError('Preserve the first run')
        if not probe(OUT/'tls.json', False):
            raise SystemExit('Cannot establish a verified direct TLS connection')
        asyncio.run(run(tasks, db, path))
