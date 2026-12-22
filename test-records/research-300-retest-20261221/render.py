"""Produce offline, per-case inspection records from the recorded reviews."""
from html import escape
from audit import HERE, audit, read


def line(s):
    return escape(s, quote=False).replace('|', '&#124;').replace('\n', ' ')


def render():
    cases, rows, results, prior = audit()
    notes = {(x['id'], x['paragraph'], x['citation']): x['note']
             for x in read(HERE/'pdf-review.json')}
    pages = ['# 六轮复测逐题记录', '',
             '页码按 PDF 文件页序计。上次取前五轮最近联合复测和第六轮首次盲测。核对过程和计分规则见[验收报告](README.md)。', '']
    issues = ['# 前后至少一次未通过的题目', '',
              '点击题号查看题面、标准答案、实际输出和原文。上次和本次的原因分别记录。', '',
              '| 题号 | 上次 | 本次 |', '|---|---|---|']
    for q, r, v, old in zip(cases, rows, results, prior, strict=True):
        key = q['id']
        labels = {'pass':'通过', 'incomplete':'不完整', 'validation':'未通过校验',
                  'upstream':'上游失败', 'refused':'误拒答','unsupported':'应拒未拒','incorrect':'回答有误','citation':'引文不足'}
        prev = '通过' if old['verdict']=='pass' else '未通过'
        current = labels[v['verdict']]
        if prev != '通过' or current != '通过':
            issues.append(f"| [{key}](per-question.md#{key.lower()}) | {prev}。{line(old['reason'])} | {current}。{line(v['reason'])} |")
        files = {s['paper_id']:s['file'] for s in q['refs']}
        pages += ['## '+key, '', '**'+line(q['question'])+'**', '',
                  '冻结答案　'+line(q['gold']), '']
        for ref in q['refs']:
            origin = f"第 {ref['page']} 页　{line(ref['phrase'])}" if ref['page'] else '无对应事实，预期拒答'
            pages += [f"- `{ref['file']}`　{origin}"]
        if 'evidence_ready' in r:
            pages += ['', '候选条数　'+str(r['evidence_ready']['candidates'])]
        pages += ['', f"上次{prev}。{line(old['reason'])}", '',
                  f"**本次{current}**。{line(v['reason'])}", '',
                  '模型调用　'+'、'.join(f"HTTP {c['http_status']} {c['status']}（{c['elapsed_seconds']:.3f} 秒）" for c in r['calls']), '']
        if 'error' in r:
            pages += [r['error']['code']+'　'+line(r['error']['message']), '']
        for k, p in enumerate(r.get('paragraphs', []), 1):
            pages += ['> '+line(p['text']), '']
            for n, s in enumerate(p['citations'], 1):
                pages += [f"- 引文 {k}.{n}　`{files[s['paper']]}` 第 {s['page']} 页　{line(s['quote'])}"]
                if (key,k,n) in notes:
                    pages += ['  - 版面复核　'+line(notes[key,k,n])]
            pages += ['']
    for path, content in [('per-question.md', pages), ('issues.md', issues)]:
        (HERE/path).write_text('\n'.join(content).rstrip()+'\n', encoding='utf8')


if __name__=='__main__':
    render()
