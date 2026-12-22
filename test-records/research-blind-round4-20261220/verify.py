"""Additional post-run checks. No inference, rescoring or network calls."""
from seal import HERE, PDF, ROOT, BASE, OLD, LAST, THIRD, digest, read, pdfium
from run import prepare
import re, json

def verify():
    tasks,db=prepare()
    r=read(HERE/'live.json')
    assert r['frozen_sha256']==digest(HERE/'frozen.json')
    assert r['inputs_sha256']==digest(HERE/'inputs.json')
    assert r['runner_sha256']==digest(ROOT/'tests/evaluate_blind50.py')
    prior=read(BASE/'inputs.json')
    backend={k:h for k,h in read(HERE/'inputs.json').items() if k.startswith('backend/')}
    assert backend=={k:h for k,h in prior.items() if k.startswith('backend/')}
    questions={q for _,_,q in tasks}
    old={c['question'] for path in (OLD,LAST,THIRD) for c in read(path/'frozen.json')['cases']}
    assert not questions.intersection(old)
    assert len(old)==150 and len(questions)==50
    assert r['attempted']==r['planned']==len(r['rows'])==50
    for x in r['rows']:
        phases=[c['phase'] for c in x['calls']]
        if phases[0]=='workspace_query_rewrite':
            phases=phases[1:]
        assert phases and phases==['workspace_research_'+str(i+1) for i in range(len(phases))]
    assert r['calls']==sum(len(x['calls']) for x in r['rows'])
    result={'unchanged_backend_files':len(backend),'prior_questions':len(old),'exact_question_duplicates':0,
            'first_attempt_questions':len(r['rows']),'calls':r['calls'],'negative_context_checks':[]}
    patterns=[r'ImageNet[- ]A\b',r'thermal|infrared|nighttime',r'quantiz|8[- ]bit|int8',r'underwater|submerged|aquatic',r'iceland']
    for case,pat in zip(read(HERE/'frozen.json')['cases'][45:],patterns,strict=True):
        ref,=case['refs']
        with pdfium.PdfDocument(str(PDF/ref['file'])) as doc:
            hits=[]
            for i in range(len(doc)):
                text=' '.join(doc[i].get_textpage().get_text_bounded().replace('-\r\n','').split())
                if re.search(pat,text,re.I): hits.append(i+1)
            result['negative_context_checks'].append(dict(id=case['id'],file=ref['file'],pattern=pat,pages=len(doc),hits=hits))
    print(result)
    (HERE/'verification.json').write_text(json.dumps(result,indent=2),encoding='utf8')

if __name__=='__main__':
    verify()
