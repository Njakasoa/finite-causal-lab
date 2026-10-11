"""Adaptive exact local separators Ga+c*bGb for card78 negative sign."""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import json,signal,time
from .strong_st import polynomial
from .probe import separator
from .probe_st import faces
from experiments.round62_pure_cube.profile_domain import domain
from experiments.round62_pure_cube.probe_universal import affine_integer,bernstein
HERE=Path(__file__).resolve().parent


def main():
    signal.alarm(540);start=time.monotonic();data=domain(78,-1)
    A=polynomial(78,-1,'Ga');B=A-polynomial(78,-1,'G');polys=(A.terms,B.terms)
    degree=max(sum(k[:4]) for p in polys for k in p);cache={};attempts=[];leaves=[];failed=[]
    def classify(vv):
        key=tuple(vv)
        if key in cache:return cache[key]
        vals=[]
        for poly in polys:
            affine,scale=affine_integer(poly,vv,degree);coeff,extra=bernstein(affine,degree,(3,3))
            vals.append({k:F(v,scale*extra) for k,v in coeff.items()})
        answer=separator(*vals)
        if answer['feasible']:
            lo,hi=answer['lower'],answer['upper'];c=answer['c']
            for d in range(1,33):
                choices=[F(i,d) for i in range(-2*d,2*d+1) if (lo is None or F(i,d)>lo) and (hi is None or F(i,d)<hi)]
                if choices:c=min(choices,key=abs);break
            left,right=vals;combined={k:left.get(k,F(0))+c*right.get(k,F(0)) for k in left.keys()|right.keys()}
            zero,bad=faces(combined,degree,vv);answer.update(c=c,zero_faces=zero,bad_zero_faces=bad)
        cache[key]=answer;return answer
    for parent in data['simplices']:
        vv=[data['vertices'][i] for i in parent];result=classify(vv)
        if result['feasible'] and not result['bad_zero_faces']:
            leaves.append({'parent':parent,'vertices':vv,'certificate':result});continue
        solution=None
        for i,j in combinations(range(5),2):
            mid=tuple((x+y)/2 for x,y in zip(vv[i],vv[j]));children=[]
            for replaced in (i,j):
                child=list(vv);child[replaced]=mid;test=classify(child);children.append({'vertices':child,'certificate':test})
            success=all(r['certificate']['feasible'] and not r['certificate']['bad_zero_faces'] for r in children)
            attempts.append({'parent':parent,'edge':[i,j],'success':success,'children':children})
            print(parent,[i,j],success,flush=True)
            if success:solution=(i,j,children);break
        if solution:
            i,j,children=solution
            leaves.extend({'parent':parent,'bisected_edge':[i,j],**child} for child in children)
        else:failed.append({'parent':parent,'certificate':result})
    out={'status':'EXACT_DISCOVERY_REQUIRES_INDEPENDENT_AUDIT','degree':degree,'contrasts':[3,3],'leaves':leaves,'unresolved':failed,'attempts':attempts,'elapsed_seconds':time.monotonic()-start}
    (HERE/'subdivision_strong.json').write_text(json.dumps(out,indent=2,default=str)+'\n')
    print(json.dumps({'leaves':len(leaves),'unresolved':len(failed),'elapsed_seconds':out['elapsed_seconds']}),flush=True)
if __name__=='__main__':main()
