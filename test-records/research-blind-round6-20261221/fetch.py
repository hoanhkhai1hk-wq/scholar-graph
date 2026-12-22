"""Fetch only this cohort's public arXiv manuscripts in the isolated output tree."""
from pathlib import Path
import hashlib,json,re,subprocess
from datetime import datetime,timezone
HERE=Path(__file__).resolve().parent
PDF=HERE.parents[1]/'output/research-blind-round6/papers'
papers=[]
for aid in '2203.15556 2401.00448 1803.03635 1810.05270 1902.10186 1908.04626 1905.11946 2104.00298 1807.11164 1801.04381 2107.03312 2210.13438'.split():
    url='https://arxiv.org/pdf/'+aid
    path=PDF/(aid+'.pdf')
    hdr=PDF/(aid+'.headers')
    if not path.exists():
        subprocess.run(['curl.exe','--noproxy','*','--max-time','150','--fail','--retry','1','-sS','-D',str(hdr),'-o',str(path.with_suffix('.tmp')),url],check=True)
        path.with_suffix('.tmp').rename(path)
    meta=hdr.read_text()
    data=path.read_bytes()
    sha=hashlib.sha256(data).hexdigest()
    version=re.search(re.escape(aid)+r'v\d+',meta)
    etag=re.search(r'sha256:([a-f0-9]{64})',meta)
    assert data.startswith(b'%PDF-') and b'%%EOF' in data[-2000:] and all(int(n)==len(data) for n in re.findall(r'(?i)content-length: (\d+)',meta))
    print(aid,len(data),flush=True)
    papers.append(dict(url=url,file=path.name,version=version[0] if version else None,sha256=sha,etag_sha256=etag[1] if etag else None,bytes=len(data),checked_utc=datetime.now(timezone.utc).isoformat()))
with (HERE/'downloads.json').open('x') as f:
    json.dump(papers,f,indent=2)
