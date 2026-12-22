"""Post-score lexical probes. Only check which literals the existing extractor sees."""
from decimal import Decimal
import re
from audit import HERE,load,save
from scholar_graph.workspace_research import values


def literals(text):
    return sorted(format(Decimal(v),'f')+('%' if pct else '') for v,pct in values(text))


def inspect():
    cases,db,rows=load()
    details=[]
    for c,r in zip(cases,rows,strict=True):
        message=r.get('error',{}).get('message','')
        match=re.search('数值或单位无法回溯到引用原文：([^；]+)',message)
        if not match:
            continue
        missing=match[1].split(', ')
        snippets={s:literals(s) for s in re.findall(r'[A-Za-z0-9.%-]+',c['question'])
                  if set(literals(s)).intersection(missing)}
        details.append(dict(id=c['id'],unverified=missing,extracted_from_question=literals(c['question']),
                            matching_fragments=snippets))
    result={'scope':'仅探测 values()，输入是原问题及另列的合成短语。没有被拦模型草稿，不能断言实际失败来自这些短语。',
            'questions':details,
            'synthetic':{phrase:literals(phrase) for phrase in ['上一层','上游层','多了一倍','翻倍','top-1','1%']}}
    save(HERE/'number-diagnostics.json',result)
    print(result)


if __name__=='__main__':
    inspect()
