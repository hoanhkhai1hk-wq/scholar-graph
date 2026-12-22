"""Excel-friendly case list, transition checks and evidence fingerprints. Offline only."""
from audit import load, before, BASE, G, HERE, ROOT, read, save, digest
from collections import Counter
import csv


def export():
    cases,db,rows=load()
    prior=before(BASE)+before(G)
    scores=read(HERE/'review.json')['decisions']
    stats=read(HERE/'audit.json')
    names={'pass':'通过','incomplete':'漏答','validation':'校验拦截','refused':'误拒答',
           'upstream':'上游错误','citation':'引文不足','incorrect':'有误','unsupported':'未拒答'}
    categories={'single':'单篇','multi':'跨篇','unanswerable':'应拒答'}
    tally=Counter()
    calls=0
    with (HERE/'results.csv').open('w',encoding='utf-8-sig',newline='') as f:
        writer=csv.writer(f)
        writer.writerow(['题号','题型','前次判定','本次判定','变化','问题','冻结参考答案','本次回答或错误','本次依据或失分原因','引用位置','模型调用次数'])
        for c,r,old,new in zip(cases,rows,prior,scores,strict=True):
            assert c['id']==r['id']==old['id']==new['id']
            a,b=[v['verdict']=='pass' for v in (old,new)]
            tag='保持通过' if a and b else '新增失分' if a else '恢复' if b else '仍未通过'
            tally[tag]+=1
            calls+=len(r['calls'])
            files={s['paper_id']:s['file'] for s in c['refs']}
            citations=dict.fromkeys(files[x['paper']]+' p.'+str(x['page'])
                         for p in r.get('paragraphs',[]) for x in p['citations'])
            answer=' '.join(p['text'] for p in r.get('paragraphs',[])) or r['error']['message']
            data=[r['id'],categories[c['category']],names[old['verdict']],names[new['verdict']],tag,
                  c['question'],c['gold'],answer,new['reason'],' / '.join(citations),str(len(r['calls']))]
            writer.writerow(["'"+s if s.lstrip().startswith(('=','+','-','@')) else s for s in data])
    total=stats['combined']
    assert total['total']==len(cases)==len(rows)==300 and len(db)==63
    assert tally['保持通过']+tally['新增失分']==total['before']
    assert tally['保持通过']+tally['恢复']==total['after']
    assert calls==total['calls']
    paths=['backend/scholar_graph/research_passages.py','backend/scholar_graph/workspace_research.py',
           'backend/scholar_graph/deepseek_client.py','tests/test_research_context_windows.py']
    save(HERE/'final-code.json',{k:digest(ROOT/k) for k in paths})
    print(tally, calls)


if __name__=='__main__':
    export()
