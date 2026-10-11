"""Exact local gradient separator search on subintervals of ST parameter t."""
from fractions import Fraction as F
from math import comb
from pathlib import Path
import json,signal,time
from .strong_st import polynomial
from .probe import separator
from .probe_st import faces
from experiments.round62_pure_cube.profile_domain import domain
from experiments.round62_pure_cube.probe_universal import affine_integer,bernstein
HERE=Path(__file__).resolve().parent


def restrict(poly,lo,hi):
    out={}
    for key,value in poly.items():
        for i in range(key[5]+1):
            new=key[:5]+(i,)
            out[new]=out.get(new,F(0))+value*comb(key[5],i)*lo**(key[5]-i)*(hi-lo)**i
    return {k:v for k,v in out.items() if v}


def main():
    signal.alarm(540);start=time.monotonic();data=domain(78,-1)
    A=polynomial(78,-1,'Ga');B=A-polynomial(78,-1,'G');degree=10;attempts=[];leaves=[];failed=[]
    for parent in data['simplices']:
        vv=[data['vertices'][i] for i in parent]
        pending=[(F(0),F(1),0)]
        while pending:
            lo,hi,depth=pending.pop();values=[]
            for poly in (A.terms,B.terms):
                trans,scale=affine_integer(restrict(poly,lo,hi),vv,degree)
                vals,extra=bernstein(trans,degree,(3,3));values.append({k:F(v,scale*extra) for k,v in vals.items()})
            result=separator(*values)
            if result['feasible']:
                c=result['c'];left,right=values
                combined={k:left.get(k,F(0))+c*right.get(k,F(0)) for k in left.keys()|right.keys()}
                zeros,bad=faces(combined,degree,vv);result.update(zero_faces=zeros,bad_zero_faces=bad)
            record={'parent':parent,'interval':[lo,hi],'depth':depth,'certificate':result}
            print(parent,str(lo),str(hi),result['feasible'],flush=True)
            if result['feasible'] and not result['bad_zero_faces']:leaves.append(record)
            elif depth<3:
                attempts.append(record);mid=(lo+hi)/2;pending.extend([(lo,mid,depth+1),(mid,hi,depth+1)])
            else:failed.append(record)
    out={'status':'EXACT_DISCOVERY_REQUIRES_INDEPENDENT_AUDIT','degree':degree,'contrasts':[3,3],'leaves':leaves,'unresolved':failed,'attempts':attempts,'elapsed_seconds':time.monotonic()-start}
    (HERE/'contrast_subdivision.json').write_text(json.dumps(out,indent=2,default=str)+'\n')
    print(json.dumps({'leaves':len(leaves),'unresolved':len(failed),'elapsed_seconds':out['elapsed_seconds']}),flush=True)
if __name__=='__main__':main()
