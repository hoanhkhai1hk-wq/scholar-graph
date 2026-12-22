"""Seal the sixth holdout using raw PDFs and prior task manifests, before any model call."""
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
PDF = ROOT/'output/research-blind-round6/papers'
LAST = HERE.parent/'research-blind-round2-20261220'
THIRD = HERE.parent/'research-blind-round3-20261220'
FOURTH = HERE.parent/'research-blind-round4-20261220'
FIFTH = HERE.parent/'research-blind-round5-20261220'
BASE = HERE.parent/'research-250-retest-20261221'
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
    q={r['paper_id'] for x in read(LAST/'frozen.json')['cases'] for r in x['refs']}
    assert len(q)==9 and len(a|b|c|q)==34
    assert digest(LAST/'frozen.json')==read(LAST/'seal.json')['frozen.json']
    v={r['paper_id'] for x in read(THIRD/'frozen.json')['cases'] for r in x['refs']}
    assert len(v)==10 and len(a|b|c|q|v)==44
    u={r['paper_id'] for x in read(FOURTH/'frozen.json')['cases'] for r in x['refs']}
    assert len(u)==9 and len(a|b|c|q|v|u)==53
    y={r['paper_id'] for x in read(FIFTH/'frozen.json')['cases'] for r in x['refs']}
    assert len(y)==10 and len(a|b|c|q|v|u|y)==63
    for cohort,run in zip((OLD,LAST,THIRD,FOURTH,FIFTH),('B','C','D','E','F')):
        assert digest(cohort/'frozen.json')==read(BASE/('live-'+run+'01.json'))['frozen_sha256']
    return a|b|c|q|v|u|y


def original_pdf_checks(cases):
    def compact(t):
        return re.sub('[^a-z0-9%]', '', unicodedata.normalize('NFKC', t).lower())
    checks = []
    for case in cases:
        for r in case['refs']:
            with pdfium.PdfDocument(str(PDF/r['file'])) as doc:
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
    pdfs.update({'paper-'+digest(path):path.name for path in (ROOT/'output/research-blind-round3/papers').glob('*.pdf')})
    pdfs.update({'paper-'+digest(path):path.name for path in (ROOT/'output/research-blind-round4/papers').glob('*.pdf')})
    pdfs.update({'paper-'+digest(path):path.name for path in (ROOT/'output/research-blind-round5/papers').glob('*.pdf')})
    library=set(pdfs.values()) | {p.name for p in (ROOT/'pdf').glob('*.pdf')}
    assert digest(BASE/'inputs.json')==read(BASE/'live-C01.json')['inputs_sha256']
    inputs=read(BASE/'inputs.json')
    inputs.update(read(BASE/'final-code.json'))
    inputs={p:h for p,h in inputs.items() if p.startswith('backend/') or p in
            ('tests/evaluate_blind50.py','tests/evaluate_research_holdout.py')}
    assert all(digest(ROOT/p)==h for p,h in inputs.items())
    assert {p.relative_to(ROOT).as_posix() for p in (ROOT/'backend/scholar_graph').glob('*.py')}=={p for p in inputs if p.startswith('backend/')}
    parsed={p['file']:p['paper_id'] for p in read(HERE/'parse.json') if p['status']=='parsed'}
    assert set(pdfs)>=previous and len(parsed)==12 and not set(parsed.values()) & previous
    def work(name):
        return re.sub(r'(?:v\d+)?(?:_img)?\.pdf$', '', name)
    assert not {work(name) for name in library} & {work(n) for n in parsed}
    assert not set(parsed.values()) & set(pdfs)
    fetched=read(HERE/'downloads.json')
    assert {r['file']:'paper-'+r['sha256'] for r in fetched}==parsed
    copies=read(HERE/'copies.json')
    assert {r['file'] for r in copies}=={r['file'] for r in fetched if r['etag_sha256'] and r['etag_sha256']!=r['sha256']}
    assert all(r['identical'] and 'paper-'+r['second_sha']==parsed[r['file']] for r in copies)
    for file,pid in parsed.items():
        assert pid=='paper-'+digest(PDF/file)
        for name in ['paper-meta','chunks','reference-entries','citation-links']:
            path=STORE/'papers'/pid/(name+'.json')
            inputs[path.relative_to(ROOT).as_posix()]=digest(path)
    for f in ['seal.py','parse_corpus.py','run.py','parse.json','downloads.json','copies.json','questions.json','fetch.py','verify_copies.py','scope.py','scope.json']:
        inputs[(HERE/f).relative_to(ROOT).as_posix()]=digest(HERE/f)
    items=read(HERE/'questions.json')
    cases=[]
    for num,(i,q,g,p,s,*more) in enumerate(items,1):
        category='unanswerable' if p is None else ('multi' if more else 'single')
        refs=[dict(file=FILES[k-1],paper_id=parsed[FILES[k-1]],page=page,phrase=phrase)
              for k,page,phrase in [(i,p,s)]+([more] if more else [])]
        domains=['语言模型规模','网络剪枝','注意力解释','网络扩展','移动网络','音频编码']
        fields=[domains[FILES.index(r['file'])//2] for r in refs]
        cases.append(dict(id=f'G{num:02}',category=category,domain=fields[0] if len(set(fields))==1 else '跨领域',question=q,gold=g,refs=refs))
    assert len(set(c['question'] for c in cases))==len(cases)==50
    assert [sum(c['category']==g for c in cases) for g in ('single','multi','unanswerable')]==[15,30,5]
    assert {r['file'] for c in cases for r in c['refs']}==set(parsed)
    assert not {c['question'] for c in cases}.intersection(x['question'] for path in (OLD,LAST,THIRD,FOURTH,FIFTH) for x in read(path/'frozen.json')['cases'])
    checks=original_pdf_checks(cases)
    assert len(checks)==80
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
