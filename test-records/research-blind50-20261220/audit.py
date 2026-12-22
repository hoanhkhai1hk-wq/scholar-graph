"""Reproduce file, citation and scoring checks for the archived blind run. Offline."""
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import sys
import unicodedata

import pypdfium2 as pdfium

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT/'tests'))
from evaluate_blind50 import prepare, digest, GOLD, INPUTS


def read(path):
    return json.loads(path.read_bytes())


def normalized(text):
    text = unicodedata.normalize("NFKC", text).replace("\x02", "").replace("\u00ad", "")
    text = re.sub(r'\s+', '', text)
    return re.sub(r'(?<=[a-zA-Z])-(?=[a-zA-Z]|$)', '', text)


def page_text(file, page):
    with pdfium.PdfDocument(str(ROOT/'pdf'/file)) as doc:
        return doc[page-1].get_textpage().get_text_bounded()


def evidence(cases, rows, db):
    checked = []
    for case,row in zip(cases,rows):
        assert case['id'] == row['id']
        refs = {r['paper_id']:r['file'] for r in case['refs']}
        for pnum,p in enumerate(row.get('paragraphs', []),1):
            for n,c in enumerate(p['citations'],1):
                pid,page = c['paper'],c['page']
                file = refs[pid]
                chunk, = [x for x in db[pid]['chunks'] if x['chunk_id']==c['chunk']]
                assert chunk['paper_id']==pid and chunk['page_number']==page and c['quote']
                assert c['quote'] in chunk['text']
                exact = normalized(c['quote']) in normalized(page_text(file,page))
                checked.append(dict(id=row['id'],paragraph=pnum,citation=n,file=file,page=page,
                                    exact_in_chunk=True,normalized_in_pdf=exact))
    return checked


def references(cases):
    verified = []
    def compact(t):
        return re.sub(r'[^a-z0-9%]','',unicodedata.normalize('NFKC',t).lower())
    for case in cases:
        for ref in case['refs']:
            page = ref['page']
            with pdfium.PdfDocument(str(ROOT/'pdf'/ref['file'])) as doc:
                nums = [page-1] if page else range(len(doc))
                hits = [i+1 for i in nums if compact(ref['phrase']) in compact(doc[i].get_textpage().get_text_bounded())]
                assert hits == ([page] if page else [])
                verified.append(dict(id=case['id'],file=ref['file'],pages_checked=len(nums),matched_pages=hits))
    return verified


def diagnostic(cases,db):
    from evaluate_research_holdout import lexical_audit
    proxy = [dict(c,papers=[dict(r,reference_page=r['page'],reference_phrase=r['phrase'])
                            for r in c['refs']]) for c in cases]
    return lexical_audit(proxy,db)

def isolation(frozen,db):
    dev = read(HERE.parent/'research-retest-20261220'/'previous-development.json')
    prev = read(HERE.parent/'research-live-20261220'/'frozen.json')
    papers = {r['paper'] for r in dev['cases']}
    previous = {p['paper_id'] for c in prev['cases'] for p in c['papers']}
    assert len(papers)==5 and len(previous)==7
    assert papers | previous == set(frozen['excluded_paper_ids'])
    assert len(papers | previous)==12 and not set(db) & (papers | previous)
    assert len(set(c['question'] for c in frozen['cases']))==50
    assert len(set(c['id'] for c in frozen['cases']))==50
    print('Development / earlier test / current papers:',len(papers),len(previous),len(db), 'overlap: 0')


def numeric_probes():
    # Synthetic tokens only, without replaying or attempting to infer withheld drafts.
    from decimal import Decimal
    from scholar_graph.workspace_research import values
    samples = ['Llama 2','Llama 1','GLM-130B','ZeRO','2 trillion tokens','0','63.1','63.1%']
    return {s:[format(Decimal(n),'f')+('%' if pct else '') for n,pct in sorted(values(s))]
            for s in samples}


def audit():
    _, db = prepare()
    frozen, live = read(HERE/'frozen.json'), read(HERE/'live.json')
    assert live['runner_sha256']==digest(ROOT/'tests/evaluate_blind50.py')
    assert live['frozen_sha256']==GOLD and live['inputs_sha256']==INPUTS
    assert frozen['frozen_utc'] < live['started_utc']
    cases, rows = frozen['cases'],live['rows']
    assert len(cases) == len(rows) == 50 == live['planned'] == live['attempted']
    isolation(frozen,db)
    citations = evidence(cases,rows,db)
    print('citations',len(citations),'manual PDF review',[c for c in citations if not c['normalized_in_pdf']])
    for filename, items in [('citations',citations),('sources',references(cases)),('lexical',diagnostic(cases,db)),('numeric-probes',numeric_probes())]:
        (HERE/(filename+'.json')).write_text(json.dumps(items,indent=2),encoding='utf8')
    grading = read(HERE/'review.json')
    assert digest(HERE/'live.json')==grading['live_sha256']
    calls = [c for r in rows for c in r['calls']]
    assert len(calls)==live['calls']
    assert all(c['model']==live['model'] and c['provider']=='deepseek' for c in calls)
    assert all(r['completed_utc']>=live['started_utc'] for r in rows)
    assert all(r.get('retrieval')=='lexical' for r in rows if 'paragraphs' in r)
    by_group, results = {}, []
    for case,row,review in zip(cases,rows,grading['decisions'],strict=True):
        assert case['id']==row['id']==review['id']
        group = by_group.setdefault(case['category'],dict(total=0,passed=0))
        group['total'] += 1
        passed = review['verdict']=='pass'
        if passed:
            assert row.get('paragraphs') and 'error' not in row
            assert row['refused']==(case['category']=='unanswerable')
            if not row['refused']:
                ids = {c['paper'] for p in row['paragraphs'] if p['kind']=='answer' for c in p['citations']}
                assert ids=={r['paper_id'] for r in case['refs']}
            group['passed'] += 1
        results.append(dict(**review, category=case['category'], calls=len(row['calls'])))
    totals = dict(passed=sum(v['passed'] for v in by_group.values()), total=len(cases),
                  verdicts=dict(Counter(r['verdict'] for r in results)),terminal=sum('paragraphs' in r for r in rows),
                  refusals=sum(bool(r.get('refused')) for r in rows),requests=len(calls),
                  http=dict(Counter(str(c['http_status']) for c in calls)),
                  total_tokens=sum(c['total_tokens'] or 0 for c in calls),
                  citations=len(citations),pdf_normalized=sum(c['normalized_in_pdf'] for c in citations))
    report = dict(totals=totals, categories=by_group, results=results)
    (HERE/'audit.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf8')
    print(totals,by_group)


if __name__=='__main__':
    audit()
