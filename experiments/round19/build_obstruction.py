"""Explicit rational primal/dual witness for the variance obstruction."""
from collections import Counter,defaultdict
from fractions import Fraction as F
from itertools import product
from math import lcm
from pathlib import Path
import json,signal,sys

DELTA=((F(-1,9),F(-1,9),F(8,9),F(-1,3),F(-1,3)),
       (F(-1,9),)*3+(F(-1,3),F(2,3)),
       (F(-1,9),)*3+(F(-1,3),F(2,3)))
HNUM=((-8,-8,226,-105,-105),(-35,-35,-35,-66,171),(-35,-35,-35,-66,171))
POTENTIALS={1:((5054,154346,9800),(0,0,70152)),2:((6728,170528,38666),(0,0,84846))}
MASSES={(2,2,(0,2)):F(2,3),(1,2,(0,0)):F(4,3),
        (2,1,(1,1)):F(1,9),(1,1,(0,1)):F(8,9),
        (2,0,(1,1)):F(2,9),(1,0,(0,2)):F(4,3),(1,0,(0,1)):F(4,9)}
CELLS=[e for e in product(range(5),repeat=3) if sum(i>=3 for i in e) in (1,2)]


def category(t,i):return (0 if i<2 else (1 if i==2 else 2)) if t==0 else (0 if i<3 else i-2)


def assign(high_sets,degrees):
    columns=[[None]*3 for _ in high_sets]
    for t in range(3):
        for high,states in ((False,range(3)),(True,range(3,5))):
            slots=[a for a,s in enumerate(high_sets) if (t in s)==high]
            labels=[i for i in states for _ in range(degrees[t][i])]
            assert len(slots)==len(labels)
            for a,i in zip(slots,labels):columns[a][t]=i
    return Counter(map(tuple,columns))


def encode(B):return [dict(cell=e,weight=str(w)) for e,w in sorted(B.items()) if w]


def build():
    buckets=defaultdict(list)
    for e in CELLS:
        key=(sum(i>=3 for i in e),category(0,e[0]),tuple(sorted(category(t,e[t]) for t in (1,2))))
        buckets[key].append(e)
    B={e:mass/len(buckets[key]) for key,mass in MASSES.items() for e in buckets[key]}
    potentials=[[[str(F(POTENTIALS[j][int(t>0)][category(t,i)],626**2)) for i in range(5)] for t in range(3)] for j in (1,2)]
    seed=assign([(0,)]*4+[(1,)]*5+[(2,)]*5,[(3,3,4,2,2),(3,3,3,2,3),(3,3,3,2,3)])
    seed+=assign([(0,1)]*3+[(0,2)]*3+[(1,2)]*2,[(1,1,0,3,3),(1,1,1,3,2),(1,1,1,3,2)])
    step=assign([(t,) for t in range(3) for _ in range(12)],[(8,8,8,6,6)]*3)
    step+=assign([(0,1)]*3+[(0,2)]*3+[(1,2)]*3,[(1,1,1,3,3)]*3)
    base={e:F(2,27) if sum(i>=3 for i in e)==1 else F(1,36) for e in CELLS}
    regularized=[]
    for eps in (F(1,2),F(1,5),F(1,17)):
        mixed={e:(1-eps)*B.get(e,0)+eps*w for e,w in base.items()}
        D=lcm(9,*(w.denominator for w in mixed.values()))
        regularized.append(dict(epsilon=str(eps),period=D,cells=encode(mixed)))
    return dict(schema=1,parameters=dict(m=5,T=3,r=2,q_residue=4,period=9),
                profile=[[str(x) for x in row] for row in DELTA],
                inverse_witness=[[str(F(x,626)) for x in row] for row in HNUM],
                potentials=potentials,optimal_tensor=encode(B),seed_q=4,seed=encode(seed),increment=encode(step),
                regularized=regularized,norm_squared='20/9',variance='94/81',ray_bound='324/27875',
                optimal_constant='11502/978125',next_profile_bound='29241/1456250',
                scope='finite primal and dual identities; universal limit uses analytical IG and obstruction proof',
                compiled_formalization=False)

if __name__=='__main__':
    signal.signal(signal.SIGALRM,lambda *_: (_ for _ in ()).throw(TimeoutError('590seconds')));signal.alarm(590)
    with Path(sys.argv[1]).open('x') as f:f.write(json.dumps(build(),indent=2,sort_keys=True)+'\n')
