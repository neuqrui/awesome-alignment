"""Primary intervention labels, by year of the cited version (Figure 3)."""
import csv
from collections import Counter
from pathlib import Path

def series(rows):
    years = sorted({int(r['year']) for r in rows})
    assert len(rows) == len({r['paper_key'] for r in rows}) == 82
    assert years == list(range(2021, 2027))
    axes = {
        'Target': ('dim_what', {'Response':'Response','Reasoning':'Reasoning','Action':'Action','Trajectory':'Trajectory'}),
        'Mechanism': ('dim_how', {
            'SFT':'SFT','RL':'RL','Runtime':'Runtime','RepAlign':'Repr. / edit','PrefOpt':'Preference',
            'OPD':'Distillation','Distill':'Distillation', **dict.fromkeys(
                ['Reflection','SFT_RL','SFT_Aux','Attr_SFT_RL','RL_OPD','SFT_Search','Guard_RL'],'Other / mixed')}),
        'Stage': ('dim_when',{'Safety_Post':'Safety post','Deployment':'Runtime',
            'Cap_Post':'Adaptation','Pretrain':'Pre / mid','Mid_Train':'Pre / mid','Post_Deploy':'Mixed'})
    }
    result=[]
    for axis,(key,mapping) in axes.items():
        assert {r[key] for r in rows} == set(mapping)
        counts=Counter((mapping[r[key]],int(r['year'])) for r in rows)
        for label in dict.fromkeys(mapping.values()):
            n=0
            for y in years:
                n+=counts[label,y]
                result.append(dict(axis=axis,label=label,year=y,annual=counts[label,y],cumulative=n))
        for y in years:
            assert sum(r['cumulative'] for r in result if r['axis']==axis and r['year']==y)==sum(int(r['year'])<=y for r in rows)
    return result

def write(data):
    with (data/'corpus_coding.csv').open(encoding='utf8',newline='') as f:
        records=series(list(csv.DictReader(f)))
    with (data/'trends.csv').open('w',encoding='utf8',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=list(records[0]),lineterminator='\n')
        writer.writeheader()
        writer.writerows(records)

if __name__=='__main__':
    write(Path(__file__).resolve().parent)
