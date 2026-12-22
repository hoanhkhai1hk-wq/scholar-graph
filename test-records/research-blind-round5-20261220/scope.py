"""Supplemental full-text checks for unsupported conditions and a two-page gold."""
from seal import PDF,FILES,HERE,seal
import re, pypdfium2 as pdf
patterns=[r'ImageNet[- ]C\b|severity (level )?5|corruption benchmark',r'int[- ]?8|8[- ]bit|quantiz',r'ternary|three[- ]level weights',r'UIEB|underwater|PSNR',r'Iceland|Icelandic',r'MIMIC|chest X|radiograph',r'Pixel 6|mAh\b|battery',r'Scottish|Scotland|accent',r'P99|99th percentile|Spanish',r'2023|Jan(uary)?[ .]+2023']
checks=[]
for i,pattern in enumerate(patterns):
    with pdf.PdfDocument(str(PDF/FILES[i])) as doc:
        pages=[' '.join(doc[p].get_textpage().get_text_bounded().replace('-\r\n','').split()) for p in range(len(doc))]
    hits=[(p+1,t[max(m.start()-28,0):m.end()+35]) for p,t in enumerate(pages) for m in re.finditer(pattern,t,re.I)]
    checks.append(dict(id=f'F{i+41}',pattern=pattern,pages=len(pages),hits=hits))
    if i==6: assert 'other masked time steps of the same utterance' in pages[2]
    print(i+41,hits[:4])
if __name__=='__main__': seal('scope.json',checks)
