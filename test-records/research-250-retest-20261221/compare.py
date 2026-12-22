"""Compare the lexical candidate snapshots. Does not call a model or score answers."""
from evaluate import BASE,F,HERE,read,save,digest,ROOT
import ast,difflib,hashlib

def check():
    baseline=read(F/'inputs.json')
    gates={}
    files=[]
    for name in ['workspace_research','research_passages']:
        path='backend/scholar_graph/'+name+'.py'
        before=HERE/(name+'.before.txt')
        assert digest(before)==baseline[path]
        assert digest(ROOT/path)==read(HERE/'inputs.json')[path]
        old=before.read_text(encoding='utf8')
        new=(ROOT/path).read_text(encoding='utf8')
        files.extend(difflib.unified_diff(old.splitlines(True),new.splitlines(True),fromfile='a/'+path,tofile='b/'+path))
        if name=='workspace_research':
            def functions(text):
                return {m.name:hashlib.sha256(ast.get_source_segment(text,m).encode()).hexdigest()
                        for m in ast.parse(text).body if isinstance(m,ast.FunctionDef)}
            previous=functions(old)
            current=functions(new)
            for k in sorted(previous.keys()-{'research_stream'}):
                assert previous[k]==current[k]
                gates[k]=previous[k]
    save(HERE/'unchanged-functions.json',gates)
    (HERE/'round5.diff').write_text(''.join(files),encoding='utf8')
    old=read(BASE/'retrieval.json')+[dict(id=x['id'],file=r['file'],final=r['rank'])
        for x in read(F/'retrieval.json') for r in x['papers'] if r['page']]
    new=read(HERE/'retrieval.json')
    records=[]
    for prev,cur in zip(old,new,strict=True):
        assert prev['id']==cur['id'] and prev['file']==cur['file']
        records.append(dict(id=cur['id'],file=cur['file'],page=cur['page'],old=prev['final'],new=cur['final']))
    save(HERE/'before-after-ranks.json',records)
    print(len(records),sum(bool(x['old']) for x in records),sum(bool(x['new']) for x in records))
    print([x for x in records if bool(x['old'])!=bool(x['new'])])
if __name__=='__main__':
    check()
