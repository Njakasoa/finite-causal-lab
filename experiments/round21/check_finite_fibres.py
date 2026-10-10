"""Independent exhaustive comparison of central tensors and the CP degree criterion."""
from collections import Counter
from fractions import Fraction as F
from itertools import product, combinations_with_replacement
from pathlib import Path
import json, signal, sys, time


def check(m,t,r,q):
    n=m*q+r;l=m-r;k,h=divmod(t*r,m)
    a=(m-h)*q+r*(k+1-t);b=h*q+r*(t-k)
    assert a>=0 and b>=0
    margin=tuple(q+int(i>=l) for i in range(m))
    cells=[e for e in product(range(m),repeat=t) if sum(i>=l for i in e) in (k,k+1)]
    actual=set();checked=0;balanced=0
    for indices in combinations_with_replacement(range(len(cells)),n):
        checked+=1
        sums=[[0]*m for _ in range(t)];degrees=[[0]*m for _ in range(t)]
        for index in indices:
            e=cells[index];low=sum(i>=l for i in e)==k
            for mode,i in enumerate(e):sums[mode][i]+=1;degrees[mode][i]+=low
        if all(tuple(row)==margin for row in sums):
            balanced+=1;actual.add(tuple(tuple(row) for row in degrees))
    rows=[d for d in product(*(range(v+1) for v in margin)) if sum(d)==a]
    predicted={d for d in product(rows,repeat=t) if sum(sum(row[l:]) for row in d)==k*a}
    assert actual==predicted,(m,t,r,q,actual-predicted,predicted-actual)
    return dict(m=m,T=t,r=r,q=q,central_multisets_examined=checked,
                balanced_tensors=balanced,degree_profiles=len(actual),criterion_exact=True)


def run():
    cases=[(2,2,1,q) for q in range(5)]+[(2,3,1,q) for q in (1,2)]
    cases += [(3,2,r,q) for r in (1,2) for q in (1,2)]+[(3,3,r,1) for r in (1,2)]
    results=[check(*case) for case in cases]
    return dict(verified=True,cases=results,scope='finite exhaustive comparison only',
                total_multisets=sum(x['central_multisets_examined'] for x in results),
                total_profiles=sum(x['degree_profiles'] for x in results))

if __name__=='__main__':
    signal.alarm(590)
    data=json.dumps(run(),indent=2,sort_keys=True)+'\n'
    if len(sys.argv)>1:Path(sys.argv[1]).write_text(data)
    else:print(data,end='')
