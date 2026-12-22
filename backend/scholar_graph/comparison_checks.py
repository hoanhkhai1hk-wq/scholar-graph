"""Conservative checks over the exact excerpts displayed in the matrix."""
from itertools import combinations
import re

BENCHMARK = re.compile(r'(?<![a-z0-9])(?:WMT[ -]?(?:20)?\d{2}|SQuAD(?:\s*v?\d\.\d)?|ImageNet|CIFAR-?(?:10|100)|GLUE|MNLI|SST-2|COCO)(?![a-z0-9])', re.I)
METRIC = re.compile(r'(?<![a-z0-9])(?:BLEU|accuracy|F1|ROUGE-[1-9L]|perplexity|recall|precision)(?![a-z0-9])|准确率|召回率|精确率|困惑度', re.I)
ALIAS = {'准确率': 'ACCURACY', '召回率': 'RECALL', '精确率': 'PRECISION', '困惑度': 'PERPLEXITY'}


def unique(pattern, text):
    names = {ALIAS.get(name, re.sub(r'[ -]', '', name.upper())) for name in pattern.findall(text)}
    names = {re.sub(r'^WMT20(?=\d{2}$)', 'WMT', name) for name in names}
    return next(iter(names)) if len(names) == 1 else None


# Split, translation direction and baseline qualify the experiment, even when
# the benchmark and metric names match. Unknown qualifiers never imply equality.
SPLIT = re.compile(r'\b(?:test|dev|validation|train(?:ing)?)\s+(?:set|split)\b|(?:测试|验证|开发|训练)集', re.I)
LANG = {'english':'en','german':'de','french':'fr','chinese':'zh','russian':'ru','spanish':'es',
        '英':'en','德':'de','法':'fr','中':'zh','俄':'ru','西':'es'}
LANGUAGE = '|'.join([*LANG, *set(LANG.values())])
DIRECTION = re.compile(rf'(?<![a-z])({LANGUAGE})\s*(?:[-–→]|-to-|to|译|到)\s*({LANGUAGE})(?![a-z])', re.I)
BASELINE = re.compile(r'\b(?:compared (?:with|to)|relative to|versus|vs\.?)\s+(?:the )?([^,;。.!?\n]{1,52})(?=[,;。.!?\n]|$)|与([^，。]{1,40})相比', re.I)


def conditions(text):
    splits, directions, baselines = set(), set(), set()
    for match in SPLIT.findall(text.casefold()):
        splits.add(next(value for prefix, value in [('test','test'),('测试','test'),('dev','dev'),('开发','dev'),
                                                  ('val','validation'),('验证','validation'),('train','train'),('训练','train')]
                        if match.startswith(prefix)))
    for a, b in DIRECTION.findall(text.casefold()):
        directions.add(LANG.get(a, a)+' → '+LANG.get(b, b))
    for en, zh in BASELINE.findall(text):
        baselines.add(' '.join((en or zh).casefold().split()))
    return {'数据划分': sorted(splits), '翻译方向': sorted(directions), '对照基线': sorted(baselines)}


# Match a complete, affirmative clause. Negated, hedged, mixed and non-significant
# results are deliberately excluded. "Improve perplexity" has no numeric direction.
EN = re.compile(
    r'(?P<subject>[a-z][\w-]*(?: [a-z][\w-]*){0,4}) '
    r'(?P<verb>improves?|improved|reduces?|reduced|increases?|increased|decreases?|decreased|raises?|raised|lowers?|lowered) '
    r'(?:the )?(?P<metric>accuracy|BLEU|recall|precision|F1|perplexity|ROUGE-[1-9L])'
    r'(?: (?:score )?(?:by|to) \d+(?:\.\d+)?(?:%| (?:percentage )?points?)?)?', re.I)
ZH = re.compile(r'(?P<subject>[A-Za-z][A-Za-z0-9 -]{0,39}|[\u4e00-\u9fff]{2,12})\s*'
                r'(?P<verb>提高|提升|降低|减少|增加)了?\s*(?P<metric>准确率|召回率|精确率|困惑度|BLEU|F1)'
                r'(?:\s*\d+(?:\.\d+)?(?:%|个百分点))?', re.I)
UNCERTAIN = re.compile(r'\b(?:not|no|may|might|can|could|would|unlikely|possibly|potentially|never|without|only|if|'
                       r'it|we|our|this|that|these|baseline|ours|and|or|but|neither|failed|did|does|sometimes|often)\b'
                       r'|未|无|不|或|可能|并非|没有|若|仅|我们|本文|该方法|本方法|显著', re.I)


def claim(sentence, metric):
    text = ' '.join(sentence.split()).strip(' .')
    if UNCERTAIN.search(text) or re.search(r'\b(?:significant|significantly)\b', text, re.I):
        return None
    text = BASELINE.sub('', text).strip(' ，,')
    text = re.sub(r'^在[^，,]{1,45}上[，,]?', '', text)
    text = re.sub(r'^on [^,]{1,54},\s*|\s+on [^,]{1,54}$', '', text, flags=re.I)
    match = EN.fullmatch(text) or ZH.fullmatch(text)
    if not match or unique(METRIC, match['metric']) != metric:
        return None
    verb = match['verb'].lower()
    subject = match['subject'].strip().casefold()
    if len(subject) < 2 or subject in {'model','method','approach','the model','the method','the approach','模型','方法'}:
        return None
    if verb.startswith(('improv', '提升', '提高')) and metric == 'PERPLEXITY':
        return None
    up = verb.startswith(('improv','increas','rais','提高','提升','增加'))
    return {'subject': subject, 'direction': 'up' if up else 'down', 'excerpt': sentence.strip()}


def signals(row):
    def excerpt(key):
        cell = row['cells'][key]
        return cell['citations'][0]['quote'] if cell['citations'] else ''
    result = excerpt('result')
    context = result + '\n' + excerpt('dataset')
    dataset = unique(BENCHMARK, context)
    metric = unique(METRIC, result)
    sentences = re.split(r'[。！？;；]|(?<=\.)\s+', result)
    outcomes = [s for s in sentences if METRIC.search(s)]
    uncertain = re.search(r'\b(?:not (?:statistically )?significant|insignificant|no significant|non-significant|failed to replicate)\b|不显著|未达显著|无显著', result, re.I)
    statement = claim(outcomes[0], metric) if metric and len(outcomes) == 1 and not uncertain else None
    return dataset, metric, statement, conditions(context)


def compare_rows(rows):
    features = [signals(row) for row in rows]
    pairs = []
    for a, b in combinations(range(len(rows)), 2):
        da, ma, ca, qa = features[a]
        db, mb, cb, qb = features[b]
        differences, missing = [], []
        for label, left, right in [('数据集', da, db), ('指标', ma, mb)]:
            if not left or not right:
                missing.append(label)
            elif left != right:
                differences.append(label)
        for label in qa:
            if not qa[label] and not qb[label]:
                continue
            if len(qa[label]) != 1 or len(qb[label]) != 1:
                missing.append(label)
            elif qa[label] != qb[label]:
                differences.append(label)
        conflict = (ca and cb and ca['subject'] == cb['subject'] and ca['direction'] != cb['direction'])
        status = ('different' if differences else 'pending' if missing else
                  'opposite' if conflict else 'matched_labels')
        pairs.append({'left': a, 'right': b, 'status': status, 'missing': missing,
                      'different': differences, 'datasets': [da, db], 'metrics': [ma, mb],
                      'claims': [ca, cb], 'conditions': [qa, qb],
                      'subject': ca['subject'] if status == 'opposite' else None})
    priority = {'opposite':0, 'different':1, 'matched_labels':2, 'pending':3}
    return sorted(pairs, key=lambda pair: priority[pair['status']])

