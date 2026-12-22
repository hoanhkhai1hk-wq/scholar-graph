"""Offline diagnostics of lexical candidates, never used in answering or grading."""
from run import prepare
from seal import HERE,read
from evaluate_research_holdout import (compact, plan_query, prioritize_passages,
    candidate_depth,evidence_candidates,filter_formula_evidence)
from scholar_graph.research_passages import supplement_passages
import json


def diagnostic(cases,db):
    output=[]
    for case in cases:
        q=case['question']
        query=plan_query(q)
        records=[]
        for ref in case['refs']:
            doc=db[ref['paper_id']]
            raw=evidence_candidates(doc,query,limit=candidate_depth(q,48))
            ranked=prioritize_passages(raw,q)[:48]
            combined=supplement_passages(doc,q,ranked,48)
            kept,blocked=filter_formula_evidence([doc],combined)
            info=dict(file=ref['file'],page=ref['page'],candidates=len(kept),
                      blocked=len(blocked))
            if ref['page']:
                def contains(page,quote):
                    return page==ref['page'] and compact(ref['phrase']) in compact(quote)
                def rank(items):
                    return next((i for i,r in enumerate(items,1)
                                 if contains(r['anchor']['page_number'],r['quote'])),None)
                info.update(phrase_in_chunks=any(contains(ch['page_number'],ch['text']) for ch in doc['chunks']),
                            rank=rank(kept),before_filter=rank(combined),before_supplement=rank(ranked))
                if not info['rank']:
                    info['extended_raw_rank']=rank(evidence_candidates(doc,query,limit=1500))
            records.append(info)
        output.append(dict(id=case['id'],papers=records))
    return output


if __name__=='__main__':
    _,db=prepare()
    result=diagnostic(read(HERE/'frozen.json')['cases'],db)
    (HERE/'retrieval.json').write_text(json.dumps(result,indent=2),encoding='utf8')
    for r in result:
        for p in r['papers']:
            if p['page'] and not p['rank']: print(r['id'], p['phrase_in_chunks'], p['before_filter'],p['extended_raw_rank'])

