"""Check exact historical JUnit identifiers, outcomes and non-overlap."""
import json
import xml.etree.ElementTree as ET
from pathlib import Path

HERE=Path(__file__).resolve().parent
BASE=HERE.parent/'research-100-retest-20261220/junit'
OUT=HERE/'junit'


def suite(path):
    tree=ET.parse(path)
    item,=tree.iter('testsuite')
    tests=list(item.iter('testcase'))
    assert all(item.get(k)=='0' for k in ('failures','errors','skipped'))
    ids={(t.get('classname'),t.get('name')) for t in tests}
    assert len(tests)==len(ids)==int(item.get('tests'))
    assert all(not list(t) for t in tests)
    return ids,float(item.get('time'))


def verify():
    groups={}
    seen=set()
    for group,count in [('fast',223),('special',112),('coverage',26),('improvements',81),
                        ('validation',27),('focused',57),('reliability',16),('conditions',15)]:
        path=OUT/(group+'.xml')
        ids,seconds=suite(path)
        assert len(ids)==count and not ids.intersection(seen)
        if group!='conditions':
            assert ids==suite(BASE/path.name)[0]
        else:
            assert len(seen)==542 and {x[0] for x in ids}=={'tests.test_research_conditions'}
        seen.update(ids)
        groups[group]=dict(passed=count,seconds=seconds,baseline_ids_verified=group!='conditions')
    result=dict(groups=groups,regression=542,additional=15,unique=len(seen),failed=0,errors=0,skipped=0)
    (OUT/'summary.json').write_text(json.dumps(result,indent=2),encoding='utf8')
    print(result)


if __name__=='__main__':
    verify()
