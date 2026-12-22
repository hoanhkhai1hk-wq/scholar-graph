"""Extractive comparison: category hints never become unsupported summaries."""
import re

from .errors import PipelineError
from .comparison_checks import BENCHMARK, METRIC, compare_rows, unique
from .evidence_notes import EvidenceNotes
from .formula_quality import filter_formula_evidence
from .validation import chunk_anchor
from .workspace import now

FIELDS = {
    'method': ('方法', r'\b(?:method|approach|architecture|encoder|decoder|propose|we introduce|our model)\b|方法|架构|提出'),
    'dataset': ('数据集', r'\b(?:dataset|data set|corpus|corpora|benchmark|SQuAD|ImageNet|CIFAR|GLUE|MNLI|COCO|training data|WMT\s?\d+)\b|数据集|语料'),
    'result': ('结果', r'\b(?:BLEU|accuracy|F1|recall|precision|perplexity|ROUGE|outperform|achieve[sd]?|experimental results)\b|实验结果|准确率|召回率'),
    'limitation': ('局限', r'\b(?:limitation[s]?|limited to|we do not|we cannot|future work|remains challenging)\b|局限|未来工作|尚未|不足之处'),
}


def result_specificity(quote):
    """Prefer concrete, attributable results over generic achievement wording."""
    if not unique(METRIC, quote):
        return 0
    if re.search(r'\[[^\]]{1,24}\]\s+(?:achieves?|reports?|obtains?)', quote, re.I):
        return -2
    before = re.compile(r'(?<![\w.])\d+(?:\.\d+)?%?\s*$', re.I)
    after = re.compile(r'^\s*(?:score\s*)?(?:of|is|was|=|:|为|达到)?\s*\d+(?:\.\d+)?%?', re.I)
    has_measurement = any(before.search(quote[:m.start()]) or after.search(quote[m.end():])
                          for m in METRIC.finditer(quote))
    return 1 + 2 * bool(unique(BENCHMARK, quote)) + 2 * has_measurement


def excerpt(text, match):
    start = max(0, match.start() - 100)
    boundary = text.rfind('. ', start, match.start())
    if boundary >= start:
        start = boundary + 2
    return text[start:start + 600].strip()


def build_matrix(workspace, group):
    notes = EvidenceNotes(workspace)
    rows, cache = [], {}
    for pid in group['paper_ids']:
        try:
            paper = workspace.paper(pid)['paper']
            bundle = workspace.repository.paper(pid)
        except PipelineError:
            paper = {'id': pid, 'title': None}
            bundle = {'chunks': [], 'paper_meta': paper}
        cells = {}
        layout = workspace.layout_pages(pid)
        for key, (label, pattern) in FIELDS.items():
            candidates = []
            for chunk in bundle['chunks']:
                if chunk['type'] not in ('text', 'table') or not chunk.get('bbox'):
                    continue
                raw = chunk['text'].strip()
                normalized_heading = lambda value: re.sub(r'\s+', ' ', re.sub(r'^[\d.\s]+', '', value)).strip().casefold()
                if (chunk['section_path'] and normalized_heading(raw) == normalized_heading(chunk['section_path'][-1])):
                    continue
                if len(raw) < 45 and len(re.findall(r'[\u4e00-\u9fff]', raw)) < 14:
                    continue
                match = re.search(pattern, chunk['text'], re.I)
                if not match:
                    continue
                quote = excerpt(chunk['text'], match)
                # Bibliography/intro mentions alone should not populate a factual cell.
                path = ' / '.join(chunk['section_path'])
                if re.search(r'\b(?:references|bibliography|related work)\b|参考文献|相关工作', path, re.I):
                    continue
                score = 3 if re.search(pattern, path, re.I) else 0
                if key == 'result':
                    score += result_specificity(quote)
                if key == 'method' and re.search(r'\b(?:abstract|introduction)\b', path, re.I):
                    score -= 2
                candidates.append((score, chunk, quote))
            candidates.sort(key=lambda row: (-row[0], row[1]['page_number'], row[1]['chunk_id']))
            citations = []
            for _, chunk, quote in candidates:
                allowed, _ = filter_formula_evidence([bundle], [{'anchor': chunk_anchor(chunk), 'quote': quote}],
                                                      layout_pages=layout)
                if not allowed:
                    continue
                try:
                    source, _ = notes._source(pid, chunk['chunk_id'], chunk['page_number'], quote, cache)
                except PipelineError:
                    continue
                citations.append(source)
                break
            cells[key] = {'status': 'source_excerpt' if citations else 'pending',
                          'text': citations[0]['quote'] if citations else None,
                          'citations': citations, 'human_review': 'unrecorded'}
        rows.append({'paper': paper, 'cells': cells})
    return {'group_id': group['id'], 'group_version': group['version'], 'generated_at': now(),
            'method': 'extractive_source_candidates', 'columns': [{'key': k, 'label': v[0]} for k, v in FIELDS.items()],
            'rows': rows, 'checks': compare_rows(rows), 'scope': '原文摘录候选；分类和跨论文可比性待人工核对，不生成无依据总结。'}
