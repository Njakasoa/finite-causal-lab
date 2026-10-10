"""Exact symbolic primal/dual candidate for all even r>=4; no interpolation."""
from fractions import Fraction as F
from pathlib import Path
import json,signal,sys,time
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))
from experiments.round20.rational_function import Rational as R,evaluate,add,mul
from experiments.round20.explore_family_optimum import instance,affine,solve


def shift(poly,a=4):
    out=()
    for value in reversed(poly):out=add(mul(out,(F(a),F(1))),(value,))
    return out


def sign_certificate(value):
    value=R(value);p=shift(value.p);q=shift(value.q)
    return dict(value=value.encode(),numerator_at_four=list(map(str,p)),denominator_at_four=list(map(str,q)),
                nonnegative=all(x>=0 for x in p) and all(x>=0 for x in q) and bool(q) and q[0]>0,
                strictly_positive=bool(p) and p[0]>0 and all(x>=0 for x in p) and all(x>=0 for x in q) and q[0]>0)


def build():
    r=R((0,1));l=r+1;m=2*r+1;fl=1/(3*l);fh=2/(3*r)
    delta=[-fl,1-fl,-fh,-fl,-fh,1-fh];K=[r,R(1),r,2*l,2*(r-1),R(2)]
    template=instance(4);orbits=template['orbits'];A=template['A'];ids=[i for i,o in enumerate(orbits) if o['face']]
    high=[0,0,1,0,1,1];b=[];uL=2*(r+2)/(3*l);uH=(r+2)/(3*r)
    for j in (1,2):
        for i in range(6):
            u=uH if high[i] else uL;b.append(K[i]*(u if j==1 else 1-u))
    x,null=affine([[row[i] for i in ids] for row in A],b);assert len(null)==1
    base=[R(0) for _ in orbits];direction=[F(0) for _ in orbits]
    for i,value,z in zip(ids,x,null[0]):base[i]=R(value);direction[i]=z
    L0=[[R(3*int(i==j))-sum(w*o['counts'][i]*o['counts'][j]/K[i] for w,o in zip(base,orbits)) for j in range(6)] for i in range(6)]
    z=list(map(F,[1,0,-1,-1,1,0]));w=list(map(F,[0,0,0,0,-1,1]))
    # Direction identity is checked symbolically, not assumed from observed data.
    Lv=[[-sum(t*o['counts'][i]*o['counts'][j]/K[i] for t,o in zip(direction,orbits)) for j in range(6)] for i in range(6)]
    assert all(not (K[i]*Lv[i][j]-w[i]*z[j]-z[i]*w[j]) for i in range(6) for j in range(6))
    equations=[row+[z[i]/K[i]] for i,row in enumerate(L0)]
    equations.extend([K+[F(0)],z+[F(0)]])
    solution=solve(equations,delta+[F(0),F(0)]);h=list(map(R,solution[:6]));y=R(solution[6]);t=y/sum(a*v for a,v in zip(w,h))
    weights=[v+t*d for v,d in zip(base,direction)]
    # Verify every inverse coordinate and degree symbolically.
    L=[[R(3*int(i==j))-sum(v*o['counts'][i]*o['counts'][j]/K[i] for v,o in zip(weights,orbits)) for j in range(6)] for i in range(6)]
    assert all(not(sum(a*v for a,v in zip(row,h))-d) for row,d in zip(L,delta))
    assert all(not(sum(a*v for a,v in zip(row,weights))-rhs) for row,rhs in zip(A,b))
    costs=[]
    for o in orbits:
        counts=o['counts'];costs.append(3*sum(n*v*v for n,v in zip(counts,h))-sum(n*v for n,v in zip(counts,h))**2)
    eq=[[A[i][e] for i in range(12)] for e in ids];rhs=[costs[e] for e in ids]
    for i in (3,4,9,10):eq.append([F(int(i==j)) for j in range(12)]);rhs.append(F(0))
    potentials=list(map(R,solve(eq,rhs)))
    slacks=[sum(A[i][e]*potentials[i] for i in range(12))-cost for e,cost in enumerate(costs)]
    value=sum(k*d*v for k,d,v in zip(K,delta,h));assert not (sum(a*v for a,v in zip(b,potentials))-value)
    N=sum(k*d*d for k,d in zip(K,delta));o1=2*fl+fh;o2=fl+2*fh;D=(r+2)*o1*(1-o1)+(r-1)*o2*(1-o2);c=3*r*l/(2*m*m)
    phi=c*c*value/(2*m);ray=c*c*N*N/(2*m*(3*N-D));next_bound=c*c*(N+2)**2/(2*m*(3*(N+2)-D))
    signs={}
    for i,v in enumerate(weights):signs['weight_'+str(i)]=sign_certificate(v)
    for i,v in enumerate(slacks):signs['slack_'+str(i)]=sign_certificate(v)
    signs['strict_ray_gap']=sign_certificate(phi-ray)
    signs['other_profile_exclusion']=sign_certificate(next_bound-phi)
    signs['marked_h_difference']=sign_certificate(sum(a*v for a,v in zip(w,h)))
    return dict(schema=1,parameter='r>=4',arithmetic='exact rational functions over Q',
                orbits=[dict(layer=o['layer'],counts=o['counts'],face=o['face']) for o in orbits],
                delta=[v.encode() for v in delta],K=[v.encode() for v in K],
                face_parameter=t.encode(),weights=[v.encode() for v in weights],
                h=[v.encode() for v in h],potentials=[v.encode() for v in potentials],
                value=value.encode(),constant=phi.encode(),ray_bound=ray.encode(),next_profile_bound=next_bound.encode(),
                positivity=signs,all_nonnegative=all(s['nonnegative'] for s in signs.values()))


if __name__=='__main__':
    signal.signal(signal.SIGALRM,lambda *_: (_ for _ in ()).throw(TimeoutError('590seconds')));signal.alarm(590)
    start=time.monotonic();doc=build()
    with Path(sys.argv[1]).open('x') as f:f.write(json.dumps(doc,sort_keys=True,indent=2)+'\n')
    print(json.dumps(dict(seconds=time.monotonic()-start,constant=doc['constant'],value=doc['value'],all_nonnegative=doc['all_nonnegative'],failed_signs=[k for k,v in doc['positivity'].items() if not v['nonnegative']]),indent=2))
