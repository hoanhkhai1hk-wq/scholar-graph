"""Rebuild the offline audit and readable case log from the recorded first run."""
from html import escape
from audit import audit
from seal import HERE,read
from failure_checks import check


def render():
    cases,rows,decisions,ranks=audit()
    probes={r['id']:r for r in check()}
    layout=read(HERE/'pdf-review.json')
    downloads={r['file']:r['version'] for r in read(HERE/'downloads.json')}
    labels={'pass':'通过','citation':'引文不支持','incomplete':'漏答','refused':'误拒答','unsupported':'应拒未拒','validation':'校验拦截','upstream':'上游错误','timeout':'超时'}
    page=['# 第五轮 50 题首测记录','','[验收报告](README.md) · [失分对照](failures.md) · [完整引文与片段编号](live.json)','',
          '页码按 PDF 第一页起算。引文编号对应原始运行记录中的段落和引用次序。下列判分按冻结标准逐题复核，程序负责检查引文与统计。','']
    fail=['# 第五轮失分记录','','[逐题记录](per-question.md) · [关键词复核](failure-checks.json) · [候选名次](retrieval.json)','',
          '关键词命中用原稿及离线候选对照。数字表示归一化后的字面匹配名次，空缺不排除等义表述。离线回放用初始词法查询，实际的双语改写结果如未记录则不推断。','']
    for c,r,v,g in zip(cases,rows,decisions,ranks,strict=True):
        key=c['id']
        assert key==g['id']
        refs={x['paper_id']:x['file'] for x in c['refs']}
        lines=[c['domain']+'　**'+c['question']+'**','','标准答案　'+c['gold'],'',
               '判定　**'+labels[v['verdict']]+'**。'+v['reason'],'',
               '运行记录　'+r.get('retrieval','未返回终态')+'，候选 '+str(r.get('evidence_ready',{}).get('candidates','未知'))+' 条。'+'、'.join(k['phase']+' HTTP '+str(k['http_status'])+' '+k['status'] for k in r['calls']),'']
        for x,m in zip(c['refs'],g['papers'],strict=True):
            f=x['file']
            label='第 '+str(x['page'])+' 页，参考短语在离线候选中'+('排第 '+str(m['rank'])+' 位' if m['rank'] else '未命中') if x['page'] else '全文核查，未找到所问条件'
            lines+=['- ['+f+'](https://arxiv.org/pdf/'+downloads[f]+')　'+label]
        lines+=['','**实际输出**','']
        if 'error' in r:
            lines+=[r['error']['code']+'　'+escape(r['error']['message']),'']
        for j,p in enumerate(r.get('paragraphs',[]),1):
            lines+=['> '+escape(p['text']).replace('\n',' '),'']
            for n,s in enumerate(p['citations'],1):
                lines+=['- 引文 '+str(j)+'.'+str(n)+'　'+refs[s['paper']]+' 第 '+str(s['page'])+' 页，片段 `'+s['chunk'].split('-')[-1]+'`']
            lines+=['']
        for x in layout:
            if x['id']==key: lines+=['版面核对　'+x['note'],'']
        page+=['## '+key,'']+lines
        if key in probes:
            fail+=['## '+key,'']+lines+['| 论文及核对词组 | PDF 页码 | 离线候选名次 |','|---|---|---|']
            for item in probes[key]['terms']:
                fmt=lambda nums:'、'.join(map(str,nums)) or '未命中'
                fail+=['| '+item['file']+' '+item['phrase']+' | '+fmt(item['pdf_pages'])+' | '+fmt(item['candidate_ranks'])+' |']
            fail+=['']
    for f,content in [('per-question.md',page),('failures.md',fail)]:
        (HERE/f).write_text('\n'.join(content).strip()+'\n',encoding='utf8')


if __name__=='__main__':
    render()
