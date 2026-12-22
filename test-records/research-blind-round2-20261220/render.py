"""Rebuild the per-question review without using the network."""
from audit import audit, HERE

names={'pass':'通过','refused':'误拒答','timeout':'请求超时','incorrect':'数值错误'}


def render():
    cases,rows,decisions,ranks=audit()
    out=['# 第二轮 50 题逐题核对','','[验收报告](README.md) · [题集](frozen.json) · [复核判定](review.json) · [C01 至 C14](live.json) · [C15 至 C50](part-15.json)','',
         '按 PDF 物理页编号。下列原文引文仅为阅读合并空白，原始字串和片段编号保存在请求结果中。名次来自单独的词法检索回放。等义证据也可计分。','']
    for c,r,v,rank in zip(cases,rows,decisions,ranks,strict=True):
        assert c['id']==rank['id']
        out.extend(['## '+c['id']+' '+names[v['verdict']],'','**题目**　'+c['question'],'','**冻结答案**　'+c['gold'],'','**核对**　'+v['reason'],''])
        files={f['paper_id']:f['file'] for f in c['refs']}
        for ref,x in zip(c['refs'],rank['papers'],strict=True):
            if ref['page']:
                pos='第 '+str(x['rank'])+' 位' if x['rank'] else '未命中完整短语'
                out.append(f"- `{ref['file']}` 第 {ref['page']} 页 · {ref['phrase']} · 候选{pos}")
            else:
                out.append(f"- `{ref['file']}` · 证据不足核查词 {ref['phrase']}。未检出该词不能证明整篇没有相关语义。")
        out.extend(['',f"**系统结果**　{len(r['calls'])} 次调用",''])
        if 'error' in r:
            last=r['calls'][-1]
            out.extend([f"> {r['error']['code']} · {last['failure_kind']} · {last['elapsed_seconds']:.3f} 秒 · {r['error']['message']}",''])
        for p in r.get('paragraphs',[]):
            out.extend(['> '+' '.join(p['text'].split()),''])
            for ref in p['citations']:
                quote=' '.join(ref['quote'].split()).replace('<','&lt;').replace('>','&gt;')
                out.append(f"- `{files[ref['paper']]}` 第 {ref['page']} 页 · "+quote)
            if p['citations']:
                out.append('')
    (HERE/'per-question.md').write_text('\n'.join(out),encoding='utf8')


if __name__=='__main__':
    render()
