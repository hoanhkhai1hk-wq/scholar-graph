"""Small local development set measuring source recall, not model answer accuracy."""
import argparse
import json
from pathlib import Path
import re
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "backend"))

from scholar_graph.formula_quality import filter_formula_evidence
from scholar_graph.grounded_model import evidence_candidates
from scholar_graph.research_agents import candidate_depth, plan_query, prioritize_passages

# Prefixes identify the specific PDF revisions in the item02 acceptance library.
QUESTIONS = [
    ("bdfaa6", "编码器有多少层？", 3, r"encoder.{0,80}N = 6 identical"),
    ("bdfaa6", "解码器有几层？", 3, r"decoder.{0,80}N = 6 identical"),
    ("bdfaa6", "预热步数是多少？", 7, r"warmup_steps = 4000"),
    ("bdfaa6", "训练使用的显卡是什么？", 7, r"8 NVIDIA P100"),
    ("bdfaa6", "采用了哪种子词分词？", 7, r"byte-pair encoding"),
    ("987545", "掩码比例是多少？", 4, r"(mask|chooses) 15%"),
    ("987545", "预训练使用的训练语料是什么？", 5, r"BooksCorpus"),
    ("d9d852", "词表扩展到多大？", 4, r"50,257"),
    ("d9d852", "训练数据有哪些？", 3, r"WebText, contains"),
    ("97fd27", "上下文窗口长度是多少？", 6, r"ctx = 2048"),
    ("97fd27", "模型参数规模是多少？", 1, r"175 billion"),
    ("eb81a6", "预训练语料是什么？", 4, r"BooksCorpus"),
    ("eb81a6", "最大学习率是多少？", 5, r"2.5e-4"),
    ("eb81a6", "微调批次大小是多少？", 5, r"batchsize of 32"),
]


def evaluate(records):
    rows = []
    for key, question, page, expected in QUESTIONS:
        folder, = (records / 'papers').glob('paper-' + key + '*')
        bundle = {k.replace('-', '_'): json.loads((folder / (k+'.json')).read_bytes())
                  for k in ['paper-meta', 'chunks']}
        result = dict(question=question, paper=folder.name, page=page)
        for mode, query in [('before', question), ('after', plan_query(question))]:
            depth = candidate_depth(question, 48) if mode == 'after' else 48
            candidates = evidence_candidates(bundle, query, limit=depth)
            if mode == 'after':
                candidates = prioritize_passages(candidates, question)[:48]
            kept, _ = filter_formula_evidence([bundle], candidates)
            result[mode] = next((i for i, row in enumerate(kept, 1)
                                 if row['anchor']['page_number'] == page and
                                 re.search(expected, ' '.join(row['quote'].split()), re.I)), None)
        rows.append(result)
    return {'scope': 'local lexical candidates after formula text filtering, no model or vector calls',
            'top5': {key: sum(0 < (r[key] or 0) <= 5 for r in rows) for key in ['before', 'after']},
            'total': len(rows), 'cases': rows}


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('records', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    results = evaluate(args.records)
    args.output.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding='utf8')
    print(results['top5'])
    for row in results['cases']:
        print(row['question'], row['before'], row['after'])
