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
    probes={'D04':['punctuations','articles','Exact match'],
            'D08':['threshold','maximizes F1','development set'],
            'D12':['bigram','tf-idf','using the question as the query'],
            'D16':['three answer types','specific unit of measurement','a date'],
            'D19':['Flickr30k','image captioning'],
            'D30':['WikiHow','context diversity','generation length'],
            'D46':['Icelandic','Iceland','51.0%']}
    assert set(probes)==failed
    results=[]
    for c,row in zip(cases,rows,strict=True):
        if c['id'] not in probes: continue
        ref,=c['refs']
        b=db[ref['paper_id']]
        q=c['question']
        raw=evidence_candidates(b,plan_query(q),limit=candidate_depth(q,48))
        ranked=prioritize_passages(raw,q)[:48]
        pool,blocked=filter_formula_evidence([b],supplement_passages(b,q,ranked,48))
        assert len(pool)==row['evidence_ready']['candidates']
        with pdfium.PdfDocument(str(PDF/ref['file'])) as doc:
            pages=[norm(doc[i].get_textpage().get_text_bounded()) for i in range(len(doc))]
        facts=[]
        for phrase in probes[c['id']]:
            matches=lambda texts:[i+1 for i,t in enumerate(texts) if norm(phrase) in norm(t)]
            facts.append(dict(phrase=phrase,pdf_pages=matches(pages),
                       candidate_ranks=matches(x['quote'] for x in pool),
                       in_citations=bool(matches(s['quote'] for p in row['paragraphs'] for s in p['citations']))))
        results.append(dict(id=c['id'],file=ref['file'],live_count=row['evidence_ready']['candidates'],
                            offline_count=len(pool),formula_blocked=len(blocked),terms=facts))
    (HERE/'failure-checks.json').write_text(json.dumps(results,indent=2),encoding='utf8')
    return results


if __name__=='__main__':
    for item in check():
        print(item['id'],[(r['phrase'],r['pdf_pages'],r['candidate_ranks']) for r in item['terms']])
