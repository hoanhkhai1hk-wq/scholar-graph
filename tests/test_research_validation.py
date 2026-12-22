"""Experiment conditions, exact attribution and prompt minimization."""
import pytest

from scholar_graph.comparison_checks import compare_rows
from scholar_graph.research_agents import candidate_depth, prioritize_passages
from scholar_graph.workspace_research import writer_payload


def compare(left, right, datasets=('WMT14', 'WMT 2014')):
    def row(dataset, result):
        return {'cells': {name: {'citations': [{'quote': text}]} for name, text in
                          [('dataset', dataset), ('result', result)]}}
    return compare_rows([row(dataset, text) for dataset, text in zip(datasets, [left, right])])[0]


@pytest.mark.parametrize('a,b', [
    ('Compared with BERT, label smoothing increased accuracy by 2 percentage points.',
     'Compared to BERT, label smoothing reduced accuracy by 0.7%.'),
    ('On WMT14, residual attention improves BLEU by 1.2 points.',
     'Residual attention decreases BLEU on WMT 2014.'),
    ('在WMT14上，数据增强提升了准确率。', '在WMT14上，数据增强降低了准确率。'),
    ('与BERT相比，数据增强提高了准确率。', '与BERT相比，数据增强减少了准确率。'),
])
def test_direction_records_source_clauses(a, b):
    pair = compare(a,b)
    assert pair['status'] == 'opposite'
    assert [r['direction'] for r in pair['claims']] == ['up','down']
    assert all(r['excerpt'] in text for r, text in zip(pair['claims'], [a,b]))


@pytest.mark.parametrize('left,right,condition,status', [
    ('WMT14 test split','WMT14 validation set','数据划分','different'),
    ('WMT14 dev set','WMT14','数据划分','pending'),
    ('WMT14 English-to-German','WMT14 German-to-English','翻译方向','different'),
    ('WMT14 English-to-German','WMT14 en-de','翻译方向','opposite'),
    ('WMT14 英译德','WMT14 英译法','翻译方向','different'),
    ('WMT14 en-de and en-fr','WMT14 en-de','翻译方向','pending'),
    ('WMT14 test set and dev set','WMT14 test split','数据划分','pending'),
])
def test_qualifiers(left, right, condition, status):
    pair = compare('Dropout raises BLEU.', 'Dropout lowers BLEU.', (left, right))
    assert pair['status'] == status
    if status != 'opposite':
        assert condition in pair['missing'] + pair['different']
        assert pair['subject'] is None


def test_baseline_mismatch_suppresses_direction():
    left = 'Compared with BERT, label smoothing improves accuracy.'
    pair = compare(left, 'Compared with RoBERTa, label smoothing decreases accuracy.')
    assert pair['different'] == ['对照基线'] and pair['status'] == 'different'
    assert compare(left,'Label smoothing decreases accuracy.')['missing'] == ['对照基线']


@pytest.mark.parametrize('result', [
    'Dropout did not reduce accuracy.', 'Dropout might reduce accuracy.',
    'Dropout reduces accuracy but not significantly.',
    'Dropout reduces accuracy. Dropout improves accuracy.',
    'Without dropout accuracy falls.', 'Dropout reduces accuracy and F1.',
    'Dropout reduces accuracy on ImageNet.', 'Dropout reduces accuracy if the data are noisy.',
    'Dropout improves accuracy.', 'Dropout并未降低准确率。', 'Dropout降低准确率的说法未获支持。',
    'Dropout reduces accuracy. This difference was not statistically significant.',
])
def test_no_unsupported_conflict(result):
    assert compare('Dropout improves accuracy.', result)['status'] != 'opposite'


def test_writer_only_receives_content_not_internal_fields():
    bundle = {'paper_meta': {'id': 'paper', 'title': 'Paper', 'source': 'private path', 'file_hash': 'hash'}}
    row = {'anchor': {'page_number': 3, 'bbox':[1,2,3,4]}, 'location': {'text_regions': [1]},
           'paper_id':'paper', 'evidence_id':'e1', 'quote':'A precise statement.'}
    payload = writer_payload('question', [bundle], [row], {})
    assert 'source' not in payload['papers'][0] and 'file_hash' not in payload['papers'][0]
    assert payload['evidence'] == [{'paper_id':'paper','evidence_id':'e1','page_number':3,
                                    'record_type':'text','quote':row['quote']}]
    assert row['anchor']['bbox'] == [1,2,3,4]


def test_local_candidate_expansion_only_for_corpus_questions():
    assert candidate_depth('训练数据有哪些？', 48) == 96
    assert candidate_depth('学习率是多少？', 48) == 48
    rows = [{'quote':'The dataset is evaluated.'}, {'quote':'Our training corpus consists of newspaper articles.'}]
    assert prioritize_passages(rows, '训练语料有哪些？')[0] == rows[1]



def test_result_prefers_a_measured_result_over_related_and_generic_mentions():
    from scholar_graph.comparison_matrix import result_specificity
    specific = result_specificity('Our model achieved 23.5 BLEU on WMT14.')
    assert specific > result_specificity('Our model achieves strong results.')
    assert specific > result_specificity('[ABC+19] reports 25 BLEU on WMT14.')
    assert specific > result_specificity('WMT14 BLEU is used for evaluation.')
