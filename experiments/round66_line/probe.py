"""Exact necessary-gradient signs on unbounded t intervals; diagnostic."""
from fractions import Fraction as F
from pathlib import Path
import argparse,json,signal,time
from experiments.round62_pure_cube.universal_polynomial import variable,Poly
from experiments.round62_pure_cube.probe_universal import affine_integer,bernstein
from experiments.round63_gradient.probe import separator
from experiments.round64_double.strict_probe import faces
from .model import moments
from .domain import domain
HERE=Path(__file__).resolve().parent

def local_separator(left,right):
 if not left and not right:
  return {'feasible':True,'lower':None,'upper':None,'c':F(0),'positive':0,'zero':0,'identically_zero':True}
 return separator(left,right)

def main():
 signal.alarm(540);start=time.monotonic();cases=[]
 ap=argparse.ArgumentParser();ap.add_argument('--index',type=int);ap.add_argument('--output',type=Path,default=HERE/'initial.json');args=ap.parse_args()
 for index,eh,lh in [(56,0,0),(57,0,0),(166,1,1),(194,1,0),(195,1,0)]:
  if args.index is not None and index!=args.index:continue
  for sign in (-1,1):
   order=1 if index in (194,195)else-1;data=domain(index,sign,eh,lh,order)
   mm=moments(index,sign,eh,lh,order);a,v=variable(4),variable(5)
   lower=1+a-a*a if index in (194,195)else Poly(F(1,2))
   tsub=[variable(i) if i!=5 else lower+v for i in range(6)]
   asub=[variable(i)if i!=4 else (1+a)*F(1,2)for i in range(6)]
   polys=[mm[key].substitute(tsub).substitute(asub).terms for key in ('Ga','Gt')];degree=max(sum(k[:4])for P in polys for k in P);adegree=max(k[4]for P in polys for k in P)
   rows=[]
   for simplex in data['simplices']:
    vv=[data['vertices'][i]for i in simplex];vv+=[vv[0]]*(5-len(vv));values=[]
    for P in polys:
     value={}
     for power in range(max(k[5]for k in P)+1):
      group={k[:5]+(0,):c for k,c in P.items()if k[5]==power}
      if not group:continue
      transformed,scale=affine_integer(group,vv,degree);co,extra=bernstein(transformed,degree,(adegree,0))
      value.update({k[:5]+(power,):F(c,scale*extra)for k,c in co.items()})
     values.append(value)
    result=local_separator(*values)
    if result['feasible']:
     c=result['c'];combined={k:values[0].get(k,F(0))+c*values[1].get(k,F(0))for k in values[0].keys()|values[1].keys()}
     constant={k:c for k,c in combined.items()if k[5]==0};zero,bad=faces(constant,vv,degree);result.update(zero_faces=zero,bad_faces=bad);result['feasible']=not bad
    rows.append({'simplex':simplex,**result})
   case={'index':index,'sign':sign,'hard':[eh,lh],'order':order,'domain':data,'degree':degree,'a_degree':adegree,'cells':len(rows),'passed':sum(r['feasible']for r in rows),'rows':rows};cases.append(case);print(index,sign,'dim',data['dimension'],'cells',len(rows),'passed',case['passed'],flush=True)
   out={'status':'EXACT_UNBOUNDED_T_SEPARATOR_DIAGNOSTIC','cases':cases,'elapsed_seconds':time.monotonic()-start};args.output.write_text(json.dumps(out,indent=2,default=str)+'\n')
if __name__=='__main__':main()
