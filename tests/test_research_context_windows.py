"""Synthetic checks of source diversity, separated measurements and stream limits."""
import httpx
import pytest

from scholar_graph import deepseek_client
from scholar_graph.errors import PipelineError
from scholar_graph.research_passages import supplement_passages
from scholar_graph.validation import ContractGate
from test_research_coverage import paper


def ranked():
    return [dict(anchor={'chunk_id':str(i)},quote='Other text '+str(i)) for i in range(48)]


@pytest.mark.parametrize('question,source', [
    ('通道的访存如何变化？', 'The memory access time varies with channel counts.'),
    ('这些潜在变量每秒更新多少次？', 'We update the latent state twice per second.'),
    ('表 13 里的重复次数？', 'Table 13 reports individual runs.'),
    ('特征的重要性怎么评估？', 'The importance of each feature depends on sensor drift.'),
    ('各阶段如何分配层？', 'The last stage consists of three hidden layers.'),
])
def test_multiple_terms_support_deep_excerpts(question, source):
    doc = paper('study',source)
    doc['chunks'][0].update(section_path=['Protocol'], page_number=8)
    pool = ranked()
    rows = supplement_passages(doc,question,pool,48)
    assert rows[0] == pool[0] and len(rows) == 48
    row = next(row for row in rows if row['quote'] == source)
    ContractGate().anchor(row['anchor'],[doc],quote=source)


def test_caption_number_alone_is_not_evidence():
    assert not supplement_passages(paper('study','Figure 13. Landscape.'),'图 13 的采样频率？',[],24)


@pytest.mark.parametrize('change', [{}, {'page_number':9}, {'section_path':['Appendix']},
                                    {'type':'formula'}, {'text':'Temperature is 14 K.'}])
def test_only_adjacent_numeric_continuation_keeps_both_exact_anchors(change):
    doc = paper('study','Abstract\nThe sensor was calibrated in a chamber with temperature set to')
    head = doc['chunks'][0]
    head.update(page_number=1,section_path=[])
    tail = dict(head, chunk_id='next', text='14 K under a constant pressure.')
    tail.update(change)
    doc['chunks'].append(tail)
    rows = supplement_passages(doc,'光谱校准',ranked(),24)
    assert any(row['anchor']['chunk_id']=='next' for row in rows) == (not change)
    for row in rows:
        if 'paper_id' in row:
            ContractGate().anchor(row['anchor'],[doc],quote=row['quote'])


def test_unlabelled_opening_is_reserved_but_cannot_trigger_unrelated_answer():
    doc = paper('study','We record atmospheric gas concentrations near the forest. ' * 10)
    first = doc['chunks'][0]
    first.update(page_number=1,section_path=[])
    doc['chunks'].extend(dict(first,chunk_id=str(i),text=f'Channel {i} has memory access cost.')
                         for i in range(20))
    assert not supplement_passages(doc,'银河光谱',[],24)
    rows = supplement_passages(doc,'通道和访存如何影响浓度？',ranked(),24)
    assert any('forest' in r['quote'] for r in rows) and len(rows)==24


def test_explicit_stream_deadline_is_respected_and_not_replayed(monkeypatch):
    requests = []
    def delayed(request):
        requests.append(request)
        return httpx.Response(200,headers={'content-type':'text/event-stream'},text='data: [DONE]\n')
    client = deepseek_client.DeepSeekClient(key='fake-secret',model='fake',timeout=0.001,
                                            transport=httpx.MockTransport(delayed))
    assert client._research_timeout == 0.001
    clock = iter([1.,2.,3.])
    monkeypatch.setattr(deepseek_client, 'time', type('Clock',(),{'perf_counter':lambda:next(clock)}))
    with pytest.raises(PipelineError):
        client.stream_complete([],phase='workspace_research_1',on_delta=lambda _:None)
    assert len(requests)==1 and client.calls[-1]['failure_kind']=='TIMEOUT'
    assert client.calls[-1]['status']=='failed' and 'fake-secret' not in str(client.calls)


def test_progressing_stream_can_finish_after_one_read_interval(monkeypatch):
    reads = []
    def response(request):
        reads.append(request.extensions['timeout']['read'])
        return httpx.Response(200, headers={'content-type':'text/event-stream'},
                              text=': keepalive\ndata: {"choices":[{"delta":{"content":"{}"},"finish_reason":"stop"}]}\ndata: [DONE]\n')
    client = deepseek_client.DeepSeekClient(key='fake-secret', model='fake',
                                            transport=httpx.MockTransport(response))
    clock = iter([0., 55., 98., 99., 99.])
    monkeypatch.setattr(deepseek_client, 'time', type('Clock',(),{'perf_counter':lambda:next(clock)}))
    message = client.stream_complete([],phase='workspace_research_1',on_delta=lambda _:None)
    assert reads == [90]
    assert message['content'] == '{}' and client.calls[-1]['status']=='succeeded'
