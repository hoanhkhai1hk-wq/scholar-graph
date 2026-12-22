"""Synthetic tests for clause retrieval and conditional measurements."""
import pytest

from scholar_graph.errors import PipelineError
from scholar_graph.research_passages import supplement_passages
from scholar_graph.research_scope import scope_supported
from scholar_graph.validation import ContractGate
from scholar_graph.workspace_research import validate_research
from test_research_coverage import paper
from test_workspace_research import material


def test_initial_miss_can_recover_a_multiconcept_passage():
    source = 'We tune the threshold independently for each sensor.'
    doc = paper('work', source)
    rows = supplement_passages(doc, '传感器的阈值如何调优？', [], 16)
    assert [r['quote'] for r in rows] == [source]
    ContractGate().anchor(rows[0]['anchor'], [doc], quote=source)


def test_generic_match_alone_preserves_query_rewrite():
    assert not supplement_passages(paper('work', 'We test three algorithms.'),
                                   '测试阈值如何调优？', [], 24)


def test_continuation_uses_two_distinct_anchors():
    doc = paper('work', 'We used a spatial index (Appendix)')
    head = doc['chunks'][0]
    tail = dict(head, chunk_id='next', text='to retrieve documents using the input query.')
    doc['chunks'].append(tail)
    question = '检索文章时使用的查询是什么？'
    rows = supplement_passages(doc, question, [], 12)
    assert [r['quote'] for r in rows] == [head['text'], tail['text']]
    for row in rows:
        ContractGate().anchor(row['anchor'], [doc], quote=row['quote'])
    tail['page_number'] += 1
    assert [r['quote'] for r in supplement_passages(doc, question, [], 12)] == [tail['text']]


def test_multiple_clauses_keep_both_sources_and_original_first_result():
    doc = paper('work', 'The retrieval query is the first image.')
    other = dict(doc['chunks'][0], chunk_id='second', text='Both metrics exclude bad readings.')
    doc['chunks'].append(other)
    first = dict(anchor=dict(chunk_id='initial'), quote='Overview')
    ranked = [first] + [dict(anchor=dict(chunk_id=str(i)), quote='Overview') for i in range(30)]
    out = supplement_passages(doc, '检索查询如何构造？评测指标排除了什么？', ranked, 12)
    assert len(out) == 12 and out[0] is first
    assert {r['text'] for r in doc['chunks']} <= {r['quote'] for r in out}


@pytest.mark.parametrize('question,source,valid', [
    ('西班牙语验证集的得分是多少？', 'Spanish validation score 17.', True),
    ('荷兰语子集准确率？', 'The overall accuracy is high.', False),
    ('在葡萄牙语测试集上的性能？', '葡萄牙语测试集上的性能很稳定。', True),
    ('模型用 FP16 的延迟？', 'FP16 latency is low.', True),
    ('采用 INT8 的得分？', 'INT80 has a high score.', False),
    ('Zephyr 数据集的错误率？', 'Evaluated on Zephyr-Extra.', False),
    ('Zephyr 数据集的错误率？', 'Evaluated on Zephyr.', True),
    ('Quartz 测试集的指标？', 'Evaluated on Quartzite.', False),
    ('传感器精度如何？', 'Accuracy was high.', True),
])
def test_explicit_condition(question, source, valid):
    assert scope_supported(question, [source]) is valid


@pytest.mark.parametrize('source,ok', [('On Polish data accuracy is 72%.', True),
                                      ('On Danish data accuracy is 72%.', False)])
def test_scope_and_number_must_share_evidence(source, ok):
    bundle, rows = material()
    marker = 'We also evaluated Polish.'
    bundle['chunks'][0]['text'] = rows[0]['quote'] = source + ' ' + marker
    paragraph = dict(kind='answer',text='准确率为 72%。',citations=[
        dict(evidence_id='e1',quote=s) for s in (source,marker)])
    def check():
        return validate_research(dict(refused=False, paragraphs=[paragraph], calculations=[]),
                                 rows,[bundle],ContractGate(),'波兰语测试集上的准确率？')
    if ok:
        assert not check()['refused']
    else:
        with pytest.raises(PipelineError,match='测试条件'):
            check()
