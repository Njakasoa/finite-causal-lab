"""Deterministic rational certificates for the canonical 2+1 analysis."""
from fractions import Fraction as F
from itertools import product
from math import lcm
from pathlib import Path
import json,signal,sys
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))
from experiments.round29_canonical.explore import build as base_case
from experiments.round29_canonical.recover import recover
from experiments.round29_canonical.structure import run as structure, BASIS
from experiments.round21_escape.search import instance,LinearProgram
from experiments.round19.analyze_obstruction import solve


def solve_certificate(doc,h):
    K=doc['K'];T=doc['T'];orbits=doc['orbits'];E=sum(k*d*x for k,d,x in zip(K,doc['delta'],h))
    cost=[T*sum(c*x*x for c,x in zip(o['counts'],h))-sum(c*x for c,x in zip(o['counts'],h))**2 for o in orbits]
    lp=LinearProgram(doc['A'],doc['b']);_,maximum,_=lp.maximize(cost);assert maximum==E
    dual=solve([[row[i]for row in doc['A']]for i in lp.last_basis],[cost[i]for i in lp.last_basis])
    slacks=[sum(row[i]*y for row,y in zip(doc['A'],dual))-cost[i]for i in range(len(orbits))]
    assert min(slacks)>=0;tight=[i for i,s in enumerate(slacks)if not s]
    station=[[o['counts'][i]*sum(c*x for c,x in zip(o['counts'],h))for o in orbits]for i in range(len(K))]
    rhs=[k*(T*x-d)for k,x,d in zip(K,h,doc['delta'])]
    primal=LinearProgram([[row[i]for i in tight]for row in doc['A']+station],doc['b']+rhs)
    small,_,_=primal.maximize([F(0)]*len(tight));weights=[F(0)]*len(orbits)
    for i,w in zip(tight,small):weights[i]=w
    return dict(instance=doc,potential=h,energy=E,weights=weights,dual=dual,slacks=slacks)


def category_maps(doc):
    modes=[]
    for g,(number,_,cats) in enumerate(doc['groups']):
        ids=[4*g+i for i,(n,d,high) in enumerate(cats)for _ in range(n)]
        modes += [ids]*number
    return modes


def tree_witness(doc,weights):
    maps=category_maps(doc);m=doc['m'];lookup={tuple(o['counts']):i for i,o in enumerate(doc['orbits'])}
    graph={i:[]for i in range(m*doc['T'])}
    for cell in product(range(m),repeat=doc['T']):
        counts=[0]*len(doc['K'])
        for t,state in enumerate(cell):counts[maps[t][state]]+=1
        index=lookup.get(tuple(counts))
        if index is None or not weights[index]:continue
        vertices=[m*t+s for t,s in enumerate(cell)]
        for a,b in product(vertices,repeat=2):
            if a!=b:graph[a].append((b,cell))
    reached={0};queue=[0];tree=[]
    for a in queue:
        for b,cell in graph[a]:
            if b in reached:continue
            reached.add(b);queue.append(b);tree.append(dict(edge=[a,b],cell=cell))
    assert len(reached)==m*doc['T']
    return tree


def finish(case):
    doc=case['instance'];m,T,r,q=[doc[z]for z in ('m','T','r','q')];l=m-r
    k,h=divmod(T*r,m);a=(m-h)*q+r*(k+1-T)
    fH=F(k*a,T*r)%1;fL=F((T-k)*a,T*l)%1
    uH=F(k*(m-h),T*r);uL=F((T-k)*(m-h),T*l)
    period=lcm(uH.denominator,uL.denominator);seed=q
    while seed<2*m*T:seed+=period
    sigma=F(r*l,m*m);beta=F(h,m);c=T*sigma/(T*T*sigma-beta*(1-beta))
    case.update(fractions=dict(H=fH,L=fL),c=c,coefficient=c*c*case['energy']/(2*m),
       degree_period=period,seed_q=seed,connected_tree=tree_witness(doc,case['weights']),
       low_contrasts=[case['potential'][1]-case['potential'][0],case['potential'][5]-case['potential'][4]],
       high_contrasts=[case['potential'][3]-case['potential'][2],case['potential'][7]-case['potential'][6]])
    return case


def obstruction():
    old=base_case(9,3,4,6);doc=instance(9,3,4,6,list(reversed(old['groups'])))
    ids=[i for i,o in enumerate(doc['orbits'])if o['layer']==1]
    cols=[doc['orbits'][i]['counts']for i in ids];A=[[F(x)for x in row]for row in zip(*cols)]
    selected=[(2,0,0,0,0,0,1,0),(1,1,0,0,0,0,1,0),(2,0,0,0,0,0,0,1),
              (0,1,1,0,1,0,0,0),(1,0,0,1,1,0,0,0),(1,0,1,0,0,1,0,0),(1,0,0,1,0,1,0,0)]
    special=[cols.index(tuple(c))for c in selected]
    weights=[F(0)]*len(cols);direction=[F(0)]*len(cols)
    for i,w,d in zip(special,map(F,('1/5','4/5','1','4/5','8/5','1/5','7/5')),(-1,1,0,-1,1,1,-1)):
        weights[i]=w;direction[i]=F(d)
    h=list(map(F,(0,4,F(-1,2),F(1,2),0,2,0,3)))
    sums=[sum(c*x for c,x in zip(col,h))for col in cols];cost=[x*x for x in sums]
    dual=solve([[row[i]for row in A]for i in special],[cost[i]for i in special])
    slacks=[cost[i]-sum(row[i]*y for row,y in zip(A,dual))for i in range(len(cols))]
    assert min(slacks)>=0;assert {i for i,s in enumerate(slacks)if not s}==set(special)
    assert len(set(sums))==len(cols)
    linear=[[sum(c*b[j]for c,b in zip(col,BASIS))for j in range(5)]for col in cols]
    matrix=[[sum(d*v[i]*v[j]for d,v in zip(direction,linear))for j in range(5)]for i in range(5)]
    b=doc['b'][:8]
    projected=h[:]
    for group,(number,_,cats) in enumerate(doc['groups']):
        mean=sum(pop*h[4*group+i]for i,(pop,d,high)in enumerate(cats))/doc['m']
        for i in range(4):projected[4*group+i]-=mean
    z=[F(-4),F(-4),F(5),F(5)]*2
    zpart=sum(K*x*t for K,x,t in zip(doc['K'],projected,z))/sum(K*t*t for K,t in zip(doc['K'],z))
    projected=[x-zpart*t for x,t in zip(projected,z)]
    shift=sum(c*(y-x)for c,x,y in zip(cols[0],h,projected))
    projected_dual=[d+2*shift*x+shift*shift/3 for d,x in zip(dual,h)]
    assert [sum(a*w for a,w in zip(row,weights))for row in A]==b
    return dict(parameters=[9,3,4,6],layer=1,columns=cols,margins=b,support=special,
       positive_weights=weights,direction=direction,raw_potential=h,projection_sums=sums,
       projected_potential=projected,projected_shift=shift,projected_dual=projected_dual,
       lower_dual=dual,slacks=slacks,basis=BASIS,quadratic_matrix=matrix,
       determinant_indices=[0,1,2,3],determinant=F(1),parameter_interval=[F(-1,5),F(1,5)])


def build():
    old=base_case();doc=instance(9,3,4,6,list(reversed(old['groups'])))
    scalar=solve_certificate(doc,[F(10,27)*d for d in doc['delta']])
    rare=recover();rare={z:rare[z]for z in ('instance','potential','energy','weights','dual','slacks')}
    strata={k:v for k,v in structure().items()if k.endswith(('rare','dense'))}
    for name,v in strata.items():
        first=[F(0)]*5;first[0 if name.startswith('1')else 2]=F(2)
        second=list(map(F,(-1,1,1,1,-1)))if name.endswith('dense')else list(map(F,(0,1,0,0,0)))
        v['factors']=[first,second]
    return dict(schema='finite-causal/canonical-two-group-v1',
       scope='PB canonical global controls, a curved layer transition, and conditional factor theorem.',
       cases=[finish(scalar),finish(rare)],obstruction=obstruction(),extreme_mark_strata=strata)

def no_floats(value):
    if isinstance(value,float):raise TypeError('float in exact certificate')
    if isinstance(value,dict):
        for item in value.values():no_floats(item)
    elif isinstance(value,(tuple,list)):
        for item in value:no_floats(item)

if __name__=='__main__':
    signal.alarm(460);doc=build();no_floats(doc)
    Path(sys.argv[1]).write_text(json.dumps(doc,default=str,indent=2,sort_keys=True)+'\n')
