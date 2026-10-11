"""Exact separator diagnostic on r>=4; excludes no other profiles by itself."""
from fractions import Fraction as F
from pathlib import Path
import json,signal,time
from .cut_domain import domain
from .strong_st import polynomial
from .probe import separator
from .probe_st import faces
from experiments.round62_pure_cube.probe_universal import affine_integer,bernstein
HERE=Path(__file__).resolve().parent


def main():
    signal.alarm(540);start=time.monotonic();data=domain();A=polynomial(78,-1,'Ga');B=A-polynomial(78,-1,'G');rows=[]
    for simplex in data['simplices']:
        vv=[data['vertices'][i] for i in simplex];values=[]
        for poly in (A.terms,B.terms):
            trans,scale=affine_integer(poly,vv,10);vals,extra=bernstein(trans,10,(3,3));values.append({k:F(v,scale*extra) for k,v in vals.items()})
        result=separator(*values)
        if result['feasible']:
            c=result['c'];left,right=values;combined={k:left.get(k,F(0))+c*right.get(k,F(0)) for k in left.keys()|right.keys()}
            zero,bad=faces(combined,10,vv);result.update(zero_faces=zero,bad_zero_faces=bad)
        rows.append({'simplex':simplex,**result});print(simplex,result['feasible'],flush=True)
    out={'status':'EXACT_DIAGNOSTIC','domain':data,'rows':rows,'elapsed_seconds':time.monotonic()-start}
    (HERE/'cut_diagnostic.json').write_text(json.dumps(out,indent=2,default=str)+'\n')
    print(json.dumps({'simplices':len(rows),'separated':sum(r['feasible'] for r in rows)}),flush=True)
if __name__=='__main__':main()
