"""Append-only recovery after transport stops. Never replay any attempted question."""
import asyncio
import time
import argparse
from unittest.mock import patch
from run import prepare, first
from seal import HERE,ROOT,read,digest


def parts():
    paths=[HERE/'live.json',*sorted(HERE.glob('part-*.json'))]
    if list(HERE.glob('*.partial')):
        raise RuntimeError("Inspect unfinished part before continuing")
    for path in paths:
        part=read(path)
        assert part['frozen_sha256']==digest(HERE/'frozen.json')
        assert part['inputs_sha256']==digest(HERE/'inputs.json')
        assert part['runner_sha256']==digest(ROOT/'tests/evaluate_blind50.py')
        assert part['attempted']==len(part['rows']) and part['calls']==sum(len(r['calls']) for r in part['rows'])
        yield path,part


def main():
    tasks,db=prepare()
    history=list(parts())
    rows=[r for _,p in history for r in p['rows']]
    assert [r['id'] for r in rows]==[q[0] for q in tasks[:len(rows)]]
    calls=[c for r in rows for c in r['calls']]
    if not (0<len(rows)<50 and len(calls)<100 and all(c['http_status'] is None for c in calls[-3:])):
        raise SystemExit('No pending transport recovery')
    dest=HERE/f'part-{len(rows)+1:02d}.json'
    if dest.exists(): raise FileExistsError(dest)
    for attempt in range(4):
        if attempt: time.sleep(12)
        if first.probe(HERE/f'probe-{len(rows)+1:02d}-{time.time_ns()}.json',False):
            break
    else:
        raise SystemExit('No verified direct connection')
    print('Continuing at', tasks[len(rows)][0],flush=True)
    original=first.DeepSeekClient.stream_complete
    def cap(*args,**kwargs):
        if len(calls)>=100: raise RuntimeError("Request budget reached")
        calls.append(None)
        return original(*args,**kwargs)
    with patch.object(first.DeepSeekClient,'stream_complete',cap),patch.object(first,'GOLD',digest(HERE/'frozen.json')),patch.object(first,'INPUTS',digest(HERE/'inputs.json')):
        asyncio.run(first.run(tasks[len(rows):],db,dest))


if __name__=='__main__':
    main()
