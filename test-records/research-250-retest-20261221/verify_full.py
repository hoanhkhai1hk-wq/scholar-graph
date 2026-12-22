"""Require identical historical test identities and all green on the current full layer."""
import xml.etree.ElementTree as ET
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
old = HERE.parent/'research-200-retest-20261220/junit'
out = HERE/'junit'


def suite(path):
    suite, = ET.parse(path).iter('testsuite')
    cases = list(suite.iter('testcase'))
    keys = {(x.get('classname'), x.get('name')) for x in cases}
    assert len(cases)==len(keys)==int(suite.get('tests'))
    assert all(int(suite.get(k))==0 for k in ('failures','errors','skipped'))
    assert all(all(y.tag=='properties' for y in x) for x in cases)
    return keys


fast, full, live = [suite(out/name) for name in ('fast.xml','full.xml','integration-final.xml')]
assert fast == suite(old/'fast-final.xml') and len(fast)==223 and fast<=full
assert live == suite(old/'integration.xml') and not live.intersection(full)
model = suite(out/'real-model-recheck.xml')
first = list(ET.parse(out/'integration.xml').iter('testcase'))
key = lambda x:(x.get('classname'), x.get('name'))
assert len(model)==5 and model<=live
assert len(first)==9 and {key(x) for x in first}==live
original_failures={key(x) for x in first if x.find('failure') is not None}
assert len(original_failures)==3 and original_failures<=model
prior = suite(old/'full-final.xml')
assert prior<=full and len(prior)+len(live)==1190
new = full-prior
assert len(new)==10 and all('test_research_evidence_selection' in t[0] for t in new)
summary = dict(initial_integration_failures=sorted(original_failures),model_recheck=len(model),fast_in_full=len(fast),regular=len(full),integration=len(live),new_tests=sorted(new),
               total_unique=len(full|live),historical_matched=1190,failed=0,errors=0,skipped=0)
(out/'summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding='utf8')
print(summary['total_unique'])
