"""Check raw PDF identities and further gold constraints before sealing."""
from seal import PDF,FILES,HERE,seal,read
import re, pypdfium2 as pdf
patterns={2:r'B200|Blackwell',4:r'\bLion\b',6:r'Swahili',9:r'Apple M4|P95',12:r'96 ?kHz|surround sound|5\.1 channels'}
checks=[]
versions={v['file']:v['version'] for v in read(HERE/'downloads.json')}
for i,file in enumerate(FILES,1):
    with pdf.PdfDocument(str(PDF/file)) as doc:
        pages=[' '.join(doc[p].get_textpage().get_text_bounded().replace('-\r\n','').split()) for p in range(len(doc))]
    first=pages[0]
    assert versions[file] in first.replace(' ',''),file
    if i==1:
        assert all(k in first for k in ('70B parameters','Gopher (280B)','4× more more data','67.5%','less compute for fine-tuning and inference'))
    if i==12: assert '24 kHz monophonic and 48 kHz stereophonic' in first
    if i in patterns:
        pattern=patterns[i]
        hits=[(p+1,m.group()) for p,t in enumerate(pages) for m in re.finditer(pattern,t,re.I)]
        assert not hits
        checks.append(dict(id=f'G{46+len(checks)}',file=file,pattern=pattern,pages=len(pages),hits=hits))
if __name__=='__main__': seal('scope.json',checks)
