"""Recheck the archived runs, not a scoring oracle for future model outputs."""
import hashlib
import json
from pathlib import Path
import sys
import unicodedata
import re

import pypdfium2 as pdfium

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / 'tests'))
from evaluate_research_holdout import BASE, FROZEN, prepare, lexical_audit

HASHES = {
    'baseline': 'cae51959348216093a4cc69536bc3efce2b52535ba38a1294d801d4a6fb47ba1',
    'first': '6e49ac3fb36908d142346f983de01149e76a02e9137db9cde329a991922df064',
    'final': '3bd02e31dcb96402d944e47fe3bd63418534b271bbcab5c11e514a6553d0e720',
}


def read(path):
    return json.loads(path.read_bytes())


def norm(text):
    text = unicodedata.normalize('NFKC', text).replace('\x02','').replace('\u00ad','')
    text = re.sub(r'\s+', '', text)
    return re.sub(r'(?<=[a-zA-Z])-(?=[a-zA-Z]|$)', '', text)


def check_source(case, citation, db):
    ref, = [r for r in case['papers'] if r['paper_id'] == citation['paper']]
    source, = [c for c in db[ref['paper_id']]['chunks'] if c['chunk_id'] == citation['chunk']]
    page, quote = citation['page'], citation['quote']
    assert source['paper_id'] == ref['paper_id'] and source['page_number'] == page
    assert quote and quote in source['text']
    with pdfium.PdfDocument(str(ROOT/'pdf'/ref['file'])) as pdf:
        assert 1 <= page <= len(pdf)
        assert norm(quote) in norm(pdf[page-1].get_textpage().get_text_bounded()), (case['id'], quote)
    return dict(file=ref['file'], page=page, chunk_exact=True, pdf_normalized=True)


def check_run(name, path, cases, db, labels):
    if hashlib.sha256(path.read_bytes()).hexdigest() != HASHES[name]:
        raise ValueError('The responses have changed. New semantic review required.')
    run = read(path)
    assert run['frozen_sha256'] == FROZEN and run['model'] == 'deepseek-chat'
    assert len(cases) == run['planned'] == run['attempted'] == 16
    calls = [c for row in run['rows'] for c in row['calls']]
    assert len(calls) == run['calls']
    assert all(c['http_status'] == 200 and c['status'] == 'succeeded' for c in calls)
    details, groups = [], {}
    for case, row, label in zip(cases, run['rows'], labels, strict=True):
        assert case['id'] == row['id'] == label['id']
        verdict = label if name == 'baseline' else label.get(name, label['final'])
        paragraphs = row.get('paragraphs', [])
        sources = [check_source(case, c, db) for p in paragraphs for c in p['citations']]
        if verdict['passed']:
            assert paragraphs and 'error' not in row
            assert row['refused'] == (case['category'] == 'unanswerable')
            if row['refused']:
                assert all(p['kind'] == 'limitation' for p in paragraphs)
                if name != 'baseline':
                    assert not sources
            else:
                cited = {c['paper'] for p in paragraphs if p['kind']=='answer' for c in p['citations']}
                assert cited == {ref['paper_id'] for ref in case['papers']}
        group = groups.setdefault(case['category'], {'passed':0, 'total':0})
        group['total'] += 1
        group['passed'] += int(verdict['passed'])
        details.append(dict(id=row['id'], passed=verdict['passed'], reason=verdict['reason'],
                            calls=len(row['calls']), sources=sources))
    return dict(live_sha256=HASHES[name], groups=groups, passed=sum(r['passed'] for r in details),
                total=len(details), model_calls=len(calls), tokens=sum(c['total_tokens'] for c in calls),
                citations=sum(len(r['sources']) for r in details), reviewed=details)


def main():
    cases, db, _ = prepare()
    baseline = read(BASE/'audit.json')
    assert baseline['live_sha256'] == HASHES['baseline']
    labels = read(HERE/'review.json')
    report = {
        'baseline': check_run('baseline', BASE/'live.json', cases, db, baseline['reviewed']),
        'first': check_run('first', HERE/'live.json', cases, db, labels),
        'final': check_run('final', HERE/'final.json', cases, db, labels),
    }
    assert read(HERE/'lexical.json') == lexical_audit(cases, db)
    for name, run in report.items():
        print(name, run['passed'], '/', run['total'], run['citations'], 'verified sources', run['groups'])
    (HERE/'audit.json').write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf8')


if __name__ == '__main__':
    main()
