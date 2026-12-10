"""Check publisher/author indexes found through actual title searches."""
import concurrent.futures
import json
from pathlib import Path
import httpx
import pypdfium2 as pdfium

OUT = Path(__file__).resolve().parents[2] / 'data/item04-recovery-20261209-run/primary-probes'
OUT.mkdir(parents=True, exist_ok=True)
URLS = {
    'acl2006': 'https://aclanthology.org/events/acl-2006/',
    'emnlp2009': 'https://aclanthology.org/events/emnlp-2009/',
    'naacl2006': 'https://aclanthology.org/events/naacl-2006/',
    'cl1993': 'https://aclanthology.org/events/cl-1993/',
    'acl2013': 'https://aclanthology.org/events/acl-2013/',
    'jmlr2014': 'https://jmlr.org/papers/v15/',
    'hochreiter': 'https://www.bioinf.jku.at/publications/older.html',
    'schmidhuber': 'https://people.idsia.ch/~juergen/onlinepub.html',
    'gradient_pdf': 'https://www.bioinf.jku.at/publications/older/ch7.pdf',
    'lstm_pdf': 'https://people.idsia.ch/~juergen/lstm1997-2024head.pdf',
}


def check(item):
    name, url = item
    try:
        r = httpx.get(url, timeout=30, follow_redirects=True)
        p = OUT / (name + ('.pdf' if name.endswith('_pdf') else '.html'))
        p.write_bytes(r.content)
        result = {'name': name, 'url': str(r.url), 'status': r.status_code, 'bytes': len(r.content)}
        if r.content.startswith(b'%PDF-'):
            doc = pdfium.PdfDocument(r.content)
            result.update(pages=len(doc), first_page=doc[0].get_textpage().get_text_range()[:2300])
            doc.close()
        (OUT / (name + '.json')).write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding='utf-8')
        print(json.dumps(result, ensure_ascii=False), flush=True)
    except Exception as e:
        print(json.dumps({'name': name, 'error': type(e).__name__}, ensure_ascii=False), flush=True)


with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
    list(pool.map(check, URLS.items()))
