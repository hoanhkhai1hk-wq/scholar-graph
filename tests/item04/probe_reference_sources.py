"""Real public-source diagnostics; never count a URL as a downloaded paper."""
import concurrent.futures
import json
from pathlib import Path
import sys
import time
import httpx

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'data/item04-recovery-20261209-run/probes'
OUT.mkdir(parents=True, exist_ok=True)
refs = json.loads((ROOT / 'test-records/item04-20261028/remaining-references.json').read_text(encoding='utf-8'))


def probe(ref):
    rows = []
    for name, url, params in [
        ('semantic', 'https://api.semanticscholar.org/graph/v1/paper/search',
         {'query': ref['title'].replace('-', ' '), 'limit': 5, 'fields': 'title,authors,year,externalIds,openAccessPdf,url'}),
        ('crossref', 'https://api.crossref.org/works', {'query.bibliographic': ref['title'], 'rows': 5}),
        ('dblp', 'https://dblp.org/search/publ/api', {'q': ref['title'], 'format': 'json', 'h': 5}),
    ]:
        started = time.monotonic()
        try:
            response = httpx.get(url, params=params, timeout=20, headers={'User-Agent': 'ScholarGraph/0.1 reference-recovery'}, follow_redirects=True)
            (OUT / f'{ref["number"]}-{name}.txt').write_text(response.text, encoding='utf-8')
            body = response.json() if response.status_code == 200 else {}
            if name == 'crossref':
                candidates = [{'title': x.get('title'), 'year': x.get('published'), 'doi': x.get('DOI'),
                               'authors': x.get('author'), 'links': x.get('link')} for x in body.get('message', {}).get('items', [])]
            elif name == 'semantic':
                candidates = body.get('data', [])
            else:
                candidates = body.get('result', {}).get('hits', {})
            rows.append({'provider': name, 'status': response.status_code, 'seconds': round(time.monotonic() - started, 2), 'candidates': candidates})
        except Exception as error:
            rows.append({'provider': name, 'error': type(error).__name__, 'seconds': round(time.monotonic() - started, 2)})
    report = {'number': ref['number'], 'title': ref['title'], 'probes': rows}
    (OUT / f'{ref["number"]}-summary.json').write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps({'number': ref['number'], 'probes': [{k: v for k, v in x.items() if k != 'candidates'} for x in rows]}, ensure_ascii=False), flush=True)


with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
    list(pool.map(probe, sorted(refs, key=lambda r: r['number'])))
