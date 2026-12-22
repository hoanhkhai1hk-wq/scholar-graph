"""Guard typed scalar notation, exact proof and formula rejection together."""
import pytest

from scholar_graph.errors import PipelineError
from scholar_graph.workspace_research import validate_research
from scholar_graph.validation import ContractGate
from test_workspace_research import material


def check(answer, source, quote=None):
    doc, rows = material()
    rows[0]['quote'] = doc['chunks'][0]['text'] = source
    paragraph = dict(text=answer, kind='answer',
                     citations=[dict(evidence_id='e1', quote=quote or source)])
    return validate_research(dict(refused=False, paragraphs=[paragraph], calculations=[]),
                             rows, [doc], ContractGate(), '优化器的参数设定是什么？')


def test_display_normalization_preserves_settings_and_evidence():
    source = 'Parameters: β1=0.73 and β2=0.86.'
    result = check('beta_{2}=0.86，β_1=0.73', source)
    p, = result['paragraphs']
    assert p['text'] == 'β₂=0.86，β₁=0.73'
    assert p['citations'][0]['quote'] == source


@pytest.mark.parametrize('source,answer', [
    ('β2=0.74.', 'beta_1=0.74'),
    ('β1=0.74%.', 'beta_1=0.74'),
    ('β1=0.742.', 'β_{1}=0.74'),
    ('β1=0.74.', 'β_{1}=0.74 + x'),
    ('β1=0.74.', r'$\beta_1=0.74$'),
    ('β1=0.74.', 'β_1=0.74; z_i=x'),
    ('β1=0.74 and β1=0.70.', 'β_1=0.74'),
    ('β1=0.74.', 'β_1=0.74; β_1=0.70'),
])
def test_wrong_setting_or_embedded_math_remains_blocked(source, answer):
    with pytest.raises(PipelineError):
        check(answer, source)


def test_cannot_cut_off_percent_sign_in_supporting_passage():
    with pytest.raises(PipelineError):
        check('beta_1=0.74', 'β1=0.74%.', quote='β1=0.74')

