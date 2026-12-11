"""UTF-8 Markdown / BibTeX / RIS without inventing bibliographic metadata."""
import html
import hashlib
import re
from urllib.parse import quote, urlencode, urlsplit

from .errors import PipelineError


def reader_link(note, origin):
    try:
        parsed = urlsplit(origin)
        port = parsed.port
    except ValueError:
        raise PipelineError('VALIDATION_ERROR', '导出回源链接需要有效的网站地址。')
    if (parsed.scheme not in ('http', 'https') or not parsed.hostname or parsed.username or parsed.password
            or parsed.path not in ('', '/') or parsed.query or parsed.fragment or '\\' in origin
            or any(c.isspace() or ord(c) < 32 for c in origin)
            or not re.fullmatch(r'(?:\[[0-9a-fA-F:]+\]|[a-zA-Z0-9.-]+)(?::[0-9]+)?', parsed.netloc)
            or port == 0):
        raise PipelineError('VALIDATION_ERROR', '导出回源链接需要有效的网站地址。')
    anchor = note['source']['anchor']
    return origin.rstrip('/') + '/read/' + quote(anchor['paper_id'], safe='') + '?' + urlencode({
        'page': anchor['page_number'], 'chunk': anchor['chunk_id']})


def markdown_text(value):
    # Keep stored text literal: it cannot inject headings, HTML or new links.
    value = html.escape(str(value), quote=False)
    return re.sub(r'([\\`*_{}\[\]()#+.!|>~\-])', r'\\\1', value)


def bibtex_text(value):
    table = {'\\': r'\textbackslash{}', '{': r'\{', '}': r'\}', '%': r'\%', '&': r'\&',
             '#': r'\#', '_': r'\_', '$': r'\$', '~': r'\textasciitilde{}', '^': r'\textasciicircum{}'}
    return ''.join(table.get(c, c) for c in ' '.join(str(value).split()))


def bibliography(notes, kind):
    papers = {n['paper']['id']: n['paper'] for n in notes}
    records = []
    for identity, paper in papers.items():
        # Keep each known author as a BibTeX literal name; do not guess surnames.
        url = ('https://doi.org/' + paper['doi'] if paper.get('doi') else
               'https://arxiv.org/abs/' + paper['arxiv_id'] if paper.get('arxiv_id') else None)
        fields = {k: v for k, v in {'title': paper.get('title'), 'year': paper.get('year'),
                                   'doi': paper.get('doi'), 'url': url}.items() if v is not None and v != ''}
        if kind == 'bibtex':
            key = 'sg' + re.sub('[^a-zA-Z0-9]', '', identity) + 'x' + hashlib.sha256(identity.encode()).hexdigest()[:10]
            lines = ['@misc{' + key + ',']
            lines += [f'  {k} = {{{bibtex_text(v)}}},' for k, v in fields.items()]
            if paper['authors']:
                names = ' and '.join('{' + bibtex_text(a) + '}' for a in paper['authors'])
                lines.append('  author = {' + names + '},')
            if paper.get('arxiv_id'):
                lines += ['  eprint = {' + bibtex_text(paper['arxiv_id']) + '},', '  archivePrefix = {arXiv},']
            lines.append('}')
        else:
            clean = lambda value: ' '.join(str(value).split())
            lines = ['TY  - GEN', 'ID  - ' + clean(identity)]
            lines += ['AU  - ' + clean(a) for a in paper['authors']]
            lines += [tag + '  - ' + clean(fields[key]) for tag, key in
                      [('TI', 'title'), ('PY', 'year'), ('DO', 'doi'), ('UR', 'url')] if key in fields]
            if paper.get('arxiv_id'):
                lines.append('AN  - arXiv:' + clean(paper['arxiv_id']))
            lines.append('ER  - ')
        records.append('\n'.join(lines))
    return '\n\n'.join(records) + ('\n' if records else '')


def export_notes(notes, kind, origin=None):
    if not notes:
        raise PipelineError('VALIDATION_ERROR', '当前筛选下没有可导出的证据笔记。')
    unavailable = [n['id'] for n in notes if not n.get('source_available')]
    if unavailable:
        raise PipelineError('VALIDATION_ERROR', '部分笔记的原文已不可定位，本次未导出；请恢复来源后重试。')
    if kind in ('bibtex', 'ris'):
        return bibliography(notes, kind)
    if not origin:
        raise PipelineError('VALIDATION_ERROR', 'Markdown 导出缺少网站地址，无法生成完整回源链接。')
    sections = ['# 证据笔记', '', '原文依据与个人批注分别记录；收藏不代表已经人工核对。']
    for note in notes:
        anchor = note['source']['anchor']
        sections += ['', '## ' + markdown_text(note['paper']['title'] or note['paper']['id']), '',
                     '创建：' + note['created_at'] + '；更新：' + note['updated_at'], '',
                     '### 原文依据', '',
                     '\n'.join('> ' + markdown_text(line) for line in note['source']['quote'].splitlines()), '',
                     f'[返回原文 · 第 {anchor["page_number"]} 页](<{reader_link(note, origin)}>)', '',
                     '章节：' + markdown_text(' / '.join(anchor['section']) or '未识别'),
                     '段落：' + markdown_text(anchor['chunk_id']),
                     '段落位置：' + str(note['source']['location']['bbox']),
                     '人工核对：未记录', '', '### 个人批注（个人判断）', '',
                     markdown_text(note['annotation']) if note['annotation'] else '未添加个人批注。']
    return '\n'.join(sections) + '\n'
