"""Extract old global contrasts, including undefined gaps in absent categories."""
from fractions import Fraction as F
from pathlib import Path
import json
import sys

ROOT=Path(__file__).resolve().parents[2]


def review(case, source, label):
    doc=case['instance']; h=list(map(F,case['potential']))
    groups=[]; offset=0
    for modes,unused,cats in doc['groups']:
        values={}
        for i,(pop,charge,high) in enumerate(cats):
            values[(bool(high),F(charge)>0)]=h[offset+i]
        offset+=len(cats)
        gaps={}
        for high,name in ((False,'L'),(True,'H')):
            if all((high,mark) in values for mark in (False,True)):
                gaps[name]=values[high,True]-values[high,False]
            else:
                gaps[name]=None
        groups.append(dict(modes=modes,gaps=gaps,
                           high_marked=sum(pop for pop,d,high in cats
                                           if high and F(d)>0)))
    groups.sort(key=lambda row:-row['modes'])
    comparisons={}
    for typ in ('L','H'):
        a,s=(g['gaps'][typ] for g in groups)
        comparisons[typ]=None if a is None or s is None else s-a
    return dict(source=source,label=label,
                parameters=[doc[k] for k in ('m','T','r','q')],
                energy=case['energy'],groups=groups,singleton_minus_double=comparisons,
                scope='Archived certified optimum; this extraction does not rerun its checker.')


def build():
    rows=[]
    for folder in ('round29_canonical','round30_central'):
        source=f'experiments/{folder}/certificate.json'
        doc=json.loads((ROOT/source).read_text())
        rows += [review(case,source,f'case {i}') for i,case in enumerate(doc['cases'])]
    source='experiments/round25_balanced/certificates.json'
    old=json.loads((ROOT/source).read_text())
    for row in old['closures']:
        case=row['certificate']; doc=case['instance']
        if (doc['m'],doc['r'],doc['q']) in ((11,4,29),(12,5,2)):
            rows.append(review(case,source,f"closure {row['archive_index']}"))
    return dict(scope='Read-only review, six archived global cases; null means undefined.',
                cases=rows)


if __name__=='__main__':
    Path(sys.argv[1]).write_text(json.dumps(build(),default=str,indent=2,
                                          sort_keys=True)+'\n')
