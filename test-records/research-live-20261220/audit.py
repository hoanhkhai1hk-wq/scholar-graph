"""Replay the evidence checks for this one adjudicated run. Never calls a model."""
from pathlib import Path
import hashlib
import json
import re
import sys
import unicodedata

import pypdfium2 as pdfium

BASE = Path(__file__).resolve().parent
ROOT = BASE.parents[1]
sys.path.insert(0, str(ROOT/'tests'))
from evaluate_research_holdout import (prepare, plan_query, candidate_depth, evidence_candidates,
                                       prioritize_passages, filter_formula_evidence)

# Labels are the reviewer's decisions for exactly this archived run. Do not reuse
# as automatic labels for new responses.
LIVE_SHA = 'cae51959348216093a4cc69536bc3efce2b52535ba38a1294d801d4a6fb47ba1'


def norm(s):
    s = unicodedata.normalize('NFKC', s).replace('\x02', '').replace('\u00ad', '')
    s = re.sub(r'\s+', '', s)
    return re.sub(r'(?<=[a-zA-Z])-(?=[a-zA-Z]|$)', '', s)


def replay(case, db):
    patterns = {
        'Q01': r'400\s*(?:million|M\b)|400,000,000',
        'Q03': r'164\s+(?:original|handwritten)',
        'Q04': r'70\.2%', 'Q07': r'four exemplars',
        'Q12': r'inside the residual',
        'Q13': r'400\s*(?:million|M\b)|400,000,000',
    }
    if case['id'] not in patterns:
        return []
    found = []
    q = case['question']
    for ref in case['papers']:
        b = db[ref['paper_id']]
        pool = evidence_candidates(b, plan_query(q), limit=candidate_depth(q, 48))
        kept, _ = filter_formula_evidence([b], prioritize_passages(pool, q)[:48])
        pattern = patterns[case['id']]
        if case['id'] == 'Q13' and ref['file'].startswith('1910.'):
            pattern = r'750\s*GB'
        hits = [{'page': c['anchor']['page_number'], 'rank': i,
                 'match': match.group()} for i, c in enumerate(kept, 1)
                if (match := re.search(pattern, ' '.join(c['quote'].split()), re.I))]
        found.append({'paper': ref['file'], 'pattern': pattern, 'count': len(kept), 'hits': hits})
    return found


def audit():
    raw = (BASE/'live.json').read_bytes()
    if hashlib.sha256(raw).hexdigest() != LIVE_SHA:
        raise ValueError('Changed live answers require a new review')
    run = json.loads(raw)
    cases, db, _ = prepare()
    if run['frozen_sha256'] != hashlib.sha256((BASE/'frozen.json').read_bytes()).hexdigest():
        raise ValueError('Gold set mismatch')
    reviews = json.loads((BASE/'review.json').read_bytes())
    calls = [c for r in run['rows'] for c in r['calls']]
    assert len(calls) == run['calls'] and len(cases) == run['planned'] == run['attempted']
    assert all(c['http_status'] == 200 and c['status'] == 'succeeded' for c in calls)
    groups, decisions = {}, []
    for case, row, review in zip(cases, run['rows'], reviews, strict=True):
        assert case['id'] == row['id'] == review['id']
        citations = []
        for p in row.get('paragraphs', []):
            for c in p['citations']:
                ref, = [s for s in case['papers'] if s['paper_id'] == c['paper']]
                chunk, = [item for item in db[c['paper']]['chunks'] if item['chunk_id'] == c['chunk']]
                assert chunk['page_number'] == c['page'] and chunk['paper_id'] == c['paper']
                assert c['quote'] and c['quote'] in chunk['text']
                with pdfium.PdfDocument(str(ROOT/'pdf'/ref['file'])) as doc:
                    page = doc[c['page']-1].get_textpage().get_text_bounded()
                    assert norm(c['quote']) in norm(page), (case['id'], c['page'])
                citations.append(dict(file=ref['file'], page=c['page'], chunk_exact=True, pdf_normalized=True))
        replayed = replay(case, db)
        if replayed:
            assert sum(r['count'] for r in replayed) == row['evidence_ready']['candidates']
        if review['passed']:
            assert 'error' not in row and row['refused'] == (case['category'] == 'unanswerable')
        group = groups.setdefault(case['category'], dict(passed=0, total=0))
        group['total'] += 1
        group['passed'] += int(review['passed'])
        decisions.append(dict(**review, category=case['category'], calls=len(row['calls']),
                              citations=citations, lexical_replay=replayed))
    totals = dict(passed=sum(r['passed'] for r in decisions), total=len(decisions),
                  terminal_answers=sum('paragraphs' in r for r in run['rows']),
                  citations=sum(len(r['citations']) for r in decisions),
                  calls=len(calls), total_tokens=sum(c['total_tokens'] for c in calls))
    result = dict(live_sha256=LIVE_SHA, frozen_sha256=run['frozen_sha256'], totals=totals,
                  by_category=groups, reviewed=decisions)
    (BASE/'audit.json').write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding='utf8')
    print(totals, groups)


if __name__ == '__main__':
    audit()
