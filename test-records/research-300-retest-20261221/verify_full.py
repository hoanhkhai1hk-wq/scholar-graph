"""Require identical historical test identities and all green on the current full layer."""
import xml.etree.ElementTree as ET
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
old = HERE.parent/'research-250-retest-20261221/junit'
out = HERE/'junit'


def suite(path):
    suite, = ET.parse(path).iter('testsuite')
    cases = list(suite.iter('testcase'))
    keys = {(x.get('classname'), x.get('name')) for x in cases}
    assert len(cases)==len(keys)==int(suite.get('tests'))
    assert all(int(suite.get(k))==0 for k in ('failures','errors','skipped'))
    assert all(all(y.tag=='properties' for y in x) for x in cases)
    return keys


from datetime import datetime
ended=max(datetime.fromisoformat(r['completed_utc']) for f in HERE.glob('live-*.json') for r in json.loads(f.read_bytes())['rows'])
batches=['regular-final.xml','model.xml','offline.xml']
for filename in batches:
    started=datetime.fromisoformat(next(ET.parse(out/filename).iter('testsuite')).get('timestamp'))
    assert started>ended
full,model,local=[suite(out/name) for name in batches]
fast=suite(out/'fast.xml')
assert fast==suite(old/'fast.xml') and len(fast)==223 and fast<=full
assert suite(out/'targeted-final.xml')<=full and suite(out/'full.xml')==full
assert len(full)==1205 and len(model)==5 and len(local)==4
assert len(full|model|local)==1214
prior=suite(old/'full.xml')|suite(old/'integration-final.xml')
assert len(prior)==1200 and prior<=full|model|local
new=(full|model|local)-prior
assert len(new)==14 and all('test_research_context_windows' in t[0] for t in new)
summary=dict(total_unique=len(full|model|local),fast_in_full=len(fast),regular=len(full),model=len(model),local=len(local),
             after_qa=batches,prior_matches=len(prior),new_tests=sorted(new),failed=0,errors=0,skipped=0)
(out/'summary.json').write_text(json.dumps(summary,indent=2),encoding='utf8')
print(summary['total_unique'],summary['prior_matches'])
