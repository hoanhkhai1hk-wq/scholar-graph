"""Tests for independent review, experiment comparison and native script recovery."""
import asyncio
import json
import threading
from types import SimpleNamespace

import pytest

from scholar_graph.comparison_checks import compare_rows
from scholar_graph.errors import PipelineError
from scholar_graph.formula_quality import assess_formula
from scholar_graph.research_agents import plan_query, prioritize_passages, review_claims
from scholar_graph.validation import ContractGate
from scholar_graph import workspace_research as research
from test_research_coverage import paper


def views(formula):
    return [dict(view=name, latex=formula) for name in ['tight', 'expanded']]


def test_geometry_requires_one_matching_lowered_run_and_never_grants_answer_permission():
    rows = views('x_{b} + z')
    assert assess_formula(rows, 'xa + z')['status'] == 'unrecognized'
    result = assess_formula(rows, 'xa + z', [{'base':'x', 'value':'a'}])
    assert result['latex'] == 'x_{a} + z' and not result['answer_eligible']
    assert result['validation']['original_reasons'] == ['SOURCE_GLYPH_MISMATCH']


@pytest.mark.parametrize('source,base,word', [
    ('', 'x', 'a'), ('xa + z', 'y', 'a'), ('xa + z', 'x', 'c'), ('xa + z', 'x', 'a+b'),
])
def test_untrusted_subscript_is_not_adopted(source, base, word):
    assert not assess_formula(views('x_{b} + z'), source, [{'base':base, 'value':word}])['latex']


def test_repair_still_requires_distinct_views():
    row = views('x_{b} + z')[0]
    assert not assess_formula([row,row], 'xa + z', [{'base':'x','value':'a'}])['latex']


def pair(result, dataset='WMT14', other='WMT 2014'):
    def cell(text):
        return {'citations': [{'quote': text}] if text else []}
    return compare_rows([{'cells':{'dataset':cell(d),'result':cell(r)}} for d,r in
                         [(dataset,'Dropout improves accuracy.'),(other,result)]])[0]


@pytest.mark.parametrize('text,status', [
    ('Dropout reduces accuracy.', 'opposite'), ('Dropout降低了准确率。', 'opposite'),
    ('Normalization reduces accuracy.', 'matched_labels'), ('Dropout does not improve accuracy.', 'matched_labels'),
    ('Dropout reduces precision.', 'different'), ('Dropout improves accuracy and F1.', 'pending'),
    ('', 'pending'),
])
def test_pair_requires_unique_metric_and_matching_named_subject(text, status):
    assert pair(text)['status'] == status


def test_missing_or_different_dataset_cannot_support_conflict():
    assert pair('Dropout reduces accuracy.', other='')['status'] == 'pending'
    assert pair('Dropout reduces accuracy.', other='ImageNet')['status'] == 'different'


def test_planner_supplies_concepts_not_values_and_leaves_other_queries_unchanged():
    assert plan_query('经济周期') == '经济周期'
    assert plan_query('编码器多少层') == '编码器多少层 encoder layers stack'
    rows = [{'quote':'size'}, {'quote':'The batch size was 16.'}]
    assert prioritize_passages(rows, '批次大小是多少？')[0] is rows[1]


@pytest.mark.parametrize('supported', [True,False])
def test_reviewer_separate_context_and_no_draft_leak(monkeypatch,supported):
    bundle = paper('a', 'Spectral calibration reduces sensor drift under varying temperatures.')
    repo = SimpleNamespace(paper=lambda _:bundle,gate=ContractGate())
    workspace = SimpleNamespace(read=lambda *_:{},paper=lambda _:{'author_profiles':[]})
    calls=[]
    def complete(messages, phase, on_delta, **kwargs):
        calls.append(phase)
        on_delta('unverified text')
        payload=json.loads(messages[-1]['content'])
        if phase == 'workspace_evidence_review':
            assert set(payload)=={'question','claims','selected_papers'} and len(messages)==2
            assert payload['selected_papers']==[{'id':'a', 'title':'Study a'}]
            assert payload['claims'][0]['sources'][0]['quote']==bundle['chunks'][0]['text']
            return {'content':json.dumps({'checks':[{'id':0,'supported':supported}]})}
        return {'content':json.dumps({'refused':False,'paragraphs':[
            {'text':'校准降低漂移。','kind':'answer','citations':[{'evidence_id':'e1'}]}]})}
    client=SimpleNamespace(stream_complete=complete,calls=[],cancel=lambda:None)
    monkeypatch.setattr(research.DeepSeekClient,'environment',lambda:client)
    monkeypatch.setenv('SCHOLAR_GRAPH_WORKSPACE_RETRIEVAL','lexical')
    async def collect():
        stream=research.research_stream(workspace,repo,['a'],'这篇论文讲什么？',independent_review=True)
        return [frame async for frame in stream.body_iterator]
    frames=asyncio.run(collect())
    assert calls==['workspace_research_1','workspace_evidence_review']
    assert not any('event: draft' in f or 'unverified text' in f for f in frames)
    assert any('event: evidence_ready' in f for f in frames)
    result,=[json.loads(f.split('data: ',1)[1]) for f in frames if 'event: final' in f]
    assert result['refused'] is not supported
    assert result['metadata']['independent_review']['checked']==1
    assert ('校准降低漂移' in result['paragraphs'][0]['text']) is supported
    assert result['paragraphs'][0]['citations'][0]['anchor']['paper_id']=='a'


@pytest.mark.parametrize('checks', [[],[{'id':0,'supported':'yes'}],[{'id':True,'supported':True}]])
def test_reviewer_rejects_invalid_verdict(checks):
    client=SimpleNamespace(stream_complete=lambda *a,**k:{'content':json.dumps({'checks':checks})})
    with pytest.raises(PipelineError):
        review_claims(client,'question',{'refused':False,'paragraphs':[{'kind':'answer','citations':[],'text':'claim'}]},
                      threading.Event())


@pytest.mark.parametrize('text', ['第一篇论文得分为25，第二篇论文得分为18。', '第1篇准确率为25%，第2篇准确率为18%。'])
def test_explicit_attribution_cannot_swap_values_within_a_paragraph(text):
    bundles = [paper('a','Accuracy was 18% and the score was 18.'),paper('b','Accuracy was 25% and the score was 25.')]
    citations = [{'anchor':{'paper_id':b['paper_meta']['id']},'quote':b['chunks'][0]['text']} for b in bundles]
    with pytest.raises(PipelineError, match='数值'):
        research.check_ordinal_values(text,citations,bundles)
    research.check_ordinal_values(text,citations,list(reversed(bundles)))
