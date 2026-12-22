"""Post-run evidence checks only. No network or QA scoring."""
import json,re,unicodedata
from run import prepare
from seal import HERE, PDF, read, pdfium
from diagnose import plan_query, prioritize_passages, evidence_candidates, candidate_depth, supplement_passages, filter_formula_evidence


def norm(t):
    return re.sub('[^a-z0-9%]','',unicodedata.normalize('NFKC',t).lower())


def check():
    _,db=prepare()
    cases=read(HERE/'frozen.json')['cases']
    rows=read(HERE/'live.json')['rows']
    failed={v['id'] for v in read(HERE/'review.json')['decisions'] if v['verdict']!='pass'}
    probes={
        'E08':[['center of an object','responsible for detecting','grid cell']],
        'E13':[['average binary cross-entropy loss','per-pixel sigmoid']],
        'E15':[['initialized as','biased towards zero','bias correction']],
        'E18':[['internal covariate shift','parameters of the previous layers']],
        'E29':[['non-stationary','compounding error','non-Markovian']],
        'E39':[['terminate','pre-set time step limit']],
        'E41':[['first and second moments of the gradients','lower-order moments'],['decoupling the weight decay']],
        'E42':[['human demonstrations','imitate'],['self-supervised vision-based reinforcement learning','binary reward','a successful grasp results in a reward']],
        'E43':[['after each convolution and before activation'],['performing the normalization for each training mini-batch']],
        'E44':[['45 frames per second'],['commands actions at 3 Hz','3 Hz']]
    }
    assert set(probes)==failed
    results=[]
    for c,row in zip(cases,rows,strict=True):
        assert c['id']==row['id']
        if c['id'] not in probes: continue
        q=c['question']
        facts=[]
        counts=[]
        for ref,terms in zip(c['refs'],probes[c['id']],strict=True):
            b=db[ref['paper_id']]
            raw=evidence_candidates(b,plan_query(q),limit=candidate_depth(q,48))
            ranked=prioritize_passages(raw,q)[:48]
            pool,blocked=filter_formula_evidence([b],supplement_passages(b,q,ranked,48))
            counts.append(dict(file=ref['file'],offline_count=len(pool),formula_blocked=len(blocked)))
            with pdfium.PdfDocument(str(PDF/ref['file'])) as doc:
                pages=[norm(doc[i].get_textpage().get_text_bounded()) for i in range(len(doc))]
            for phrase in terms:
                matches=lambda texts:[i+1 for i,t in enumerate(texts) if norm(phrase) in norm(t)]
                facts.append(dict(file=ref['file'],phrase=phrase,pdf_pages=matches(pages),
                           candidate_ranks=matches(x['quote'] for x in pool),
                           in_citations=bool(matches(s['quote'] for p in row.get('paragraphs',[]) for s in p['citations'] if s['paper']==ref['paper_id']))))
        results.append(dict(id=c['id'],live_count=row['evidence_ready']['candidates'],offline=counts,terms=facts))
    (HERE/'failure-checks.json').write_text(json.dumps(results,indent=2),encoding='utf8')
    return results


if __name__=='__main__':
    for item in check():
        print(item['id'],[(r['phrase'],r['pdf_pages'],r['candidate_ranks']) for r in item['terms']])
