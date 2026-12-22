"""Load the live run's frozen corpus and verify the separate post-run regression fix."""
from evaluate import HERE,ROOT,BASE,E,GOLD,read,digest

KEY='backend/scholar_graph/workspace_research.py'
ARCHIVE=HERE/'workspace_research.evaluated.txt'
FINAL='4daa68ca2337b9c19ad4ff4a10ca37f865360eab65d0d13455b4b02a346d06c5'


def prepare():
    inputs=read(HERE/'inputs.json')
    assert digest(ROOT/KEY)==FINAL
    for path,sha in inputs.items():
        asset=ARCHIVE if path==KEY else ROOT/path
        assert digest(asset)==sha, path
    by_file={}
    for path in inputs:
        if path.endswith('/paper-meta.json'):
            folder=(ROOT/path).parent
            doc={name.replace('-','_'):read(folder/(name+'.json'))
                 for name in ('paper-meta','chunks','reference-entries','citation-links')}
            by_file[doc['paper_meta']['id']]=doc
    cases=[]
    tasks=[]
    db={}
    for source,sha in GOLD.items():
        assert digest(source/'frozen.json')==sha
        for c in read(source/'frozen.json')['cases']:
            ids=[]
            for ref in c['refs']:
                path=ROOT/({'D':'output/research-blind-round3/papers','E':'output/research-blind-round4/papers'}.get(c['id'][0],'pdf'))/ref['file']
                pid=ref['paper_id']
                if pid not in db:
                    assert 'paper-'+digest(path)==pid
                    db[pid]=by_file[pid]
                ids.append(pid)
            cases.append(c)
            tasks.append((c['id'],ids,c['question']))
    assert len(db)==41 and len(cases)==200
    return cases,tasks,db,inputs

