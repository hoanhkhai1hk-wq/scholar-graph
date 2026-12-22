"""Retest a fixed set on the current backend without touching the sealed first run."""
import argparse
import asyncio
import json
from pathlib import Path
from unittest.mock import patch

import evaluate_blind50 as first
from evaluate_research_holdout import (
    compact, plan_query, prioritize_passages, candidate_depth, evidence_candidates,
    filter_formula_evidence,
)
from scholar_graph.research_passages import supplement_passages

OUT = first.ROOT / 'test-records/research-50-retest-20261220'
BASE = first.OUT
GOLD = first.GOLD
digest = first.digest


def manifest():
    if digest(BASE/'inputs.json') != first.INPUTS or digest(BASE/'frozen.json') != GOLD:
        raise ValueError("First-run manifest or gold has changed")
    files = json.loads((BASE/'inputs.json').read_bytes())
    for path, expected in files.items():
        if path != 'backend/scholar_graph/workspace_research.py' and digest(first.ROOT/path) != expected:
            raise ValueError("Unexpected changed input: " + path)
    for path in ['backend/scholar_graph/workspace_research.py','backend/scholar_graph/research_passages.py',
                 'tests/evaluate_blind50.py','tests/evaluate_research_50_retest.py']:
        files[path] = digest(first.ROOT/path)
    return files


def prepare():
    if json.loads((OUT/'inputs.json').read_bytes()) != manifest():
        raise ValueError("Changed inputs since preflight")
    with patch.object(first, 'OUT', OUT), patch.object(first, 'INPUTS', digest(OUT/'inputs.json')):
        return first.prepare()


def diagnose(cases, db):
    result = []
    for case in cases:
        refs = []
        for ref in case['refs']:
            bundle = db[ref['paper_id']]
            q = case['question']
            raw = evidence_candidates(bundle, plan_query(q), limit=candidate_depth(q,48))
            ranked = prioritize_passages(raw,q)[:48]
            new = supplement_passages(bundle, q, ranked, 48)
            def position(pool):
                kept, _ = filter_formula_evidence([bundle], pool)
                return next((n for n,r in enumerate(kept,1) if r['anchor']['page_number']==ref['page']
                             and compact(ref['phrase']) in compact(r['quote'])),None)
            refs.append(dict(file=ref['file'], page=ref['page'], before=position(ranked),
                             after=position(new), candidates=len(new)))
        result.append(dict(id=case['id'], papers=refs))
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--live', action='store_true')
    args = parser.parse_args()
    if not args.live:
        OUT.mkdir(exist_ok=True)
        if not (OUT/'frozen.json').exists():
            (OUT/'frozen.json').write_bytes((BASE/'frozen.json').read_bytes())
        if not (OUT/'inputs.json').exists():
            (OUT/'inputs.json').write_text(json.dumps(manifest(),indent=2),encoding='utf8')
    tasks,db = prepare()
    if not args.live:
        cases = json.loads((OUT/'frozen.json').read_bytes())['cases']
        ranks = diagnose(cases,db)
        (OUT/'retrieval.json').write_text(json.dumps(ranks,indent=2),encoding='utf8')
        for key in ('before','after'):
            print(key,[r['id'] for r in ranks if any(p['page'] and not p[key] for p in r['papers'])])
        return
    path = OUT/'live.json'
    if path.exists() or path.with_suffix('.partial').exists():
        raise FileExistsError('Preserve this retest')
    if not first.probe(OUT/'tls.json',False):
        raise SystemExit('TLS probe failed')
    print('Frozen questions',GOLD,'papers',len(db),'tasks',len(tasks),flush=True)
    with patch.object(first,'INPUTS',digest(OUT/'inputs.json')):
        asyncio.run(first.run(tasks,db,path))


if __name__=='__main__':
    main()
