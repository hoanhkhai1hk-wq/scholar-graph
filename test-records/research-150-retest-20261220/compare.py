"""Describe the change in retrieval for every prior miss, using frozen references."""
from evaluate import BASE, D, HERE, read, save
from audit import before


def compare():
    after = read(HERE/'retrieval.json')
    previous = read(BASE/'retrieval.json')
    third = {x['id']:x['papers'] for x in read(D/'retrieval.json')}
    misses = [x for x in before(BASE)+before(D) if x['verdict']!='pass']
    records=[]
    for case in misses:
        key=case['id']
        if key in third:
            prior=third[key]
            count=prior[0]['candidates']
            rank=prior[0].get('rank')
        else:
            item,=[r for r in previous if r['id']==key]
            count,rank=item['candidates'],item['final']
        new=next((x for x in after if x['id']==key),None)
        records.append(dict(id=key,previous=case['verdict'],old_candidates=count,old_rank=rank,
                            new_rank=new['final'] if new else None,reference_expected=new is not None))
    save(HERE/'before-after-ranks.json', records)
    print(records)


if __name__=='__main__':
    compare()
