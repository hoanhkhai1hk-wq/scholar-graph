"""Synthetic retrieval and strict numeric checks independent of the live papers."""
import pytest

from scholar_graph.errors import PipelineError
from scholar_graph.research_passages import supplement_passages
from scholar_graph.validation import ContractGate
from scholar_graph.workspace_research import validate_research, evidence_instructions
from test_research_coverage import paper


def ranked(n):
    return [dict(anchor=dict(chunk_id=str(i)), quote='Calibration reading ' + str(i))
            for i in range(n)]


@pytest.mark.parametrize('question,source', [
    ('数据增强的样本来自哪里？', 'Samples were retained for augmentation.'),
    ('传感器怎样过滤噪声？', 'We filter acoustic noise before calibration.'),
    ('遮挡起点在哪里？', 'Masking starts after the calibration signal.'),
    ('小批量样本如何选择？', 'We select a mini-batch of samples by altitude.'),
    ('干扰项如何抽取？', 'Distractors were sampled from a pool of notes.'),
    ('图像描述怎样生成？', 'A recurrent module generates descriptions.'),
])
def test_exact_technical_window(question, source):
    bundle = paper('metrics', source)
    bundle['chunks'][0]['section_path'] = []
    rows = supplement_passages(bundle, question, [], 12)
    assert len(rows) == 1 and rows[0]['quote'] == source
    ContractGate().anchor(rows[0]['anchor'], [bundle], quote=source)


def test_reserve_distinct_query_condition_under_pressure():
    bundle = paper('lab', 'Our abstract summarizes findings about acoustic monitoring. ' * 40)
    pool = ranked(24)
    pool[-1]['quote'] = 'The sensor boundary is near the inlet.'
    result = supplement_passages(bundle, '传感器边界与噪声过滤有关吗？', pool, 24)
    assert len(result) == 24 and result[0] == pool[0] and pool[-1] in result


def test_containment_is_anchor_local():
    bundle = paper('lab', 'Additional note.')
    short = 'The optical instrument was calibrated.'
    pool = ranked(12)
    pool[0]['quote'] = short + ' Other details.'
    pool[1] = dict(anchor=pool[0]['anchor'], quote=short)
    pool[2]['quote'] = short
    result = supplement_passages(bundle, '光谱', pool, 8)
    assert pool[1] not in result and pool[2] in result and len(result) == 8


def test_explicit_refusal_does_not_authorize_unsupported_digits():
    q = '传感器 v8 在室外的误差？'
    assert 'without numbers' in evidence_instructions(q, 1)
    value = dict(refused=True, paragraphs=[dict(text='没有 74% 的测量依据。',
                                                citations=[], kind='limitation')])
    with pytest.raises(PipelineError, match='数值'):
        validate_research(value, [], [paper('exp', 'An instrument.')], ContractGate(), q)


def test_repeated_term_does_not_create_evidence():
    doc = paper('lab', 'One distractor or multiple distractors.')
    assert not supplement_passages(doc, '干扰项如何抽取？', [], 12)
