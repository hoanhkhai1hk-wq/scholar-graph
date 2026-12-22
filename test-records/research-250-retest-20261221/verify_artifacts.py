"""Check local integrity, outputs and links, then write a manifest of evidence files."""
import csv
import re
from evaluate import HERE, ROOT, digest, read, prepare
from verify_full import suite


def verify():
    cases,tasks,db,inputs=prepare()
    assert inputs==read(HERE/'inputs.json')
    assert all(digest(ROOT/p)==sha for p,sha in read(HERE/'final-code.json').items())
    assert all(digest(HERE/p)==sha for p,sha in read(HERE/'review.json')['files'].items())
    assert len(suite(HERE/'junit/targeted.xml'))==228
    assert len(suite(HERE/'junit/focused.xml'))==67
    stats=read(HERE/'audit.json')['combined']
    assert len(cases)==len(tasks)==stats['total']==250
    ids=[t[0] for t in tasks]
    with (HERE/'results.csv').open(encoding='utf-8-sig',newline='') as handle:
        lines=list(csv.DictReader(handle))
    assert [r['题号'] for r in lines]==ids
    assert [r['题号'] for r in lines if r['本次判定']!='通过']==stats['misses']
    assert len(lines)-len(stats['misses'])==stats['after']
    assert [r['题号'] for r in lines if r['变化']=='恢复']==stats['recovered']
    assert [r['题号'] for r in lines if r['变化']=='新增失分']==stats['regressed']
    for file in HERE.glob('*.md'):
        data=file.read_text(encoding='utf8')
        if file.name=='per-question.md':
            assert re.findall(r'^## ([B-F]\d{2})$',data,re.M)==ids
        for path in re.findall(r'\]\(([^)]+)\)',data):
            target,_,anchor=path.partition('#')
            assert (HERE/target).is_file(),(file.name,target)
            if anchor: assert anchor.upper() in ids
    files=sorted(p for p in HERE.rglob('*') if p.is_file() and p.name!='SHA256SUMS'
                 and '__pycache__' not in p.parts)
    for p in files:
        assert not re.search(rb'(sk-[a-zA-Z0-9]{20,}|Bearer [a-zA-Z0-9._-]{14,})',p.read_bytes()),p.name
    manifest=HERE/'SHA256SUMS'
    manifest.write_text(''.join(digest(p)+'  '+p.relative_to(HERE).as_posix()+'\n' for p in files),
                        encoding='utf8',newline='\n')
    for line in manifest.read_text().splitlines():
        sha,path=line.split('  ',1)
        assert digest(HERE/path)==sha
    print('Verified',len(files),'files,',len(tasks),'questions,',len(db),'papers')


if __name__=='__main__':
    verify()
