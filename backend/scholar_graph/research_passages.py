"""Bounded, extractive supplements for the research writer's lexical context."""
import re

from .evidence_location import evidence_location
from .validation import chunk_anchor


# Translate the terms being asked about. Do not hypothesize values or outcomes.
_CONCEPTS = (
    ('标注', r'label(?:s|ed|er|ers|ing)?|annotat\w*'),
    ('招募|聘请', r'hir\w+|recruit\w+'),
    ('承包', r'contractors?'),
    ('选拔|筛选', r'screen\w*|select\w*'),
    ('策略', r'polic(?:y|ies)|strateg\w+'),
    ('专家', r'experts?'), ('路由', r'rout(?:e|es|er|ers|ing)'),
    ('简化', r'simplif\w+'), ('计算', r'comput\w+'),
    ('奖励', r'rewards?'), ('强化学习', r'reinforcement learning|rl'),
    ('优化', r'optimi[sz]\w*'), ('算法', r'algorithms?'),
    ('冷启动', r'cold[ -]start'), ('初始|初期', r'initial\w*|first'),
    ('思考|推理过程', r'thinking|reasoning'), ('收集', r'collect\w*'),
    ('时间步', r'time[ -]?steps?'), ('训练', r'train\w*|pre-?train\w*'),
    ('预训练', r'pre[ -]?train\w*'), ('图像', r'images?'),
    ('输入', r'inputs?'), ('序列', r'sequences?'), ('语言', r'languages?'),
    ('问题|挑战', r'problems?|issues?|challenges?'),
    ('注意力', r'attention'), ('得分|分数|评分', r'scores?|scoring'),
    ('音频|音讯', r'audio'), ('人声|语音|说话', r'speech|voice|spoken'),
    ('分段|切分|片段', r'segments?|segmentation|chunks?|clips?'),
    ('转录|转写', r'transcri(?:pt\w*|b\w*)'), ('配对', r'pair\w*|align\w*'),
    ('多少秒|时长|持续时间', r'seconds?|duration'),
    ('内存|存储', r'memory|storage'), ('通信', r'communication'),
    ('分区', r'partition\w*|split\w*'), ('梯度', r'gradients?'),
    ('更新', r'updates?'), ('采样', r'sampl\w+'),
    ('测试', r'test\w*'), ('损失', r'loss(?:es)?'),
    ('精度', r'precision|accuracy'), ('量化', r'quantiz\w*'),
    ('监督微调', r'supervised fine[ -]tuning|sft'),
    ('可扩展', r'scal\w+'), ('上下文', r'context'),
)
_ABSTRACT = re.compile(r'(?im)^\s*(?:abstract|摘要)\s*(?:[.:：—-]|$)')
_BREAK = re.compile(r'(?<=[.!?])\s+(?=[A-Z0-9(])|(?<=[。！？])')

# Query-side vocabulary only. Different parts of a question can be answered
# by different sentences, even if none repeats the paper or model name.
_FACETS = (
    ('指标|度量', r'metrics?|measures?'), ('评测|评估', r'evaluat\w*'),
    ('忽略|排除|去除', r'ignor\w*|exclud\w*|remov\w*'),
    ('阈值|门限', r'thresholds?|cutoffs?'), ('调优|调参', r'tun\w*'),
    ('拒答|弃答', r'abstain\w*|abstention|unanswerable'),
    ('划分|分割', r'splits?|partitions?|sets?'),
    ('干扰|负例', r'distractors?|negatives?|noise'),
    ('检索|召回', r'retriev\w*|recall'), ('查询', r'quer(?:y|ies)'),
    ('段落', r'paragraphs?|passages?'), ('答案|作答', r'answer\w*|responses?'),
    ('哪.{0,2}类|类型|类别', r'types?|categor\w*|classes'),
    ('数字|数值', r'numbers?|numer\w*|digits?'), ('条件|限制', r'only|conditions?|restrict\w*'),
    ('前提', r'premises?'), ('假设句', r'hypothes[ei]s'),
    ('语料', r'corpus|corpora'), ('视频', r'videos?'),
    ('描述|图注', r'captions?|descriptions?'), ('文章', r'articles?|documents?'),
    ('来源|取自|来自', r'sources?|from|derived'),
    ('引入|扩展', r'introduc\w*|expand\w*|extend\w*'),
    ('改善|提高|增加', r'improv\w*|increas\w*|enhanc\w*'),
    ('消融', r'ablation\w*'), ('误差|错误', r'errors?|mistakes?'),
    ('验证集', r'validation|development'), ('对照组', r'controls?'),
)



# Match translated technical vocabulary in the same passage, not in the
# document as a whole. These patterns identify topics, not target values.
_TECHNICAL = (
    ('扩展|缩放|规模', r'scal(?:e[ds]?|ing)|siz(?:e[ds]?|ing)'),
    ('阶段', r'stages?|phases?'), ('层', r'layers?'),
    ('结构', r'structur\w*|architectur\w*'), ('剪枝', r'prun\w*'),
    ('流式', r'stream\w*'), ('配置', r'configur\w*|setup|settings?'),
    ('通道', r'channels?'), ('访存', r'memory\s+access'),
    ('常数|系数', r'constants?|coefficients?|factors?'),
    ('确定|选择', r'determin\w*|choos\w*|chosen|select\w*'),
    ('复合|联合', r'compound|joint\w*'),
    ('重要性', r'importance|salien\w*'), ('特征', r'features?'),
    ('相关性', r'correlat\w*'), ('预测', r'predict\w*|outputs?'),
    ('分布', r'distributions?'), ('诊断', r'diagnos\w*'),
    ('解释', r'expla\w*|interpret\w*'),
    ('每秒', r'per\s+second|hz|fps'), ('步数|多少步|潜在步', r'steps?'),
    ('潜在|隐空间', r'latent'), ('编码器', r'encoders?'),
    ('模型', r'models?'), ('参数', r'parameters?'),
    ('码率|比特率', r'bit[ -]?rates?|kbps|bps'),
    ('重复|几次|次数', r'repeat\w*|replicat\w*|times|runs?|trials?'),
    ('每点|数据点', r'points?'), ('重新初始|重置', r'reinitial\w*|reset\w*'),
    ('平均', r'averag\w*|mean'), ('随机', r'random\w*'),
    ('队列', r'queues?|enqueued?|dequeued?'), ('字典|词典', r'dictionar(?:y|ies)'),
    ('容量', r'capacit\w*|sizes?'), ('限制', r'limit\w*|constrain\w*'),
    ('批量|批内|批次|小批', r'(?:mini[ -]?)?batch(?:es)?'),
    ('增强', r'augment\w*'), ('负样本|负例', r'negatives?'),
    ('样本|样例', r'samples?|examples?'), ('正样本|正例', r'positives?'),
    ('干扰项|干扰样本', r'distractors?'), ('对比学习|对比损失', r'contrastive'),
    ('语句|话语', r'utterances?|sentences?'), ('抽取', r'sampl\w*|drawn|select\w*'),
    ('过滤|滤除', r'filter\w*'), ('噪声|噪音', r'nois[ey]'),
    ('生成', r'generat\w*'), ('引导|条件输入', r'condition\w*|given|guided'),
    ('遮挡|遮蔽', r'mask\w*'), ('长度', r'lengths?'),
    ('起点|起始', r'start\w*'), ('概率', r'probabilit\w*|proportion'),
    ('范围|区间|从多少', r'from|range\w*|between|vary\w*'),
    ('网格|栅格', r'grids?|lattices?'), ('单元', r'cells?|units?'),
    ('负责|分配|指派', r'responsibl\w*|assign\w*|allocat\w*'),
    ('物体|目标物', r'objects?|targets?'), ('检测', r'detect\w*'),
    ('掩[码膜]|遮罩', r'masks?|masking'), ('分支', r'branch(?:es)?'),
    ('像素', r'pixels?'), ('激活', r'activat\w*'),
    ('定义', r'defin\w*'), ('移动平均|滑动平均', r'moving\s+averages?'),
    ('矩估计|统计矩', r'moments?'), ('估计', r'estimat\w*'),
    ('偏向|偏差|偏置', r'bias\w*'), ('自适应', r'adapt\w*'),
    ('学习率', r'learning\s+rates?'), ('衰减', r'decay\w*'),
    ('分离|解耦', r'decoupl\w*|separat\w*'),
    ('模仿|仿效', r'imitat\w*'), ('示范|演示', r'demonstrat\w*'),
    ('时间|时序', r'time|temporal\w*'), ('精度', r'(?:high-?)?precision'),
    ('闭环', r'closed[ -]?loop'), ('动作|行动', r'actions?'),
    ('控制', r'control\w*'), ('停止|结束|终止', r'stop\w*|terminat\w*|ends?|until'),
    ('频率|帧率', r'frequenc\w*|rates?|hz|fps|frames per second'),
    ('学习信号|监督信号|反馈', r'signals?|feedback|rewards?|labels?|supervision'),
    ('学习|训练范式', r'learning|learner\w*|train\w*'),
    ('经验|经历', r'experiences?|trials?|attempts?|demonstrations?'),
    ('真实', r'real(?:-world)?|actual'),
    ('目标函数', r'objectives?'), ('收敛', r'converg\w*'),
    ('约束', r'constraints?'), ('边界', r'boundar\w*|bounds?'),
    ('传感器', r'sensors?'), ('速度', r'speeds?|velocit\w*'),
    ('轨迹', r'trajector\w*'), ('位姿', r'poses?'),
)


def _technical_windows(chunks, question, budget):
    active = [term for hint, term in _TECHNICAL if re.search(hint, question)]
    # A numbered figure or table is a locator, not a measurement.
    for kind, num in re.findall(r'(图|表|fig(?:ure)?\.?|table)\s*(\d+)\b(?!\.\d)', question, re.I | re.ASCII):
        label = r'(?:fig(?:ure)?\.?|图)' if kind.lower().startswith(('f','图')) else r'(?:table|表)'
        active.append(label + r'\s*' + num)
    if not active:
        return []
    terms = list(dict.fromkeys(active + [term for hint, term in _CONCEPTS + _FACETS
                                         if re.search(hint, question)]))
    patterns = [re.compile(r'\b(?:' + term + r')\b', re.I) for term in terms]
    options = []
    for i, chunk in enumerate(chunks):
        # Figure/table chunks can also contain captions and surrounding prose.
        # Keep their original types and anchors for the downstream formula gate.
        if chunk['type'] not in ('text', 'figure', 'table'):
            continue
        for quote in sentence_windows(chunk['text']):
            # Normalize for matching only. Two overlapping synonyms at the
            # same offset cannot independently qualify a passage.
            text = re.sub(r'-\s*\n\s*', '', quote)
            spans = []
            matched = []
            for n, pattern in enumerate(patterns):
                match = pattern.search(text)
                if match and all(match.end() <= a or match.start() >= b for a,b in spans):
                    spans.append(match.span())
                    matched.append(n)
            if len(spans) >= 2:
                options.append((matched, i, quote))
    # Diversify by document frequency so repeated background terms do not
    # displace definitions of rarer components of a compound question.
    if not options:
        return []
    frequencies = [0] * len(patterns)
    for matched, _, _ in options:
        for index in matched:
            frequencies[index] += 1

    def score(item):
        return sum(1 + frequencies[n] ** -0.5 for n in item[0])

    return [(i, q) for _, i, q in sorted(options, key=score, reverse=True)[:budget]]


def _clause_windows(chunks, question, ranked, budget):
    """Look beyond lexical top-k for poorly represented parts of a question."""
    clauses = re.split(r'[，,。；;？?\n]', question)
    groups = []
    for clause in clauses:
        terms = [re.compile(r'\b(?:' + term + r')\b', re.I)
                 for hint, term in _FACETS if re.search(hint, clause)]
        if terms:
            groups.append(terms)
    if not groups:
        return
    patterns = list(dict.fromkeys(p for group in groups for p in group))
    # A rare concept missing from the lexical context gets priority. Requiring
    # two distinct concepts prevents a single generic word from seeding an answer.
    missing = {p for p in patterns if not any(p.search(r['quote']) for r in ranked)}
    if len(patterns) < 2 or (not missing and len(groups) == 1):
        return
    choices = [[] for _ in groups]
    for i, chunk in enumerate(chunks):
        text = chunk['text']
        if sum(bool(p.search(text)) for p in patterns) < 2:
            continue
        for quote in sentence_windows(text):
            hits = {p for p in patterns if p.search(quote)}
            if len(hits) < 2:
                continue
            for group, options in zip(groups, choices):
                matched = hits.intersection(group)
                if matched:
                    score = 2 * len(matched) + len(hits) + len(matched & missing)
                    options.append((-score, i, quote))
    for options in choices:
        options.sort()
    seen = set()
    for level in range(budget):
        for options in choices:
            if level >= len(options):
                continue
            _, i, quote = options[level]
            # A lower-case continuation can follow a citation or column break.
            # Keep both anchors and never synthesize a stitched quotation.
            parts = [(i, quote)]
            if (i and quote[:1].islower() and chunks[i]['text'].lstrip().startswith(quote)
                    and chunks[i-1]['type'] == 'text'
                    and chunks[i-1]['page_number'] == chunks[i]['page_number']):
                prior = chunks[i-1]['text'].strip()
                if prior and prior[-1] not in '.!?。！？':
                    parts.insert(0, (i-1, prior[-580:]))
            for part in parts:
                if part not in seen:
                    yield part
                    seen.add(part)
                    if len(seen) >= budget:
                        return


def sentence_windows(text, width=580):
    """Pack whole sentences from one chunk, retaining exact whitespace and offsets."""
    start = end = 0
    for stop in [m.start() for m in _BREAK.finditer(text)] + [len(text)]:
        if stop - start > width and end > start:
            yield text[start:end].strip()
            start = end
        # An unusually long sentence or table still needs overlapping windows.
        while stop - start > width:
            yield text[start:start + width].strip()
            start += width - 120
        end = stop
    if end > start:
        yield text[start:end].strip()


def supplement_passages(bundle, question, ranked, limit):
    """Reserve a small share for abstract sentences and multi-concept matches.

    Keep the existing top hit and total budget. A mention in a long paragraph
    may be absent from both windows chosen by the lexical retriever.
    """
    if limit < 6:
        return ranked[:limit]
    extra = list(_clause_windows(bundle['chunks'], question, ranked, max(2, limit // 6)))
    extra.extend(_technical_windows(bundle['chunks'], question, max(2, limit // 6)))
    if not ranked and not extra:
        return []
    patterns = [re.compile(r'\b(?:' + pattern + r')\b', re.I)
                for hint, pattern in _CONCEPTS if re.search(hint, question)]
    # Prefer a condition specified in the question over conditions for other
    # experiments. Counts are never taken from the query as answer evidence.
    numbers = re.findall(r'(?<![a-zA-Z0-9.-])\d+(?:\.\d+)?(?![a-zA-Z0-9.])', question)
    conditions = [re.compile(r'(?<![\d.])' + re.escape(n) + r'(?![\d.])') for n in set(numbers)]
    literals = [re.compile(r'\b' + term + r's?\b', re.I)
                for term in sorted(set(re.findall(r'[a-zA-Z]{3,}', question.lower())))]
    patterns.extend(literals)
    abstracts, focused = [], []
    for index, chunk in enumerate(bundle['chunks']):
        text = chunk['text']
        if not text.strip():
            continue
        heading = _ABSTRACT.search(text)
        abstract = heading or any(_ABSTRACT.fullmatch(s) for s in chunk['section_path'])
        if not abstract and sum(bool(p.search(text)) for p in patterns + conditions) < 2:
            continue
        for quote in sentence_windows(text[heading.end():] if heading else text):
            if not quote:
                continue
            if abstract and len(quote) >= 50 and len(abstracts) < 6:
                abstracts.append((index, quote))
            hits = sum(bool(p.search(quote)) for p in patterns)
            matched = sum(bool(p.search(quote)) for p in conditions)
            if hits and hits + matched >= 2:
                focused.append((hits + 4 * matched, index, quote))

    result, seen = [], set()

    def append(row):
        key = (row['anchor']['chunk_id'], row['quote'])
        if key in seen:
            return
        # A complete source window already covers shorter excerpts from
        # that same anchor. Save the slot for another experimental condition.
        if len(key[1]) >= 24 and any(key[0] == cid and key[1] in text for cid, text in seen):
            return
        seen.add(key)
        result.append(row)

    def add_window(index, text):
        source = bundle['chunks'][index]
        append(dict(paper_id=source['paper_id'], source_order=index, record_type=source['type'],
                    anchor=chunk_anchor(source), quote=text, location=evidence_location(source)))

    if ranked:
        append(ranked[0])
    # A high-density methods section can otherwise exhaust the entire
    # supplement. Protect a few opening windows even without an Abstract tag.
    lead = []
    if ranked and limit >= 24:
        lead = abstracts[:3]
        if not lead:
            for idx, chunk in enumerate(bundle['chunks']):
                if chunk['page_number'] != 1 or chunk['type'] != 'text':
                    continue
                if len(chunk['text']) >= 300 and re.search(r'[.!?。！？]', chunk['text']):
                    lead = [(idx, s) for s in sentence_windows(chunk['text'])][:3]
                    break
    picks = lead + extra + (abstracts if ranked else []) + [
        (i, q) for _, i, q in sorted(focused, key=lambda item: -item[0])]
    for i, quote in picks:
        if len(result) >= 1 + limit // 3:
            break
        chunk = bundle['chunks'][i]
        add_window(i, quote)
        # Follow a potentially split measurement only within one page and
        # section. Never concatenate text across anchors or repair a value.
        if (len(result) < 1 + limit // 3 and chunk['type'] == 'text'
                and chunk['text'].rstrip().endswith(quote) and quote[-1:] not in '.!?。！？'
                and i + 1 < len(bundle['chunks'])):
            nxt = bundle['chunks'][i + 1]
            tail = nxt['text'].lstrip()
            if (nxt['type'] == 'text' and nxt['page_number'] == chunk['page_number']
                    and nxt['section_path'] == chunk['section_path']
                    and re.match(r'\d[\d,.]*\s*(?:%|[a-zA-Zμ°])', tail)):
                add_window(i + 1, next(sentence_windows(tail)))
    # Protect distinct experimental conditions that would otherwise fall
    # below the cutoff. A number on its own never qualifies a passage.
    if len(result) + len(ranked) > limit:
        terms = [re.compile(r'\b(?:' + term + r')\b', re.I)
                 for hint, term in _TECHNICAL if re.search(hint, question)]
        terms = set(terms).union(patterns)
        covered = {p for p in terms if any(p.search(r['quote']) for r in result)}
        slots = max(1, limit // 8)
        for row in ranked[1:]:
            if len(result) >= limit or not slots or covered == terms:
                break
            matches = {p:m for p in terms if (m := p.search(row['quote']))}
            if not matches.keys() - covered:
                continue
            if min(m.end() for m in matches.values()) <= max(m.start() for m in matches.values()):
                append(row)
                covered.update(matches)
                slots -= 1
    # Before filling the remaining budget in rank order, protect specific
    # name + concept matches. A frequently repeated paper name alone cannot
    # displace an excerpt discussing a rarer technical term.
    if literals:
        frequencies = [(p, sum(bool(p.search(r['quote'])) for r in ranked)) for p in literals]
        rare = [p for p,n in frequencies if 0 < n <= max(1, len(ranked)//4)]
        reserved = 0
        for row in ranked[1:]:
            if len(result) >= limit:
                break
            quote = row['quote']
            if (any(p.search(quote) for p in rare)
                    and sum(bool(p.search(quote)) for p in patterns) >= 2
                    and (row['anchor']['chunk_id'], quote) not in seen):
                append(row)
                reserved += 1
                if reserved >= max(1, limit//8):
                    break
    for row in ranked[1:]:
        if len(result) >= limit:
            break
        append(row)
    return result
