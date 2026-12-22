"""Revalidate stored final paragraphs only. No model calls or resampling."""
from audit import load
from evaluate import HERE,save
from scholar_graph.workspace_research import validate_research, _BETA_LIST
from scholar_graph.validation import ContractGate,chunk_anchor


def run():
    cases,db,rows=load()
    checked=[]
    unavailable=[]
    affected=[]
    gate=ContractGate()
    for case,row in zip(cases,rows,strict=True):
        key=row['id']
        if 'error' in row:
            unavailable.append(key)
            continue
        docs=[db[r['paper_id']] for r in case['refs']]
        chunks={(c['paper_id'],c['chunk_id']):c for doc in docs for c in doc['chunks']}
        paragraphs=[]
        evidence=[]
        for p in row['paragraphs']:
            if _BETA_LIST.fullmatch(p['text']):
                affected.append(key)
            cites=[]
            for c in p['citations']:
                chunk=chunks[c['paper'],c['chunk']]
                assert c['page']==chunk['page_number'] and c['quote'] in chunk['text']
                eid='e'+str(len(evidence)+1)
                evidence.append(dict(evidence_id=eid,anchor=chunk_anchor(chunk),
                    paper_id=c['paper'],quote=c['quote'],record_type=chunk['type']))
                cites.append(dict(evidence_id=eid,quote=c['quote']))
            paragraphs.append(dict(text=p['text'],kind=p['kind'],citations=cites))
        # A refusal without quotations has no saved candidate payload. Validate
        # its structure and numbers; the no-evidence fallback may change wording.
        ans=validate_research(dict(refused=row['refused'],paragraphs=paragraphs,calculations=[]),
                              evidence,docs,gate,case['question'])
        assert ans['refused']==row['refused']
        if not row['refused']:
            assert [p['text'] for p in ans['paragraphs']]==[p['text'] for p in paragraphs]
        checked.append(key)
    assert len(checked)==194 and not affected
    report=dict(verified=len(checked),checked=checked,without_terminal=unavailable,
                named_list_matches=affected,network_calls=0)
    save(HERE/'revalidation.json',report)
    print(len(checked),unavailable,affected)

if __name__=='__main__':
    run()
