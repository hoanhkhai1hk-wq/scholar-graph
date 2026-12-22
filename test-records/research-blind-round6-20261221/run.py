"""Verify all sealed artifacts before the single live pass. Never send gold answers."""
import argparse
import asyncio
from unittest.mock import patch
from seal import PDF, HERE, ROOT, OLD, STORE, digest, read, old_ids
import evaluate_blind50 as first


def prepare():
    for name,h in read(HERE/'seal.json').items():
        if digest(HERE/name)!=h:
            raise ValueError('Changed sealed file: '+name)
    for path,h in read(HERE/'inputs.json').items():
        if digest(ROOT/path)!=h:
            raise ValueError('Changed input: '+path)
    data=read(HERE/'frozen.json')
    assert data['criteria']==read(OLD/'frozen.json')['criteria']
    prior=old_ids()
    db,tasks={},[]
    for c in data['cases']:
        ids=[]
        for r in c['refs']:
            pid=r['paper_id']
            if pid in prior:
                raise ValueError('Paper overlap')
            if pid not in db:
                assert pid=='paper-'+digest(PDF/r['file'])
                db[pid]={name.replace('-','_'):read(STORE/'papers'/pid/(name+'.json'))
                         for name in ['paper-meta','chunks','reference-entries','citation-links']}
                assert db[pid]['paper_meta']['id']==pid
            ids.append(pid)
        tasks.append((c['id'],ids,c['question']))
    assert len(db)==12 and len(tasks)==50
    return tasks,db


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--live',action='store_true')
    args=parser.parse_args()
    tasks,db=prepare()
    print('Verified',len(tasks),len(db),digest(HERE/'frozen.json'),flush=True)
    if args.live:
        path=HERE/'live.json'
        if path.exists() or path.with_suffix('.partial').exists():
            raise FileExistsError('Do not overwrite the first run')
        if not first.probe(HERE/'tls.json',False):
            raise SystemExit('Verified direct TLS unavailable')
        with patch.object(first,'GOLD',digest(HERE/'frozen.json')), patch.object(first,'INPUTS',digest(HERE/'inputs.json')):
            asyncio.run(first.run(tasks,db,path))
