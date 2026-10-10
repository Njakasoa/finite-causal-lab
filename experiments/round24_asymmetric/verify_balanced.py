"""Independent exact check of the six bounded balanced-transfer closures."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import argparse, json, signal


def verify_case(row,cert):
    js=row['high_corrections'];assert sum(js)==4;groups=[]
    for j in js:
        a,n=divmod(4-j,5);c,k=divmod(j,3)
        cats=[(5-n,F(a)-F(8,15),False),(n,F(a)+F(7,15),False),(3-k,F(c)-F(4,9),True),(k,F(c)+F(5,9),True)]
        groups.append([x for x in cats if x[0]])
    K=[mult for g in groups for mult,_,_ in g];delta=[v for g in groups for _,v,_ in g];high=[h for g in groups for _,_,h in g];n=len(K)
    orbits=row['doc']['orbits'];counts=[o['counts'] for o in orbits];layers=[o['layer'] for o in orbits]
    expected=[]
    for choices in product(*(range(len(g)) for g in groups)):
        v=[0]*n;offset=0
        for g,k in zip(groups,choices):v[offset+k]=1;offset+=len(g)
        layer=sum(x*h for x,h in zip(v,high))
        if layer in (1,2):expected.append((tuple(v),layer))
    assert len(counts)==len(expected) and set(zip(map(tuple,counts),layers))==set(expected)
    assert row['doc']['K']==K and list(map(F,row['doc']['delta']))==delta
    A=[[F(c[i] if layer==j else 0) for c,layer in zip(counts,layers)] for j in (1,2) for i in range(n)]
    u=[F(7,9) if h else F(14,15) for h in high]
    b=[k*(u[i] if j==1 else 1-u[i]) for j in (1,2) for i,k in enumerate(K)]
    assert [[F(x) for x in r] for r in row['doc']['A']]==A
    assert list(map(F,row['doc']['b']))==b
    assert len(cert['weights'])==len(counts)
    w=list(map(F,cert['weights']));h=list(map(F,cert['potential']));dual=list(map(F,cert['dual']));E=F(cert['energy'])
    assert len(h)==n and len(dual)==len(A) and all(q>=0 for q in w)
    assert all(sum(a*x for a,x in zip(r,w))==rhs for r,rhs in zip(A,b))
    offset=0
    for g in groups:
        size=len(g);assert sum(K[i]*h[i] for i in range(offset,offset+size))==0;assert sum(K[i]*delta[i] for i in range(offset,offset+size))==0;offset+=size
    sums=[sum(c*x for c,x in zip(v,h)) for v in counts]
    assert all(3*k*h[i]-sum(weight*c[i]*s for weight,c,s in zip(w,counts,sums))==k*delta[i] for i,k in enumerate(K))
    assert E==sum(k*d*x for k,d,x in zip(K,delta,h))
    costs=[3*sum(c*x*x for c,x in zip(v,h))-s*s for v,s in zip(counts,sums)]
    slacks=[sum(p*r[j] for p,r in zip(dual,A))-cost for j,cost in enumerate(costs)]
    assert all(x>=0 for x in slacks) and all(not x or not q for x,q in zip(slacks,w))
    assert sum(p*rhs for p,rhs in zip(dual,b))==E
    # Eventual CP feasibility: an explicit q=91 in the required class.
    q=91;a=7*q-3;dstar=[F(a,9) if z else F(2*a,15) for z in high]
    assert all((v+d).denominator==1 and 0<=v+d<=q+int(z) for v,d,z in zip(dstar,delta,high))
    assert sum(k*d for k,d,z in zip(K,delta,high) if z)==0
    return dict(high_corrections=js,energy=str(E),orbits=len(w),cp_seed_q=91,status='PASS')


def main():
    p=argparse.ArgumentParser();p.add_argument('initial',type=Path);p.add_argument('refined',type=Path);p.add_argument('output',type=Path);a=p.parse_args()
    initial=json.loads(a.initial.read_text());refined=json.loads(a.refined.read_text());rows={tuple(r['high_corrections']):r for r in initial['results']};certs={tuple(r['high_corrections']):r['closure'] for r in initial['results'] if r.get('closure')}
    certs.update({tuple(r['high_corrections']):r['closure'] for r in refined['results'] if r.get('closure')});assert len(certs)==6
    results=[verify_case(rows[js],c) for js,c in sorted(certs.items())]
    out=dict(schema='finite-causal-lab/balanced-transfer-verification/v1',results=results,scope='six targeted balanced profiles only')
    a.output.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print(json.dumps(out,indent=2,sort_keys=True))
if __name__=='__main__':signal.alarm(480);main()
