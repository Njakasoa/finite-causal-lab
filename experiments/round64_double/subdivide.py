"""Exact edge refinements for the remaining196 negative gradient diagnostic."""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import json,signal,time
from .domain import domain
from .model import moments
from experiments.round62_pure_cube.universal_polynomial import variable
from experiments.round62_pure_cube.probe_universal import affine_integer,bernstein
HERE=Path(__file__).resolve().parent


def main():
    signal.alarm(540);start=time.monotonic();data=domain(196,-1)
    poly=moments(196,-1)['G'].substitute([variable(i) if i!=4 else (1+variable(4))*F(1,2) for i in range(6)]).terms
    cache={};leaves=[];failed=[];attempts=[]
    def check(vv):
        key=tuple(vv)
        if key in cache:return cache[key]
        trans,scale=affine_integer(poly,vv,7);coeff,extra=bernstein(trans,7,(4,0))
        result={'negative':sum(v<0 for v in coeff.values()),'positive':sum(v>0 for v in coeff.values())}
        cache[key]=result;return result
    for parent in data['simplices']:
        vv=[data['vertices'][i] for i in parent];test=check(vv)
        if not test['negative']:leaves.append({'parent':parent,'vertices':vv,'result':test});continue
        found=False
        for i,j in combinations(range(5),2):
            midpoint=tuple((x+y)/2 for x,y in zip(vv[i],vv[j]));children=[]
            for replaced in (i,j):
                child=list(vv);child[replaced]=midpoint;children.append({'vertices':child,'result':check(child)})
            success=all(not c['result']['negative'] for c in children)
            attempts.append({'parent':parent,'edge':[i,j],'success':success,'children':children})
            if success:
                leaves.extend({'parent':parent,'edge':[i,j],**c} for c in children);found=True;break
        if not found:failed.append({'parent':parent,'vertices':vv,'result':test})
        print(parent,found,flush=True)
    out={'status':'EXACT_SIGN_DIAGNOSTIC_NEEDS_BOUNDARY_AND_COVERAGE_AUDIT','index':196,'sign':-1,'lower':'1/2','degree':7,'contrast_degree':4,
         'leaves':leaves,'unresolved':failed,'attempts':attempts,'elapsed_seconds':time.monotonic()-start}
    (HERE/'subdivision.json').write_text(json.dumps(out,indent=2,default=str)+'\n')
    print(json.dumps({'leaves':len(leaves),'unresolved':len(failed),'elapsed_seconds':out['elapsed_seconds']}),flush=True)
if __name__=='__main__':main()
