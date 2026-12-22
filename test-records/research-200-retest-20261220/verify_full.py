"""Compare every collected offline node with the actual JUnit outcomes."""
import json
import xml.etree.ElementTree as ET
from pathlib import Path
from collections import Counter
HERE=Path(__file__).resolve().parent
BASE=HERE.parent/'research-150-retest-20261220/junit'
OUT=HERE/'junit'


def suite(path):
    tree=ET.parse(path)
    item,=tree.iter('testsuite')
    tests=list(item.iter('testcase'))
    assert all(item.get(k)=='0' for k in ('failures','errors','skipped'))
    ids={(t.get('classname'),t.get('name')) for t in tests}
    assert len(tests)==len(ids)==int(item.get('tests'))
    assert all(all(c.tag=='properties' for c in t) for t in tests)
    return ids,float(item.get('time'))

def check():
    results={}
    full,seconds=suite(OUT/'full-final.xml')
    fast,_=suite(OUT/'fast-final.xml')
    assert fast==suite(BASE/'fast.xml')[0] and fast<=full
    assert len(full)==1181 and len(fast)==223
    remaining=set(full)
    for f in sorted(BASE.glob('*.xml')):
        ids,_=suite(f)
        assert ids <= remaining, (f.name, ids-remaining)
        remaining-=ids
        results[f.stem]=len(ids)
    assert sum(results.values())==557
    added={x for x in remaining if x[0] in {'tests.test_research_technical','tests.test_research_named_scalars'}}
    assert len(added)==24
    first=list(ET.parse(OUT/'full.xml').iter('testcase'))
    assert len(first)==1171 and sum(t.find('failure') is not None for t in first)==2
    assert {(x.get('classname'),x.get('name')) for x in first} <= full
    detail=dict(historical_groups=results,baseline_matched=557,technical=len(added),
                other=len(remaining-added),unique=len(full),failed=0,errors=0,skipped=0,
                fast_separate_run=len(fast),full_seconds=seconds,
                per_file=dict(sorted(Counter(k for k,_ in full).items())))
    if (OUT/'integration.xml').exists():
        real,elapsed=suite(OUT/'integration.xml')
        assert not full.intersection(real)
        names=(OUT/'optional-acceptance.txt').read_text(encoding='utf-8-sig').splitlines()
        assert real=={(f[:-3].replace('/','.'),n) for f,n in
                      (line.split('::') for line in names if '::' in line)}
        assert len(real)==9
        detail.update(integration=len(real),integration_seconds=elapsed,total_unique=len(full|real))
    print({k:v for k,v in detail.items() if k!='per_file'})
    (OUT/'summary.json').write_text(json.dumps(detail,indent=2),encoding='utf8')

if __name__=='__main__':
    check()
