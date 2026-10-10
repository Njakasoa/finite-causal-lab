"""Independent Fraction-only checker with explicit coordinate support faces.
No constructor, solver or optimizer imports. Derived from round22 checker.
"""
from fractions import Fraction as F
from itertools import product
from math import lcm
from pathlib import Path
import hashlib,json,sys,time


def archive_bytes(path):
    import gzip
    if not path.exists():path=Path(str(path)+'.gz')
    raw=path.read_bytes()
    return gzip.decompress(raw) if path.suffix=='.gz' else raw


def compositions(n,k):
    if k==1:yield (n,);return
    for a in range(n+1):
        for tail in compositions(n-a,k-1):yield (a,)+tail


def rank(rows):
    a=[list(map(F,r)) for r in rows]
    if not a:return 0
    p=0
    for j in range(len(a[0])):
        i=next((i for i in range(p,len(a)) if a[i][j]),None)
        if i is None:continue
        a[p],a[i]=a[i],a[p];v=a[p][j];a[p]=[x/v for x in a[p]]
        for z in range(p+1,len(a)):
            v=a[z][j]
            if v:a[z]=[x-v*y for x,y in zip(a[z],a[p])]
        p+=1
        if p==len(a):break
    return p


def check(cert):
    d=cert['instance'];m,T,r,q=(d[k] for k in ('m','T','r','q'));l=m-r;k=T*r//m;rem=T*r-k*m
    a=(m-rem)*q+r*(k+1-T);dL=F((T-k)*a,T*l);dH=F(k*a,T*r)
    fL=dL-dL.numerator//dL.denominator;fH=dH-dH.numerator//dH.denominator
    uL=F((T-k)*(m-rem),T*l);uH=F(k*(m-rem),T*r);period=lcm(uL.denominator,uH.denominator)
    layers=[k]+([k+1] if rem else []);flat=[];gauges=[]
    DAC=F(0)
    for j in layers:
        f=(T-j)*dL+j*dH;f-=f.numerator//f.denominator
        DAC+=((m-rem) if j==k else rem)*f*(1-f)
    assert DAC==F(d['D'])
    assert sum(g[0] for g in d['groups'])==T
    for g,(n,marked,cats) in enumerate(d['groups']):
        assert sum(mul for mul,delta,high in cats if not high)==l
        assert sum(mul for mul,delta,high in cats if high)==r
        assert sum(mul*F(delta) for mul,delta,high in cats)==0
        flat.extend((g,n,mul,F(delta),high) for mul,delta,high in cats)
    K=[n*mul for g,n,mul,delta,high in flat];delta=[delta for g,n,mul,delta,high in flat]
    assert K==d['K'];assert delta==list(map(F,d['delta']))
    assert sum(K[i]*delta[i] for i in range(len(K)) if flat[i][4])==0
    assert all(x in {-fH,1-fH} if high else x in {-fL,1-fL} for g,n,mul,x,high in flat)
    N=sum(Ki*x*x for Ki,x in zip(K,delta));assert N==F(d['N'])
    assert N==T*(l*fL*(1-fL)+r*fH*(1-fH))
    expected=[]
    for rows in product(*(tuple(compositions(n,len(cats))) for n,_,cats in d['groups'])):
        counts=sum((tuple(row) for row in rows),());j=sum(c*entry[4] for c,entry in zip(counts,flat))
        if j in layers:expected.append((j,counts))
    assert expected==[(o['layer'],tuple(o['counts'])) for o in d['orbits']]
    orbits=d['orbits'];count=[o['counts'] for o in orbits];sdelta=[sum(F(c)*x for c,x in zip(row,delta)) for row in count]
    assert sdelta==[F(o['sum']) for o in orbits]
    A=[];b=[]
    for j in layers:
        for i,(g,n,mul,x,high) in enumerate(flat):
            A.append([F(o['counts'][i]) if o['layer']==j else F(0) for o in orbits])
            u=uH if high else uL;b.append(K[i]*(u if j==k else 1-u))
    assert A==[list(map(F,row)) for row in d['A']];assert b==list(map(F,d['b']))
    for g in range(len(d['groups'])):gauges.append([F(mul) if z==g else F(0) for z,n,mul,x,high in flat])
    assert gauges==[list(map(F,row)) for row in d['gauges']]
    h=list(map(F,cert['potential']));w=list(map(F,cert['weights']));wi=list(map(F,cert['interior_weights']));ids=cert['face_ids'];Vmin=F(cert['minimum_variance']);E=F(cert['energy']);vp=list(map(F,cert['variance_dual']));ep=list(map(F,cert['global_dual']))
    Sh=[sum(F(c)*x for c,x in zip(row,h)) for row in count]
    Q=[T*sum(F(c)*x*x for c,x in zip(row,h))-s*s for row,s in zip(count,Sh)]
    assert all(sum(c*x for c,x in zip(row,h))==0 for row in gauges)
    variance_slack=[sum(p*row[j] for p,row in zip(vp,A))+sdelta[j]**2 for j in range(len(orbits))]
    assert min(variance_slack)>=0;assert sum(p*x for p,x in zip(vp,b))==-Vmin
    assert ids==[j for j,v in enumerate(variance_slack) if not v]
    assert all(sum(p*row[j] for p,row in zip(ep,A))>=Q[j] for j in range(len(orbits)))
    assert sum(p*x for p,x in zip(ep,b))==E
    for weights in (w,wi):
        assert min(weights)>=0;assert all(not weights[j] for j in range(len(weights)) if j not in ids)
        assert all(sum(x*y for x,y in zip(row,weights))==rhs for row,rhs in zip(A,b))
        assert sum(x*s*s for x,s in zip(weights,sdelta))==Vmin
        assert all(T*K[i]*h[i]-sum(x*F(row[i])*s for x,row,s in zip(weights,count,Sh))==K[i]*delta[i] for i in range(len(K)))
        assert sum(x*y for x,y in zip(weights,Q))==E
    ref=list(map(F,cert['reference_weights']));support=cert.get('support_ids',ids)
    assert len(set(support))==len(support) and set(support)<=set(ids)
    assert min(ref)>=0
    if 'support_ids' in cert:assert all(ref[j]>0 for j in support)
    assert all(not ref[j] and not w[j] and not wi[j] for j in range(len(orbits)) if j not in support)
    assert all(sum(x*y for x,y in zip(row,ref))==rhs for row,rhs in zip(A,b))
    assert sum(x*s*s for x,s in zip(ref,sdelta))==Vmin
    if 'support_ids' not in cert:assert min(wi[j] for j in ids)>=F(cert['interior_min_weight'])>=0
    assert sum(Ki*x*y for Ki,x,y in zip(K,delta,h))==E
    faceA=[[row[j] for j in support] for row in A];moves=[]
    for circuit in cert['circuits']:
        z=list(map(F,circuit['move']));u=list(map(F,circuit['u']));v=list(map(F,circuit['v']));scale=F(circuit['scale']);moves.append(z)
        assert len(z)==len(support) and len(u)==len(v)==len(K) and circuit['branch'] in (0,1)
        assert all(sum(x*y for x,y in zip(row,z))==0 for row in faceA)
        assert all(sum(zv*F(count[j][p])*F(count[j][t]) for zv,j in zip(z,support))==scale*(u[p]*v[t]+v[p]*u[t])/2 for p in range(len(K)) for t in range(len(K)))
        branch=u if circuit['branch']==0 else v;assert sum(x*y for x,y in zip(branch,h))==0
    assert len(moves)==rank(moves)==len(support)-rank(faceA)
    q0=q+period*max(0,(2*m*T-q+period-1)//period)
    while not all(0<=F((T-k)*(m-rem)*q0+r*(T-k)*(k+1-T),T*l)+x<=q0 for g,n,mul,x,high in flat if not high) or not all(0<=F(k*(m-rem)*q0+r*k*(k+1-T),T*r)+x<=q0+1 for g,n,mul,x,high in flat if high):q0+=period
    assert all((F((T-k)*((m-rem)*q0+r*(k+1-T)),T*l)+x).denominator==1 for g,n,mul,x,high in flat if not high)
    assert all((F(k*((m-rem)*q0+r*(k+1-T)),T*r)+x).denominator==1 for g,n,mul,x,high in flat if high)
    beta=F(rem,m);p=F(r,m);c=T*p*(1-p)/(T*T*p*(1-p)-beta*(1-beta));coefficient=c*c*E/(2*m)
    return dict(parameters=[m,T,r,q],period=period,seed_q=q0,orbits=len(orbits),face_orbits=len(ids),face_dimension=len(ids)-rank([[row[j] for j in ids] for row in A]),support_orbits=len(support),support_dimension=len(support)-rank(faceA),energy=str(E),profile_coefficient=str(coefficient))


def main(path):
    start=time.monotonic();doc=json.loads(archive_bytes(path));assert doc['schema']=='finite-causal-lab/linear-circuit-closure/v1'
    results=[check(c) for c in doc['certificates']]
    print(json.dumps(dict(verified=results,sha256=hashlib.sha256(archive_bytes(path)).hexdigest(),seconds=time.monotonic()-start),sort_keys=True,indent=2))

if __name__=='__main__':main(Path(sys.argv[1]))
