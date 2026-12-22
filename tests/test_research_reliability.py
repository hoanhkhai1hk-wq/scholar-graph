"""Synthetic safeguards. No paper, question or target value from either cohort."""
import json

import httpx
import pytest

from scholar_graph.deepseek_client import DeepSeekClient, StreamCancelled
from scholar_graph.errors import PipelineError
from scholar_graph.research_passages import supplement_passages
from scholar_graph.validation import ContractGate
from scholar_graph.workspace_research import validate_research
from test_research_coverage import paper
from test_workspace_research import material


def test_long_tail_named_concept_not_displaced_by_abstract():
    bundle = paper('lab',('This paper summarizes a study on remote spectroscopy and image processing. ' * 40))
    rows = [dict(anchor=dict(chunk_id=str(i)),quote='Spectrum '+str(i)) for i in range(12)]
    rows[-1]['quote']='Parallax modifies the calibration scores.'
    out=supplement_passages(bundle,'Parallax 如何影响得分？',rows,12)
    assert len(out)==12 and out[0]==rows[0] and rows[-1] in out


def test_translated_terms_preserve_original_signal():
    quote='All speech clips are paired with their transcripts.'
    doc=paper('lab',quote)
    doc['chunks'][0]['section_path']=[]
    result=supplement_passages(doc,'语音片段怎样配对？',[dict(anchor={'chunk_id':'r'},quote='title')],12)
    assert result[1]['quote']==quote
    ContractGate().anchor(result[1]['anchor'],[doc],quote=quote)


def validate(text, source):
    bundle,rows=material()
    bundle['chunks'][0]['text']=rows[0]['quote']=source
    value=dict(refused=False,calculations=[],paragraphs=[
        dict(kind='answer',text=text,citations=[dict(evidence_id='e1',quote=source)])])
    return validate_research(value,rows,[bundle],ContractGate(),'报告实验设置。')


@pytest.mark.parametrize('broken',['3 512','7\u2009732','2\n1024'])
def test_spaced_digits_rejected_even_if_in_chunk(broken):
    with pytest.raises(PipelineError,match='歧义数字'):
        validate('维度为 '+broken+'。','The dimension was '+broken+'.')


@pytest.mark.parametrize('claim',['准确率为 87.2。','取得 87.2 的准确率。'])
def test_metric_requires_explicit_percent_if_both_forms_in_citation(claim):
    with pytest.raises(PipelineError,match='百分'):
        validate(claim,'Accuracy 87.2 (87.2%).')


def test_percentage_and_unrelated_quantity_keep_their_units():
    assert validate('评测含 12 组，准确率为 12%。','Across 12 groups accuracy is 12%.')


def test_ungrouped_numbers_remain_verified():
    assert validate('维度为 3072。','The dimension was 3072.')


def stream(client,phase='workspace_research_1'):
    return client.stream_complete([],phase=phase,on_delta=lambda _:None)


def client_for(handler):
    return DeepSeekClient(key='fake-key',model='fixture',transport=httpx.MockTransport(handler))


def test_retry_only_connect_and_keep_origin():
    calls=[]
    def handle(request):
        calls.append((str(request.url),request.content))
        if len(calls)==1:
            raise httpx.ConnectTimeout('redact')
        data=json.dumps({'choices':[{'delta':{'content':'{}'},'finish_reason':'stop'}]})
        return httpx.Response(200,headers={'content-type':'text/event-stream'},
                              text='data: '+data+'\n\ndata: [DONE]\n\n')
    client=client_for(handle)
    assert stream(client)['content']=='{}'
    assert len(calls)==2 and calls[0]==calls[1] and calls[0][0]=='https://api.deepseek.com/chat/completions'
    assert client.calls[0]['connect_retries']==1 and client.calls[0]['status']=='succeeded'


@pytest.mark.parametrize('error,n',[(httpx.ReadTimeout,1),(httpx.WriteTimeout,1),
                                    (httpx.RemoteProtocolError,1),(httpx.ConnectTimeout,2)])
def test_retry_budget_and_failure_kind(error,n):
    seen=[]
    def fail(request):
        seen.append(request)
        raise error('redact')
    client=client_for(fail)
    with pytest.raises(PipelineError):
        stream(client)
    assert len(seen)==n and 'redact' not in json.dumps(client.calls)
    if issubclass(error,httpx.TimeoutException):
        assert client.calls[0]['timeout_type']==error.__name__


def test_cancel_stops_before_retry():
    seen=[]
    def cancel(request):
        seen.append(request)
        client.cancel()
        raise httpx.ConnectTimeout('redact')
    client=client_for(cancel)
    with pytest.raises(StreamCancelled):
        stream(client)
    assert len(seen)==1 and client.calls[0]['status']=='cancelled'


def test_other_phases_never_retried():
    seen=[]
    def fail(request):
        seen.append(request)
        raise httpx.ConnectTimeout('redact')
    with pytest.raises(PipelineError):
        stream(client_for(fail),'other')
    assert len(seen)==1
