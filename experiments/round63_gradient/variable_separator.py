"""Constant local coefficients for Ga+c*bGb after the stronger ST bound."""
from fractions import Fraction as F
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
    A=polynomial(78,-1,'Ga');B=A-polynomial(78,-1,'G');degree=max(sum(k[:4]) for p in (A,B) for k in p.terms);rows=[]
    for simplex in data['simplices']:
        vv=[data['vertices'][i] for i in simplex];polys=[]
        for poly in (A,B):
            trans,scale=affine_integer(poly.terms,vv,degree);vals,extra=bernstein(trans,degree,(3,3));polys.append({k:F(v,scale*extra) for k,v in vals.items()})
        result=separator(*polys)
        if result['feasible']:
            left,right=polys;c=result['c'];vals={k:left.get(k,F(0))+c*right.get(k,F(0)) for k in left.keys()|right.keys()}
            null,bad=faces(vals,degree,vv);result.update(zero_faces=null,bad_zero_faces=bad)
        rows.append({'simplex':simplex,**result});print(simplex,result.get('feasible'),str(result.get('lower')),str(result.get('upper')),flush=True)
    out={'status':'EXACT_VARIABLE_SEPARATOR_DIAGNOSTIC','rows':rows,'elapsed_seconds':time.monotonic()-start}
    (HERE/'variable_separator.json').write_text(json.dumps(out,indent=2,default=str)+'\n')
if __name__=='__main__':main()
