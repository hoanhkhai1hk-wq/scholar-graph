"""Compare names, parameters and outcomes with the historical regression suite."""
from pathlib import Path
import xml.etree.ElementTree as ET
import json

root = Path(__file__).resolve().parent
baseline = root.parent/'research-retest-20261220'/'junit'
target = root/'junit'


def read(path):
    tree = ET.parse(path)
    suite, = tree.iter('testsuite')
    assert all(suite.get(k)=='0' for k in ['failures','errors','skipped'])
    tests = list(suite.iter('testcase'))
    ids = {(x.get('classname'),x.get('name')) for x in tests}
    assert all(not list(t) for t in tests) and len(ids)==len(tests)==int(suite.get('tests'))
    return ids,float(suite.get('time'))


def run():
    original, extra = set(), set()
    summary = {}
    for group,n in [('fast',223),('special',112),('coverage',26),('improvements',81),('validation',27),('focused',42)]:
        file=group+'.xml'
        prior,_=read(baseline/file)
        ids,time=read(target/file)
        assert len(prior)==n and prior <= ids and not ids.intersection(original)
        if group=='focused':
            extra = ids
            assert len(ids-prior)==15 and all(x[0]=='tests.test_research_passages' for x in ids-prior)
        else:
            assert ids==prior
            original.update(ids)
        summary[group]=dict(passed=len(ids),matched_baseline=len(prior),new=len(ids-prior),seconds=time)
    assert len(original)==469 and len(extra)==57
    summary.update(regression=len(original),additional=len(extra),unique_passed=len(original|extra),
                   failures=0,errors=0,skipped=0)
    print(summary)
    (target/'summary.json').write_text(json.dumps(summary,indent=2),encoding='utf8')


if __name__=='__main__':
    run()
