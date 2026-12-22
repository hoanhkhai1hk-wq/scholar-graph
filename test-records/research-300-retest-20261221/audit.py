"""Offline traceability check, original scoring criteria and original PDF normalizer."""
from collections import Counter
import runpy
from evaluate import B,C,D,E,F,G,BASE,ROOT,HERE,GOLD,digest,read,save,history,diagnostic
from pathlib import Path
from resume import prepare

old_audit=runpy.run_path(str(B.parent/'research-blind50-20261220/audit.py'))


def before(case_dir):
    review=read(case_dir/'review.json')
    files=review.get('parts') or review['files']
    assert all(digest(case_dir/path)==sha for path,sha in files.items())
    return review['decisions']


def load():
    cases,tasks,db,inputs=prepare()
    assert inputs==read(HERE/'inputs-final.json')
    interrupted=read(HERE/'interrupted.json')
    assert all(digest(HERE/name)==value for name,value in interrupted.items())
    rows=[]
    for path in history():
        data=read(path)
        assert data['inputs_sha256']==digest(HERE/('inputs.json' if path.name in interrupted else 'inputs-final.json'))
        cohort=(B,C,D,E,F,G)[len(rows)//50]
        assert data['frozen_sha256']==GOLD[cohort]
        assert data['runner_sha256']==digest(ROOT/'tests/evaluate_blind50.py')
        assert data['model']=='deepseek-chat'
        assert data['started_utc']>read(cohort/'frozen.json')['frozen_utc']
        assert len(data['rows'])==data['attempted'] and data['planned']==50-len(rows)%50
        assert sum(len(r['calls']) for r in data['rows'])==data['calls']
        assert all(r['completed_utc']>=data['started_utc'] for r in data['rows'])
        rows.extend(data['rows'])
    assert [r['id'] for r in rows]==[q[0] for q in tasks][:len(rows)]
    return cases,db,rows


def citations(cases,db,rows):
    import pypdfium2 as pdfium
    new_files={r['file'] for r in read(D/'downloads.json')}
    fourth_files={r['file'] for r in read(E/'downloads.json')}
    fifth_files={r['file'] for r in read(F/'downloads.json')}
    sixth_files={r['file'] for r in read(G/'downloads.json')}
    def page_text(file,page):
        root=ROOT/('output/research-blind-round6/papers' if file in sixth_files else 'output/research-blind-round5/papers' if file in fifth_files else 'output/research-blind-round4/papers' if file in fourth_files else 'output/research-blind-round3/papers' if file in new_files else 'pdf')
        with pdfium.PdfDocument(str(root/file)) as doc:
            return doc[page-1].get_textpage().get_text_bounded()
    old_audit['evidence'].__globals__['page_text']=page_text
    checks=old_audit['evidence'](cases,rows,db)
    missing=[(c['id'],c['paragraph'],c['citation']) for c in checks if not c['normalized_in_pdf']]
    print('Citations',len(checks),'layout review',missing)
    return checks,missing


def summarize(rows,results,checks):
    calls=[c for r in rows for c in r['calls']]
    assert all(c['provider']=='deepseek' and c['model']=='deepseek-chat' for c in calls)
    assert len(calls)<=100*((len(rows)+49)//50)
    assert all(1<=len(r['calls'])<=3+int(any(c['phase']=='workspace_query_rewrite' for c in r['calls'])) for r in rows)
    assert all(r.get('retrieval') in ('lexical_with_source_overview', 'lexical_bilingual_query' if any(c['phase']=='workspace_query_rewrite' for c in r['calls']) else 'lexical') for r in rows if 'paragraphs' in r)
    groups={}
    for r in results:
        item=groups.setdefault(r['category'],dict(before=0,after=0,total=0))
        item['total']+=1
        item['before']+=int(r['previous']=='pass')
        item['after']+=int(r['verdict']=='pass')
    completed=sum('paragraphs' in r for r in rows)
    return dict(before=sum(x['before'] for x in groups.values()),after=sum(x['after'] for x in groups.values()),
                total=len(rows),categories=groups,terminal=completed,methods=dict(Counter(r.get('retrieval','no_final') for r in rows)),
                recovered=[r['id'] for r in results if r['previous']!='pass' and r['verdict']=='pass'],
                regressed=[r['id'] for r in results if r['previous']=='pass' and r['verdict']!='pass'],
                misses=[r['id'] for r in results if r['verdict']!='pass'],
                phases=dict(Counter(c['phase'] for c in calls)),calls=len(calls),http=dict(Counter(str(c['http_status']) for c in calls)),
                status=dict(Counter(c['status'] for c in calls)),
                connect_retries=sum(c.get('connect_retries',0) for c in calls),
                reported_tokens=sum(c['total_tokens'] or 0 for c in calls),
                missing_usage=sum(c['total_tokens'] is None for c in calls),
                exact_in_chunks=len(checks),pdf_normalized=sum(x['normalized_in_pdf'] for x in checks))
def audit():
    cases,db,rows=load()
    assert len(rows)==300 and len(db)==63
    assert diagnostic(cases,db)==read(HERE/'retrieval.json')
    checks,missing=citations(cases,db,rows)
    save(HERE/'citations.json',checks)
    original=before(BASE)+before(G)
    review=read(HERE/'review.json')
    assert review['files']=={f.name:digest(f) for f in history()}
    assert missing==[(r['id'],r['paragraph'],r['citation']) for r in read(HERE/'pdf-review.json')]
    results=[]
    for case,row,v,old in zip(cases,rows,review['decisions'],original,strict=True):
        assert case['id']==row['id']==v['id']==old['id']
        assert v['reason'].strip()
        assert v['verdict'] in ('pass','refused','validation','upstream','citation','incorrect','incomplete','unsupported')
        if v['verdict'] in ('citation','incorrect','incomplete'):
            assert not row['refused']
        if v['verdict']=='pass':
            assert 'error' not in row and row['paragraphs'] and row['refused']==(case['category']=='unanswerable')
            if not row['refused']:
                ids={s['paper'] for p in row['paragraphs'] if p['kind']=='answer' for s in p['citations']}
                assert ids=={ref['paper_id'] for ref in case['refs']}
        if v['verdict']=='validation':
            assert row['error']['code']=='VALIDATION_ERROR'
        if v['verdict']=='refused':
            assert row['refused'] and case['category']!='unanswerable'
        if v['verdict']=='unsupported':
            assert not row['refused'] and case['category']=='unanswerable'
        if v['verdict']=='upstream':
            assert row['error']['code']=='UPSTREAM_ERROR'
        results.append(dict(**v,previous=old['verdict'],category=case['category']))
    summary={}
    for cohort in ('B','C','D','E','F','G',''):
        subset=lambda rows:[x for x in rows if x['id'].startswith(cohort)]
        summary[cohort or 'combined']=summarize(subset(rows),subset(results),subset(checks))
    save(HERE/'audit.json',summary)
    print(summary)
    return cases,rows,results,original


if __name__=='__main__':
    audit()
