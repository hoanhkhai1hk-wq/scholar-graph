"""Append only untouched questions after account recovery. Preserve the initial request records."""
import argparse
import asyncio
import json
import sys
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
BASE = HERE.parent/'research-250-retest-20261221'
G = HERE.parent/'research-blind-round6-20261221'
F = HERE.parent/'research-blind-round5-20261220'
E = HERE.parent/'research-blind-round4-20261220'
D = HERE.parent/'research-blind-round3-20261220'
B = HERE.parent/'research-50-retest-20261220'
C = HERE.parent/'research-blind-round2-20261220'
sys.path.insert(0,str(ROOT/'tests'))
import evaluate_blind50 as first
from evaluate_blind50 import digest
from evaluate_research_holdout import compact, plan_query, prioritize_passages, candidate_depth, evidence_candidates, filter_formula_evidence
from scholar_graph.research_passages import supplement_passages

GOLD = {B:'f1ea1e6d066045d4e8efdfdf16282113e3fb0bc7b22470e0325bb32f0b47f8ea',
        C:'fe51f93eba1a8cd1feac6f124e7adcb1491f01f25522bfeedea049381119aa16',
        D:'856b64b1804505cceca9b954fe28d2ac8043eccca2d975c22780e8034678c776',
        E:'fdd16ba0cf042c36e3e3e2ade28a943f5afa57477a85e696e1f24ff6e059f702',
        F:'f381e308ef3826b10112468dbc5391910362e83712f9e0c7e769ada4f7ab2f1d',
        G:'050eda489ac1b3d95387b776607ed827610ea93920894c6e943a07563a1b4c71'}
CHANGES={'backend/scholar_graph/'+s+'.py' for s in ('research_passages','workspace_research','deepseek_client')}


def read(path):
    return json.loads(path.read_bytes())


def save(path, value):
    path.write_text(json.dumps(value,ensure_ascii=False,indent=2),encoding='utf8')


def prepare():
    inputs, db, cases, tasks = {}, {}, [], []
    for directory, expected in GOLD.items():
        assert digest(directory/'frozen.json') == expected
        source = G if directory == G else BASE
        manifest = read(source/'inputs.json')
        assert digest(source/'inputs.json') == read(source/('live.json' if source == G else 'live-B01.json'))['inputs_sha256']
        if source == BASE:
            manifest.update({k:v for k,v in read(BASE/'final-code.json').items() if k.startswith('backend/')})
        for path, old in manifest.items():
            new=digest(ROOT/path)
            if new!=old and path not in CHANGES:
                raise ValueError('Unexpected input change: '+path)
            inputs[path]=new
        frozen=read(directory/'frozen.json')
        assert frozen['criteria']==read(B/'frozen.json')['criteria']
        for case in frozen['cases']:
            ids=[]
            for ref in case['refs']:
                pid=ref['paper_id']
                if pid not in db:
                    pdfs = ROOT/('output/research-blind-round6/papers' if directory==G else 'output/research-blind-round5/papers' if directory==F else 'output/research-blind-round4/papers' if directory==E else 'output/research-blind-round3/papers' if directory==D else 'pdf')
                    assert 'paper-'+digest(pdfs/ref['file']) == pid
                    path=ROOT/ref.get('records','output/research-blind-round6/records/papers' if directory==G else 'output/research-blind-round5/records/papers' if directory==F else 'output/research-blind-round4/records/papers' if directory==E else 'output/research-blind-round3/records/papers' if directory==D else 'output/research-blind-round2/records/papers')/pid
                    names=('paper-meta','chunks','reference-entries','citation-links')
                    assert all((path/(k+'.json')).relative_to(ROOT).as_posix() in manifest for k in names)
                    db[pid]={k.replace('-','_'):read(path/(k+'.json')) for k in names}
                    assert db[pid]['paper_meta']['id']==pid
                ids.append(pid)
            cases.append(case)
            tasks.append((case['id'],ids,case['question']))
    assert len(db)==63 and len(tasks)==300
    for path in CHANGES:
        inputs[path]=digest(ROOT/path)
    assert all(f.relative_to(ROOT).as_posix() in inputs for f in (ROOT/'backend/scholar_graph').glob('*.py'))
    assert [x[0] for x in tasks]==[letter+str(i).zfill(2) for letter in 'BCDEFG' for i in range(1,51)]
    inputs[Path(__file__).resolve().relative_to(ROOT).as_posix()]=digest(Path(__file__))
    initial=read(HERE/'inputs.json')
    expected=dict(initial)
    client='backend/scholar_graph/deepseek_client.py'
    assert digest(HERE/'deepseek_client.evaluated.txt') == initial[client]
    expected[client]=inputs[client]
    expected[Path(__file__).resolve().relative_to(ROOT).as_posix()]=digest(Path(__file__))
    inputs[(HERE/'evaluate.py').relative_to(ROOT).as_posix()]=digest(HERE/'evaluate.py')
    assert inputs==expected
    if (HERE/'inputs-final.json').exists():
        assert inputs==read(HERE/'inputs-final.json')
    return cases,tasks,db,inputs


def diagnostic(cases,db):
    records=[]
    for c in cases:
        q=c['question']
        for ref in c['refs']:
            if not ref['page']:
                continue
            b=db[ref['paper_id']]
            raw=evidence_candidates(b,plan_query(q),limit=candidate_depth(q,48))
            ranked=prioritize_passages(raw,q)[:48]
            kept,_=filter_formula_evidence([b],supplement_passages(b,q,ranked,48))
            def find(pool):
                return next((n for n,x in enumerate(pool,1) if x['anchor']['page_number']==ref['page']
                             and compact(ref['phrase']) in compact(x['quote'])),None)
            records.append(dict(id=c['id'],file=ref['file'],page=ref['page'],initial=find(ranked),
                                final=find(kept),candidates=len(kept)))
    return records


def history():
    return sorted(HERE.glob('live-*.json'))


async def run(tasks,db,letter):
    cohort = list(GOLD)['BCDEFG'.index(letter)]
    tasks = [q for q in tasks if q[0].startswith(letter)]
    if list(HERE.glob('live-'+letter+'*.partial')):
        raise RuntimeError('Unfinished result; inspect before resuming')
    prior=[row for path in history() if path.stem.startswith('live-'+letter) for row in read(path)['rows']]
    assert [r['id'] for r in prior]==[x[0] for x in tasks[:len(prior)]]
    if len(prior)==len(tasks):
        raise SystemExit('Already attempted every question')
    calls=[c for r in prior for c in r['calls']]
    if any(c['http_status'] in (401,403,429) for c in calls):
        raise SystemExit('Provider limit or authentication error')
    # Only the two pre-restoration requests are acknowledged. Never re-issue them.
    acknowledged=read(HERE/'interrupted.json')
    for path in history():
        if path.name in acknowledged:
            assert digest(path)==acknowledged[path.name]
        elif any(c['http_status']==402 for r in read(path)['rows'] for c in r['calls']):
            raise SystemExit('Provider limit recurred')
    if not first.probe(HERE/('tls-'+tasks[len(prior)][0]+'-'+first.now().replace(':','-')+'.json'),False):
        raise SystemExit('No verified direct connection')
    for i,directory in enumerate([cohort]):
        todo=tasks[max(50*i,len(prior)):50*i+50]
        if not todo:
            continue
        start=todo[0][0]
        path=HERE/('live-'+start+'.json')
        assert not path.exists()
        previous=sum(len(r['calls']) for r in prior if r['id'][0]==start[0])
        original=first.DeepSeekClient.stream_complete
        count=previous
        def bounded(*args,**kwargs):
            nonlocal count
            if count>=100:
                raise RuntimeError('Cohort call limit')
            count+=1
            return original(*args,**kwargs)
        print(start,len(todo),GOLD[directory],flush=True)
        with patch.object(first,'GOLD',GOLD[directory]),patch.object(first,'INPUTS',digest(HERE/'inputs-final.json')),patch.object(first.DeepSeekClient,'stream_complete',bounded):
            await first.run(todo,db,path)
        result=read(path)
        if result['attempted']!=len(todo) or any(c['http_status'] in (401,402,403,429) for r in result['rows'] for c in r['calls']):
            raise SystemExit('Stopped before next question')


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--live',action='store_true')
    parser.add_argument('--cohorts',default='BCDEFG',choices=None)
    args=parser.parse_args()
    cases,tasks,db,inputs=prepare()
    if args.live:
        assert (HERE/'inputs-final.json').is_file()
        for letter in args.cohorts:
            asyncio.run(run(tasks,db,letter))
    else:
        assert not (HERE/'inputs-final.json').exists()
        save(HERE/'inputs-final.json',inputs)
        print('Final transport verified',len(cases),len(db))
