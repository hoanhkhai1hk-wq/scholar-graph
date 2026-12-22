"""Parse untouched PDFs in an isolated evaluation store. No answer generation."""
import os
import sys
import json
from pathlib import Path
from datetime import datetime, timezone

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[1]
sys.path.insert(0,str(ROOT/'backend'))
from scholar_graph.pipeline import Pipeline

STORE = ROOT/'output/research-blind-round5/records'
FILES = [s+'.pdf' for s in '2002.05709 1911.05722 2006.07733 2111.06377 2102.05918 2201.12086 2006.11477 2106.07447 2004.04906 2005.11401'.split()]


def parse():
    os.environ['SCHOLAR_GRAPH_DEDUP_MODE']='off'
    os.environ['SCHOLAR_GRAPH_OCR_CACHE_DIR']=str(STORE/'models'/'paddlex')
    os.environ['SCHOLAR_GRAPH_QA_MODE']='extractive'
    results = []
    for file in FILES:
        pipeline = Pipeline(STORE)
        try:
            doc = pipeline.parse(STORE.parent/'papers'/file)
            record = dict(file=file,paper_id=doc['paper_meta']['id'],chunks=len(doc['chunks']),
                          status='parsed',pages=doc['paper_meta'].get('page_count'))
        except Exception as exc:
            record = dict(file=file,status='failed',exception=type(exc).__name__,message=str(exc)[:180])
        record['finished_utc']=datetime.now(timezone.utc).isoformat()
        print(record,flush=True)
        results.append(record)
        (OUT/'parse.json').write_text(json.dumps(results,ensure_ascii=False,indent=2),encoding='utf8')
    if not all(r['status']=='parsed' for r in results):
        raise SystemExit(1)


if __name__=='__main__':
    parse()
