"""New guardrails use unrelated examples, never gold answers from the holdout."""
import json

import pytest

from scholar_graph.errors import PipelineError
from scholar_graph.research_agents import plan_query, prioritize_passages
from scholar_graph.validation import ContractGate
from scholar_graph.workspace_research import SYSTEM, validate_research
from test_workspace_research import material


def validate(patch):
    bundle, evidence = material()
    paragraph = dict(text='当前得分为 28.4 BLEU。', kind='answer',
                     citations=[dict(evidence_id='e1', quote='The current score is 28.4 BLEU.')])
    paragraph.update(patch)
    return validate_research(dict(refused=False, paragraphs=[paragraph], calculations=[]),
                             evidence, [bundle], ContractGate(), '当前得分是多少？')


@pytest.mark.parametrize('change,field', [
    ({'kind': 'answer|limitation'}, 'kind'),
    ({'kind': 'summary'}, 'kind'),
    ({'text': None}, 'text'),
    ({'text': ''}, 'text'),
    ({'citations': {}}, 'citations'),
    ({'other': 'extra'}, '三个字段'),
    ({'citations': []}, '缺少原文'),
    ({'citations': [{'evidence_id':'e1','quote':'Modified source'}]}, '改写'),
    ({'citations': [{'evidence_id':'e9','quote':'The current score is 28.4 BLEU.'}]}, '不存在'),
    ({'text':'当前得分为 68.5 BLEU。'}, '数值'),
])
def test_invalid_structure_and_evidence_still_rejected(change, field):
    with pytest.raises(PipelineError, match=field):
        validate(change)


@pytest.mark.parametrize('text', [
    '模型使用线性更新，表达式是 X + ∆X = X + UV。',
    '编码结果为 z = x + y。',
    '根据计算，结果是 p×q＝t。',
    '示意关系为 x₀ + y₀ = z₀。',
])
def test_prose_must_not_smuggle_equations(text):
    with pytest.raises(PipelineError, match='行内公式'):
        validate({'text':text})


def test_valid_numeric_fact_and_source_are_kept():
    assert validate({})['paragraphs'][0]['citations'][0]['quote'] == 'The current score is 28.4 BLEU.'


def test_prompt_examples_use_concrete_enum_members():
    lines = [json.loads(line) for line in SYSTEM.splitlines() if line.startswith('{"refused"')]
    assert lines[0]['paragraphs'][0]['kind'] == 'answer'
    assert 'answer|limitation' not in SYSTEM
    assert 'subtract|ratio' not in SYSTEM


@pytest.mark.parametrize('question,weak,strong', [
    ('数据集有多少图文对？', 'A learning approach for image text pairs.',
     'We collected 36 thousand image-text pairs.'),
    ('有多少道原创编程题？', 'We evaluated programming tasks.',
     'We wrote 81 original programming problems with tests.'),
    ('YARD 用了几个示例？', 'We use 7 exemplars in our study.',
     'For YARD we used three exemplars.'),
    ('在哪一位置加入残差连接？', 'The transformer model.',
     'We place the operation within the residual connection.'),
    ('评测使用了何种单元测试？', 'A new method.', 'We report unit tests.'),
])
def test_retrieval_prefers_defining_passages_without_injecting_answers(question,weak,strong):
    query = plan_query(question)
    assert not any(c.isdigit() for c in query)
    ranked = prioritize_passages([{'quote':weak}, {'quote':strong}], question)
    assert ranked[0]['quote'] == strong
