"""Check sealed inputs, first-attempt coverage, frozen scoring and exact citations offline."""
import json
from collections import Counter
import runpy
from pathlib import Path
from seal import PDF,HERE, OLD, ROOT, read, digest, original_pdf_checks, old_ids
from resume import parts
from run import prepare
from diagnose import diagnostic


def save(file, value):
    (HERE/file).write_text(json.dumps(value,indent=2,ensure_ascii=False),encoding='utf8')


def audit():
    tasks,db=prepare()
    frozen=read(HERE/'frozen.json')
    assert digest(HERE/'frozen.json')=='f381e308ef3826b10112468dbc5391910362e83712f9e0c7e769ada4f7ab2f1d'
    cases=frozen['cases']
    review=read(HERE/'review.json')
    assert len(cases)==len(set(c['question'] for c in cases))==50
    assert original_pdf_checks(cases)==read(HERE/'sources.json')
    prior=old_ids()
    assert len(prior)==53 and not prior.intersection(db)
    assert set(read(HERE/'isolation.json')['selected'].values())==set(db)
    history=list(parts())
    assert {p.name:digest(p) for p,_ in history}==review['parts']
    rows=[]
    previous=frozen['frozen_utc']
    for path,part in history:
        assert previous < part['started_utc'] and part['planned']==50-len(rows)
        assert part['model']=='deepseek-chat'
        previous=part['started_utc']
        for row in part['rows']:
            assert row['completed_utc']>=previous
            previous=row['completed_utc']
            rows.append(row)
    assert [r['id'] for r in rows]==[t[0] for t in tasks] and len(set(r['id'] for r in rows))==50
    calls=[call for r in rows for call in r['calls']]
    assert len(calls)<=100
    for r in rows:
        assert sum(x['phase'].startswith('workspace_research_') for x in r['calls'])<=3
        assert sum(x['phase']=='workspace_query_rewrite' for x in r['calls'])<=1
        if not r['calls']:
            assert r['refused'] and r['evidence_ready']['candidates']==0
    assert all(x['provider']=='deepseek' and x['model']=='deepseek-chat' for x in calls)
    for r in rows:
        if 'error' in r:
            assert 'paragraphs' not in r
            continue
        rewrite = any(x['phase']=='workspace_query_rewrite' for x in r['calls'])
        assert not rewrite
        # Actual method field from workspace_research.py, line 512. Pin by question.
        assert r['retrieval']==('lexical_with_source_overview' if r['id'] in ('F04','F14') else 'lexical')
        if r['evidence_ready']['candidates']==0:
            assert r['refused'] and not any(p['citations'] for p in r['paragraphs'])
    lookup = runpy.run_path(str(OLD/'audit.py'))
    import pypdfium2 as pdfium
    def page_text(file,page):
        with pdfium.PdfDocument(str(PDF/file)) as doc:
            return doc[page-1].get_textpage().get_text_bounded()
    lookup['evidence'].__globals__['page_text']=page_text
    cites=lookup['evidence'](cases,rows,db)
    save('citations.json',cites)
    mismatches=[(x['id'],x['paragraph'],x['citation']) for x in cites if not x['normalized_in_pdf']]
    print('Layout checks',mismatches)
    assert mismatches==[(q['id'],q['paragraph'],q['citation']) for q in read(HERE/'pdf-review.json')]
    ranks=diagnostic(cases,db)
    save('retrieval.json',ranks)
    groups={}
    failed=[]
    domains={}
    for c,r,v in zip(cases,rows,review['decisions'],strict=True):
        assert c['id']==r['id']==v['id']
        group=groups.setdefault(c['category'],dict(passed=0,total=0))
        group['total']+=1
        domain=domains.setdefault(c['domain'],dict(passed=0,total=0,single_passed=0,single_total=0))
        domain['total']+=1
        domain['single_total']+=int(c['category']=='single')
        domain['passed']+=int(v['verdict']=='pass')
        domain['single_passed']+=int(v['verdict']=='pass' and c['category']=='single')
        if v['verdict']=='pass':
            assert 'error' not in r and r['paragraphs']
            assert r['refused']==(c['category']=='unanswerable')
            if not r['refused']:
                ids={s['paper'] for p in r['paragraphs'] if p['kind']=='answer' for s in p['citations']}
                assert ids=={ref['paper_id'] for ref in c['refs']}
            group['passed']+=1
        else:
            failed.append(v)
            if v['verdict']=='timeout':
                assert r['error']['code']=='UPSTREAM_ERROR' and r['calls'][-1]['failure_kind']=='TIMEOUT'
                assert r['calls'][-1]['status']=='failed' and r['calls'][-1]['timeout_type']=='ReadTimeout'
            elif v['verdict']=='validation':
                assert r['error']['code']=='VALIDATION_ERROR'
            elif v['verdict']=='upstream':
                assert r['error']['code']=='UPSTREAM_ERROR'
            elif v['verdict']=='refused':
                assert r['refused'] and c['category']!='unanswerable'
            else:
                assert not r['refused']
                assert v['verdict'] in (('unsupported',) if c['category']=='unanswerable' else ('incomplete','citation'))
    result=dict(frozen_utc=frozen['frozen_utc'],first_call_run_started=history[0][1]['started_utc'],
                finished=previous,model=history[0][1]['model'],papers=len(db),excluded=len(prior),
                domains=domains,retrieval=dict(Counter(r.get('retrieval','no_final') for r in rows)),phases=dict(Counter(k['phase'] for k in calls)),
                rows=len(rows),passed=sum(x['passed'] for x in groups.values()),categories=groups,
                final_results=sum('paragraphs' in r for r in rows),
                failures=dict(Counter(x['verdict'] for x in failed)),calls=len(calls),
                status=dict(Counter(c['status'] for c in calls)),
                http=dict(Counter(str(c['http_status']) for c in calls)),
                reported_tokens=sum(c['total_tokens'] or 0 for c in calls),
                missing_usage=sum(c['total_tokens'] is None for c in calls),citations=len(cites),
                exact_in_chunk=sum(c['exact_in_chunk'] for c in cites),
                normalized_in_pdf=sum(c['normalized_in_pdf'] for c in cites),
                offline_all_reference_phrases_found=sum(all(a.get('rank') for a in z['papers']) for z in ranks if z['papers'][0]['page']),
                connection_retries=sum(c.get('connect_retries',0) for c in calls))
    save('audit.json',dict(**result,misses=failed))
    print(result)
    return cases,rows,review['decisions'],ranks


if __name__=='__main__':
    audit()
