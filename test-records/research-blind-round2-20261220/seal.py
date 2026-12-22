"""Seal the second holdout using raw PDFs and prior task manifests, before any model call."""
from pathlib import Path
import hashlib
import json
import re
import sys
from datetime import datetime,timezone
import unicodedata
import pypdfium2 as pdfium

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
TMP = ROOT/'output/research-blind-round2'
OLD = HERE.parent/'research-blind50-20261220'
PREVIOUS = HERE.parent/'research-50-retest-20261220'
sys.path.insert(0,str(ROOT/'tests'))
from evaluate_blind50 import digest
from parse_corpus import FILES, STORE


def read(path):
    return json.loads(path.read_bytes())


def old_ids():
    a={x['paper'] for x in read(HERE.parent/'research-retest-20261220/previous-development.json')['cases']}
    b={r['paper_id'] for c in read(HERE.parent/'research-live-20261220/frozen.json')['cases'] for r in c['papers']}
    c={r['paper_id'] for x in read(OLD/'frozen.json')['cases'] for r in x['refs']}
    assert len(a)==5 and len(b)==7 and len(c)==13 and len(a|b|c)==25
    assert digest(OLD/'frozen.json')==digest(PREVIOUS/'frozen.json')
    return a|b|c


def original_pdf_checks(cases):
    def compact(t):
        return re.sub('[^a-z0-9%]', '', unicodedata.normalize('NFKC', t).lower())
    checks = []
    for case in cases:
        for r in case['refs']:
            with pdfium.PdfDocument(str(ROOT/'pdf'/r['file'])) as doc:
                pages=[r['page']] if r['page'] else range(1,len(doc)+1)
                hits=[p for p in pages if compact(r['phrase']) in compact(doc[p-1].get_textpage().get_text_bounded())]
                assert hits == ([r['page']] if r['page'] else []), (case['id'], hits)
                checks.append(dict(id=case['id'],file=r['file'],checked=len(pages),matched=hits))
    return checks


def seal(name,value):
    with (HERE/name).open('x',encoding='utf8',newline='\n') as f:
        json.dump(value,f,ensure_ascii=False,indent=2)


def main():
    previous = old_ids()
    pdfs={'paper-'+digest(path):path.name for path in (ROOT/'pdf').glob('*.pdf')
          if not path.name.startswith('UnderstandingDeepLearning')}
    inputs=read(PREVIOUS/'inputs.json')
    inputs={p:h for p,h in inputs.items() if p.startswith('backend/') or p in
            ('tests/evaluate_blind50.py','tests/evaluate_research_holdout.py')}
    assert all(digest(ROOT/p)==h for p,h in inputs.items())
    assert {p.relative_to(ROOT).as_posix() for p in (ROOT/'backend/scholar_graph').glob('*.py')}=={p for p in inputs if p.startswith('backend/')}
    parsed={p['file']:p['paper_id'] for p in read(HERE/'parse.json') if p['status']=='parsed'}
    assert set(pdfs)>=previous and len(parsed)==9 and not set(parsed.values()) & previous
    def work(name):
        return re.sub(r'v\d+(?:_img)?\.pdf$', '', name)
    assert not {work(pdfs[p]) for p in previous} & {work(n) for n in parsed}
    for file,pid in parsed.items():
        assert pdfs[pid]==file
        for name in ['paper-meta','chunks','reference-entries','citation-links']:
            path=STORE/'papers'/pid/(name+'.json')
            inputs[path.relative_to(ROOT).as_posix()]=digest(path)
    for f in ['seal.py','parse_corpus.py','run.py','parse.json']:
        inputs[(HERE/f).relative_to(ROOT).as_posix()]=digest(HERE/f)
    items=read(TMP/'questions.json')
    cases=[]
    for num,(i,q,g,p,s,*more) in enumerate(items,1):
        category='unanswerable' if p is None else ('multi' if more else 'single')
        refs=[dict(file=FILES[k-1],paper_id=parsed[FILES[k-1]],page=page,phrase=phrase)
              for k,page,phrase in [(i,p,s)]+([more] if more else [])]
        cases.append(dict(id=f'C{num:02}',category=category,question=q,gold=g,refs=refs))
    assert len(set(c['question'] for c in cases))==len(cases)==50
    assert [sum(c['category']==g for c in cases) for g in ('single','multi','unanswerable')]==[39,6,5]
    assert {r['file'] for c in cases for r in c['refs']}==set(parsed)
    checks=original_pdf_checks(cases)
    assert len(checks)==56
    seal('sources.json',checks)
    seal('isolation.json',dict(excluded={p:pdfs[p] for p in sorted(previous)},selected=parsed))
    seal('inputs.json',inputs)
    seal('frozen.json',dict(frozen_utc=datetime.now(timezone.utc).isoformat(),
         criteria=read(OLD/'frozen.json')['criteria'],excluded_paper_ids=sorted(previous),cases=cases))
    hashes={file:digest(HERE/file) for file in ['frozen.json','inputs.json','isolation.json','sources.json']}
    seal('seal.json',hashes)
    print(hashes,read(HERE/'frozen.json')['frozen_utc'])


if __name__=='__main__':
    main()
