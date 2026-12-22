"""Offline recalc of both scores, PDF citations and frozen inputs. Never calls the model."""
import json
import runpy
from collections import Counter
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parents[1]/'tests'))
from evaluate_research_50_retest import BASE, OUT, GOLD, digest, prepare, diagnose

original = runpy.run_path(str(BASE/'audit.py'))
read = original['read']


def audit():
    assert __debug__ and HERE == OUT
    _,db = prepare()
    frozen = read(HERE/'frozen.json')
    cases = frozen['cases']
    original['isolation'](frozen,db)
    assert original['references'](cases) == read(BASE/'sources.json')
    assert diagnose(cases,db) == read(HERE/'retrieval.json')
    result = []
    for directory in [BASE,HERE]:
        live = read(directory/'live.json')
        review = read(directory/'review.json')
        assert live['frozen_sha256'] == GOLD == digest(directory/'frozen.json')
        assert live['inputs_sha256'] == digest(directory/'inputs.json')
        assert live['runner_sha256'] == digest(HERE.parents[1]/'tests/evaluate_blind50.py')
        assert digest(directory/'live.json') == review['live_sha256']
        assert frozen['frozen_utc'] < live['started_utc']
        rows = live['rows']
        assert len(cases)==len(rows)==live['planned']==live['attempted']==50
        calls = [call for row in rows for call in row['calls']]
        assert len(calls)==live['calls']
        assert all(x['provider']=='deepseek' and x['model']==live['model']=='deepseek-chat' for x in calls)
        assert all(x['completed_utc']>=live['started_utc'] for x in rows)
        assert all(x.get('retrieval')=='lexical' for x in rows if 'paragraphs' in x)
        citations = original['evidence'](cases,rows,db)
        if directory == HERE:
            (HERE/'citations.json').write_text(json.dumps(citations,indent=2),encoding='utf8')
        unmatched = [c for c in citations if not c['normalized_in_pdf']]
        reviewed = read(HERE/'pdf-review.json') if directory==HERE else []
        def key(c):
            return c['id'], c['paragraph'], c['citation']
        assert list(map(key,unmatched)) == list(map(key,reviewed))
        flagged = {c['id'] for c in unmatched}
        print(directory.name, len(citations),'PDF text mismatches',unmatched)
        categories = {}
        passed = []
        for case,row,v in zip(cases,rows,review['decisions'],strict=True):
            assert case['id']==row['id']==v['id']
            group = categories.setdefault(case['category'],dict(total=0,passed=0))
            group['total'] += 1
            if v['verdict']!='pass':
                continue
            assert 'error' not in row and row['paragraphs']
            assert row['refused']==(case['category']=='unanswerable')
            if not row['refused']:
                ids = {c['paper'] for p in row['paragraphs'] if p['kind']=='answer' for c in p['citations']}
                assert ids == {r['paper_id'] for r in case['refs']}
                for ref in case['refs']:
                    assert any(c['id']==case['id'] and c['file']==ref['file'] and c['normalized_in_pdf']
                               for c in citations)
            passed.append(case['id'])
            group['passed']+=1
        result.append(dict(passed=passed,score=len(passed)/len(rows),categories=categories,
                           calls=len(calls),statuses=dict(Counter(x['status'] for x in calls)),
                           http=dict(Counter(x['http_status'] for x in calls)),
                           recorded_tokens=sum(x['total_tokens'] or 0 for x in calls),
                           missing_usage=sum(x['total_tokens'] is None for x in calls),
                           citations=len(citations),pdf_text_match=len(citations)-len(unmatched),
                           pdf_text_only_passed=len(set(passed)-flagged),started=live['started_utc'],finished=rows[-1]['completed_utc']))
    before,after = result
    assert before['finished'] < after['started']
    report = dict(before=before,after=after,
                  recovered=sorted(set(after['passed'])-set(before['passed'])),
                  regressed=sorted(set(before['passed'])-set(after['passed'])),
                  failed=[c['id'] for c in cases if c['id'] not in after['passed']])
    (HERE/'audit.json').write_text(json.dumps(report,indent=2),encoding='utf8')
    print(after,report['failed'],report['regressed'])


if __name__=='__main__':
    audit()
