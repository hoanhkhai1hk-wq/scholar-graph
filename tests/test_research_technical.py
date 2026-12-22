"""Synthetic evidence, independently constructed from the evaluation corpus."""
import httpx
import pytest

from scholar_graph.deepseek_client import DeepSeekClient
from scholar_graph.errors import PipelineError
from scholar_graph.research_passages import supplement_passages
from scholar_graph.validation import ContractGate
from test_research_coverage import paper


@pytest.mark.parametrize('kind', ['text', 'figure', 'table'])
@pytest.mark.parametrize('question,source', [
    ('传感器的采样频率如何选择？', 'The sensor samples at a frequency of 80 Hz.'),
    ('轨迹估计有哪些约束？', 'The trajectory estimate uses three geometric constraints.'),
    ('怎样定义边界条件？', 'We define two boundary conditions for the fluid.'),
])
def test_technical_window_keeps_the_source_record(kind, question, source):
    doc = paper('exp', 'Background about observations. ' * 24 + source)
    chunk = doc['chunks'][0]
    chunk.update(type=kind, section_path=[])
    initial = [{'quote': str(i), 'anchor': {'chunk_id': str(i)}} for i in range(12)]
    rows = supplement_passages(doc, question, initial, 12)
    assert len(rows) == 12 and rows[0] is initial[0]
    hit = next(r for r in rows if source in r['quote'])
    assert hit['record_type'] == kind
    assert hit['quote'] in chunk['text']
    ContractGate().anchor(hit['anchor'], [doc], quote=hit['quote'])


def test_repeated_generic_term_is_not_multiple_concepts():
    doc = paper('exp', 'The sensor records the sensor response.')
    assert not supplement_passages(doc, '传感器的收敛速度？', [], 12)


def test_one_offset_is_not_multiple_concepts():
    doc = paper('exp', 'Precision is reported.')
    assert not supplement_passages(doc, '精度如何？', [], 12)


@pytest.mark.parametrize('timeout,phase,expected', [
    (None, 'workspace_research_1', 90),
    (None, 'workspace_query_rewrite', 60),
    (7, 'workspace_research_2', 7),
])
def test_read_timeout_never_replays_stream(timeout, phase, expected):
    seen = []

    def read(request):
        seen.append(request.extensions['timeout']['read'])
        raise httpx.ReadTimeout('fixture')

    client = DeepSeekClient(key='fake-key', model='fixture', timeout=timeout,
                            transport=httpx.MockTransport(read))
    with pytest.raises(PipelineError):
        client.stream_complete([], phase=phase, on_delta=lambda _: None)
    assert seen == [expected]
    assert client.calls[-1]['timeout_type'] == 'ReadTimeout'

