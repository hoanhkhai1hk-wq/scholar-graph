"""Source integrity tests using synthetic studies unrelated to the evaluation set."""
import pytest
from scholar_graph.research_passages import sentence_windows, supplement_passages
from scholar_graph.workspace_research import requires_full_coverage, validate_research
from scholar_graph.formula_quality import filter_formula_evidence
from scholar_graph.errors import PipelineError
from scholar_graph.validation import ContractGate
from test_research_coverage import paper
from test_workspace_research import material


@pytest.mark.parametrize("text", [
    "We used a control group. " * 80,
    "多语种文本。保留标点！" * 140,
    "A" * 1935, "X" * 580, "X" * 581,
])
def test_bounded_windows_use_original_characters(text):
    windows = list(sentence_windows(text))
    assert all(0 < len(s) <= 580 and s in text for s in windows)
    assert text.strip().endswith(windows[-1])


def test_extract_full_embedded_abstract_without_synthetic_joins():
    header = 'Spectral Measurements\nAuthors\nAbstract\n'
    statement = 'We measured solar intensity and recorded a change of 13.9% in sample A.'
    text = header + 'This sentence describes the calibration. ' * 14 + statement
    bundle = paper('work', text)
    chunk = bundle['chunks'][0]
    chunk.update(section_path=[], bbox=[.1,.1,.8,.8])
    first = dict(anchor=dict(chunk_id='other'),quote='Unrelated heading')
    rows = supplement_passages(bundle, '仪器测量', [first], 24)
    assert rows[0] is first
    row = next(r for r in rows if statement in r['quote'])
    assert row['quote'] in text and row['location']['bbox']==chunk['bbox']
    ContractGate().anchor(row['anchor'],[bundle],quote=row['quote'])


def test_missing_lexical_hits_do_not_suppress_rewrite():
    assert supplement_passages(paper('work','A'*100),'光谱',[],48)==[]


def test_conditions_guide_order_but_are_never_inserted_into_quotes():
    text = 'We tested communication across 32 devices.'
    bundle = paper('work',text)
    bundle['chunks'][0].update(section_path=[])
    first = dict(anchor=dict(chunk_id='a'),quote='Spectra')
    assert supplement_passages(bundle,'32 台的通信如何？',[first],12)[1]['quote']==text
    assert supplement_passages(bundle,'77 台的通信如何？',[first],12)==[first]


def test_formula_record_cannot_become_an_answer_by_adding_windows():
    bundle = paper('work','We tested communication across 32 devices.')
    bundle['chunks'][0]['type']='formula'
    first = dict(anchor=dict(chunk_id='a'),quote='Heading')
    rows = supplement_passages(bundle,'32 台的通信如何？',[first],12)
    kept,blocked = filter_formula_evidence([bundle],rows[1:])
    assert blocked and not kept


@pytest.mark.parametrize('question,expected',[
    ('比较温度校准与光谱校准，各自采用了什么标准？',True),
    ('这篇论文中样本与对照分别如何处理？',False),
    ('对照组的指标是什么？',False),
])
def test_scope(question,expected):
    assert requires_full_coverage(question,2,False) is expected


@pytest.mark.parametrize('claim',['本文得分为 28.4%。','本文得分为 33。','本文给出公式 $y=x$。'])
def test_no_number_unit_or_formula_exception_for_short_references(claim):
    bundle, evidence = material()
    result = dict(refused=False,paragraphs=[dict(kind='answer',text=claim,citations=[
        dict(evidence_id='e1',quote='The current score is 28.4 BLEU.')])],calculations=[])
    with pytest.raises(PipelineError):
        validate_research(result,evidence,[bundle],ContractGate(),'得分是多少？')
