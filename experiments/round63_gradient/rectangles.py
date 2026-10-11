"""Exact dyadic contrast rectangles, including their admissible boundaries."""
from fractions import Fraction as F
from math import comb
from pathlib import Path
import json,signal,time
from .strong_st import polynomial
from .probe import separator
from experiments.round62_pure_cube.profile_domain import domain
from experiments.round62_pure_cube.probe_universal import affine_integer,bernstein
HERE=Path(__file__).resolve().parent


def restrict(poly,axis,lo,hi):
    out={}
    for key,value in poly.items():
        for i in range(key[axis]+1):
            new=key[:axis]+(i,)+key[axis+1:]
            out[new]=out.get(new,F(0))+value*comb(key[axis],i)*lo**(key[axis]-i)*(hi-lo)**i
    return {k:v for k,v in out.items() if v}


def check_faces(values,degree,vertices,box):
    a0,a1,t0,t1=box;tests_a=[None]+([0] if a0>0 else [])+([3] if a1<1 else [])
    tests_t=[None,0]+([3] if t1<1 else []);bad=[]
    for ia in tests_a:
        for it in tests_t:
            supports={frozenset(i for i,n in enumerate((degree-sum(k[:4]),)+k[:4]) if n) for k,v in values.items()
                      if v>0 and (ia is None or k[4]==ia) and (it is None or k[5]==it)}
            for mask in range(1,32):
                face=frozenset(i for i in range(5) if mask>>i&1)
                if any(s<=face for s in supports):continue
                if not any(all(test(vertices[i])==0 for i in face) for test in
                           (lambda v:v[2],lambda v:v[3],lambda v:2*v[2]-v[3],lambda v:2*v[3]-v[2])):
                    bad.append([ia,it,sorted(face)])
    return bad


def main():
    signal.alarm(540);start=time.monotonic();data=domain(78,-1)
    A=polynomial(78,-1,'Ga');B=A-polynomial(78,-1,'G');degree=10;attempts=[];leaves=[];failed=[]
    for parent in data['simplices']:
        vv=[data['vertices'][i] for i in parent]
        affine=[]
        for poly in (A.terms,B.terms):
            trans,scale=affine_integer(poly,vv,degree);affine.append({k:F(v,scale) for k,v in trans.items()})
        pending=[((F(0),F(1),F(0),F(1)),0)]
        while pending:
            box,depth=pending.pop();a0,a1,t0,t1=box;values=[]
            for poly in affine:
                restricted=restrict(restrict(poly,4,a0,a1),5,t0,t1)
                vals,extra=bernstein(restricted,degree,(3,3));values.append({k:F(v,extra) for k,v in vals.items()})
            result=separator(*values)
            if result['feasible']:
                c=result['c'];left,right=values
                combined={k:left.get(k,F(0))+c*right.get(k,F(0)) for k in left.keys()|right.keys()}
                result['bad_zero_faces']=check_faces(combined,degree,vv,box)
            record={'parent':parent,'box':box,'depth':depth,'certificate':result}
            print(parent,tuple(map(str,box)),result['feasible'],flush=True)
            if result['feasible'] and not result['bad_zero_faces']:leaves.append(record)
            elif depth<6:
                attempts.append(record)
                if depth%2==0:
                    mid=(a0+a1)/2;pending.extend([((a0,mid,t0,t1),depth+1),((mid,a1,t0,t1),depth+1)])
                else:
                    mid=(t0+t1)/2;pending.extend([((a0,a1,t0,mid),depth+1),((a0,a1,mid,t1),depth+1)])
            else:failed.append(record)
    out={'status':'EXACT_DISCOVERY_REQUIRES_INDEPENDENT_AUDIT','degree':degree,'contrasts':[3,3],'leaves':leaves,'unresolved':failed,'attempts':attempts,'elapsed_seconds':time.monotonic()-start}
    (HERE/'rectangles.json').write_text(json.dumps(out,indent=2,default=str)+'\n')
    print(json.dumps({'leaves':len(leaves),'unresolved':len(failed),'elapsed_seconds':out['elapsed_seconds']}),flush=True)
if __name__=='__main__':main()
