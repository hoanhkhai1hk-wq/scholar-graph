"""Offline replay of the former candidate selector and the pinned current one."""
from unittest.mock import patch
import hashlib
import re

from evaluate import (BASE,E,HERE,ROOT,read,save,plan_query,prioritize_passages,
                      candidate_depth,evidence_candidates,filter_formula_evidence,compact)
from scholar_graph import research_passages as passages
from audit import before
from offline import prepare


def compare():
    cases,_,db,_=prepare()
    old=read(BASE/'inputs.json')
    key='backend/scholar_graph/research_passages.py'
    src=(ROOT/key).read_text(encoding='utf8')
    original=src[:src.index('# Match translated')].rstrip()+'\n\n\n'+src[src.index('def _clause_windows'):]
    original=re.sub(r'    extra.extend\(_technical_windows[^\n]+\n','',original)
    assert hashlib.sha256(original.encode()).hexdigest()==old[key]
    earlier={r['id']:r for f in [*sorted(BASE.glob('live-*.json')),E/'live.json'] for r in read(f)['rows']}
    ranks={(v['id'],v['file']):v['final'] for v in read(BASE/'retrieval.json')}
    ranks.update({(v['id'],p['file']):p.get('rank') for v in read(E/'retrieval.json') for p in v['papers']})
    current={(v['id'],v['file']):v['final'] for v in read(HERE/'retrieval.json')}
    failed={v['id'] for v in before(BASE)+before(E)+read(HERE/'review.json')['decisions'] if v['verdict']!='pass'}
    records=[]
    for c in cases:
        k=c['id']
        if k not in failed: continue
        q=c['question']
        for ref in c['refs']:
            if not ref['page']:continue
            doc=db[ref['paper_id']]
            raw=evidence_candidates(doc,plan_query(q),limit=candidate_depth(q,48))
            ranked=prioritize_passages(raw,q)[:48]
            def pool():
                return filter_formula_evidence([doc],passages.supplement_passages(doc,q,ranked,48))[0]
            with patch.object(passages,'_technical_windows',return_value=[]):
                prior=pool()
            now=pool()
            def find(page,term):
                def match(items):
                    return next((i for i,x in enumerate(items,1)
                                 if x['anchor']['page_number']==page and compact(term) in compact(x['quote'])),None)
                return dict(page=page,old=match(prior),new=match(now))
            target=find(ref['page'],ref['phrase'])
            assert target['old']==ranks[k,ref['file']] and target['new']==current[k,ref['file']],(k,target)
            former=[]
            for p in earlier[k].get('paragraphs',[]):
                for s in p['citations']:
                    if s['paper']==ref['paper_id']:
                        former.append(dict(chunk=s['chunk'],**find(s['page'],s['quote'])))
            records.append(dict(id=k,file=ref['file'],reference=target,prior_quotations=former))
    save(HERE/'before-after-ranks.json',records)
    for r in records:
        print(r['id'],r['reference'],[(c['old'],c['new']) for c in r['prior_quotations']])

if __name__=='__main__':
    compare()
