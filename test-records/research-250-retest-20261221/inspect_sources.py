"""Read-only PDF checks while the live process appends. No scoring or API interaction."""
from audit import load,citations,HERE,save
import sys
cases,db,rows=load()
selected=set(sys.argv[1])
pairs=[(c,r) for c,r in zip(cases,rows) if r['id'][0] in selected]
checks,missing=citations([c for c,r in pairs],db,[r for c,r in pairs])
for key,i,j in missing:
    c,r=next(pair for pair in pairs if pair[1]['id']==key)
    ref=r['paragraphs'][i-1]['citations'][j-1]
    print(key,i,j,next(q['file'] for q in c['refs'] if q['paper_id']==ref['paper']),ref['page'],ref['quote'][:220])

