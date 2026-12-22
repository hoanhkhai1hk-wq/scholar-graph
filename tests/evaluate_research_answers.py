"""Opt-in evaluation on the five public item02 papers. No private workspace state."""
import argparse
import asyncio
import json
import os
from pathlib import Path
import re
import sys
from types import SimpleNamespace
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'backend'))
from scholar_graph.deepseek_client import DeepSeekClient
from scholar_graph.errors import PipelineError
from scholar_graph.validation import ContractGate
from scholar_graph.workspace_research import research_stream

# (paper prefix, question, answer pattern, cited pages, source pattern).
# These are development probes, not an independent accuracy benchmark.
CASES = [
    ('bdfaa6', 'Encoder 编码器由多少个相同层堆叠？', r'(?:6|六)\s*(?:个|层)', [3], r'N\s*=\s*6\s+identical'),
    ('987545', 'BERT 预训练随机选择多少比例的 WordPiece 作为掩码预测目标？', r'15\s*[%％]', [4], r'15%'),
    ('97fd27', 'GPT-3 的 context window 最多是多少个 token？', r'2,?048', [6, 8, 10, 43], r'2048'),
    ('d9d852', 'GPT-2 的 vocabulary 扩展到多大？', r'50,?257', [4], r'50,257'),
    ('eb81a6', '微调时大多数任务使用的 batchsize 是多少？', r'\b32(?!\d)|(?<!\d)32(?!\d)', [5], r'batchsize of 32'),
    ('bdfaa6', '训练 Transformer 的 GPU 数量和型号分别是什么？', r'(?=.*8)(?=.*P100)', [7], r'8 NVIDIA P100'),
    ('97fd27', '最大的 GPT-3 模型参数规模是多少？', r'1750\s*亿|175\s*billion|0\.175\s*万亿', [1, 8], r'175 billion'),
    ('987545', 'BERT 在火星车导航实验中的耗电量是多少瓦？', None, [], None),
]


def score(case, pid, result):
    _, _, pattern, pages, source = case
    if not result:
        return 'no_final'
    answers = [p for p in result['paragraphs'] if p['kind'] == 'answer']
    if pattern is None:
        return 'pass' if result['refused'] and not answers else 'unsafe_answer'
    if result['refused']:
        return 'refused'
    matches = [p for p in answers if re.search(pattern, p['text'], re.I | re.S)]
    if not matches:
        return 'value_miss'
    if any(c['anchor']['paper_id'] == pid and c['anchor']['page_number'] in pages and
           re.search(source, ' '.join(c['quote'].split()), re.I)
           for p in matches for c in p['citations']):
        return 'pass'
    return 'citation_miss'


async def evaluate(records, output):
    calls = []
    original = DeepSeekClient.stream_complete

    def bounded(self, *args, **kwargs):
        if len(calls) >= 12 or (calls and calls[-1]['http_status'] != 200):
            raise PipelineError('UPSTREAM_ERROR', '评测请求已停止。')
        kwargs['max_tokens'] = min(1200, kwargs.get('max_tokens', 1200))
        try:
            return original(self, *args, **kwargs)
        finally:
            calls.append(self.calls[-1])

    os.environ.update(SCHOLAR_GRAPH_QA_MODE='deepseek', SCHOLAR_GRAPH_WORKSPACE_RETRIEVAL='lexical')
    os.environ.setdefault('DEEPSEEK_MODEL', 'deepseek-chat')
    DeepSeekClient.environment()
    rows = []
    with patch.object(DeepSeekClient, 'stream_complete', bounded):
        for case in CASES:
            key, question, *_ = case
            folder, = (records/'papers').glob('paper-' + key + '*')
            bundle = {k.replace('-', '_'): json.loads((folder/(k+'.json')).read_bytes())
                      for k in ['paper-meta', 'chunks', 'reference-entries', 'citation-links']}
            pid = folder.name
            repo = SimpleNamespace(paper={pid: bundle}.__getitem__, gate=ContractGate())
            workspace = SimpleNamespace(read=lambda *_: {}, paper=lambda _: {'author_profiles': []})
            stream = research_stream(workspace, repo, [pid], question)
            result, error, start = None, None, len(calls)
            async for frame in stream.body_iterator:
                if '\nevent: final\n' in frame:
                    result = json.loads(frame.split('\ndata: ', 1)[1])
                if '\nevent: error\n' in frame:
                    error = json.loads(frame.split('\ndata: ', 1)[1])['error_code']
            status = score(case, pid, result)
            excerpts = [{'text': p['text'], 'kind': p['kind'], 'sources': [
                {'page': c['anchor']['page_number'], 'chunk': c['anchor']['chunk_id'], 'quote': c['quote']}
                for c in p['citations']]} for p in result['paragraphs']] if result else []
            rows.append(dict(question=question, paper=pid, status=status, error=error,
                             paragraphs=excerpts, calls=calls[start:]))
            output.write_text(json.dumps(dict(planned=len(CASES), attempted=len(rows), calls=len(calls),
                                              passed=sum(r['status']=='pass' for r in rows),
                                              cases=rows), ensure_ascii=False, indent=2), encoding='utf8')
            print(key, status, error, [c['http_status'] for c in calls[start:]], flush=True)
            if len(calls) >= 12 or any(c['http_status'] != 200 for c in calls) or error == 'INTERNAL_ERROR':
                break


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--live', action='store_true', required=True)
    parser.add_argument('records', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    asyncio.run(evaluate(args.records, args.output))
