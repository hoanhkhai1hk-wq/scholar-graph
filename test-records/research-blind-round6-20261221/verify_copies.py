"""Recheck response bytes for sources with distinct ETags."""
from pathlib import Path
import json,subprocess,hashlib
here=Path(__file__).resolve().parent
checks=[]
for s in json.loads((here/'downloads.json').read_bytes()):
    if not s['etag_sha256'] or s['etag_sha256']==s['sha256']:
        continue
    url='https://arxiv.org/pdf/'+s['file'][:-4]
    proc=subprocess.run(['curl.exe','--noproxy','*','-sS','--fail','--max-time','150','--retry','1',url],stdout=subprocess.PIPE)
    h=hashlib.sha256(proc.stdout).hexdigest() if proc.returncode==0 else None
    checks.append(dict(file=s['file'],second_sha=h,exit=proc.returncode,identical=h==s['sha256']))
    print(checks[-1],flush=True)
    (here/'copies.json').write_text(json.dumps(checks,indent=2),encoding='utf8')

(here/'copies.json').write_text(json.dumps(checks,indent=2),encoding='utf8')
assert all(x['identical'] for x in checks)
