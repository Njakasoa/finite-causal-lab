"""Strict Bernstein anchors at a=1/2 and all profile faces; discovery only."""
from fractions import Fraction as F
from pathlib import Path
import json,signal,time
from .domain import domain
from .model import moments
from experiments.round62_pure_cube.universal_polynomial import variable
from experiments.round62_pure_cube.probe_universal import affine_integer,bernstein
HERE=Path(__file__).resolve().parent


def faces(coeff,vertices,degree=7):
    supports={frozenset(i for i,n in enumerate((degree-sum(k[:4]),)+k[:4]) if n) for k,v in coeff.items() if v>0 and k[4]==0}
    zeros=[];bad=[]
    for mask in range(1,32):
        face=frozenset(i for i in range(5) if mask>>i&1)
        if any(s<=face for s in supports):continue
        impossible=[name for name,test in (('p',lambda v:v[2]),('q',lambda v:v[3]),('h',lambda v:2*v[2]-v[3]),('c',lambda v:2*v[3]-v[2])) if all(test(vertices[i])==0 for i in face)]
        row={'face':sorted(face),'zero_constraints':impossible};zeros.append(row)
        if not impossible:bad.append(row)
    return zeros,bad


def main():
    signal.alarm(540);start=time.monotonic();cases=[]
    for index,sign in [(116,-1),(116,1),(117,-1),(117,1),(196,1),(197,1)]:
        data=domain(index,sign);G=moments(index,sign)['G'].substitute([variable(i) if i!=4 else (1+variable(4))*F(1,2) for i in range(6)]);rows=[]
        for simplex in data['simplices']:
            vv=[data['vertices'][i] for i in simplex];affine,scale=affine_integer(G.terms,vv,7);coeff,extra=bernstein(affine,7,(4,0));assert all(v>0 for v in coeff.values())
            zeros,bad=faces(coeff,vv);rows.append({'simplex':simplex,'positive':len(coeff),'zero_faces':zeros,'bad_zero_faces':bad})
        case={'index':index,'sign':sign,'rows':rows,'unresolved_faces':sum(len(r['bad_zero_faces']) for r in rows)};cases.append(case)
        print(index,sign,len(rows),case['unresolved_faces'],flush=True)
    out={'status':'EXACT_STRICTNESS_DIAGNOSTIC','cases':cases,'elapsed_seconds':time.monotonic()-start}
    (HERE/'strict_diagnostic.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()
