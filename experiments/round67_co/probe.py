"""Exact diagnostic on the full necessary conditional t interval."""
from fractions import Fraction as F
from pathlib import Path
import argparse,json,signal,time
from experiments.round62_pure_cube.probe_universal import affine_integer,bernstein
from experiments.round64_double.strict_probe import faces
from experiments.round66_line.model import moments
from experiments.round66_line.domain import domain
from experiments.round66_line.mass import numerator
from experiments.round66_line.probe import local_separator
from experiments.round66_line.bounded_probe import clip_separator
from .transform import clear_co
HERE=Path(__file__).resolve().parent

def main():
 signal.alarm(540);started=time.monotonic();ap=argparse.ArgumentParser();ap.add_argument('--index',type=int,choices=(56,57),required=True);ap.add_argument('--sign',type=int,choices=(-1,1),required=True);ap.add_argument('--mass',action='store_true');args=ap.parse_args()
 assert(args.index,args.sign)!=(57,-1)
 mm=moments(args.index,args.sign,0,0,-1);data=domain(args.index,args.sign,0,0,-1)
 source=[mm['Ga'],mm['Gt']]+([numerator(args.index,args.sign)]if args.mass else[])
 polys=[clear_co(P).terms for P in source]
 degree=max(sum(k[:4])for P in polys for k in P);adegree=max(k[4]for P in polys for k in P);vdegree=max(k[5]for P in polys for k in P)
 path=HERE/f'co{args.index}_{args.sign}_{"mass"if args.mass else"gradient"}.json';rows=[]
 for simplex in data['simplices']:
  vertices=[data['vertices'][i]for i in simplex];vertices+=[vertices[0]]*(5-len(vertices));values=[]
  for P in polys:
   transformed,scale=affine_integer(P,vertices,degree);co,extra=bernstein(transformed,degree,(adegree,vdegree));values.append({k:F(v,scale*extra)for k,v in co.items()})
  result=clip_separator(values)if args.mass else local_separator(*values)
  if result['feasible']:
   c,d=result['c'],result.get('d',F(0));combined={k:values[0].get(k,F(0))+c*values[1].get(k,F(0))+(d*values[2].get(k,F(0))if args.mass else 0)for k in set().union(*(v.keys()for v in values))}
   zz=[];bb=[]
   for endpoint in(0,vdegree):
    zero,bad=faces({k:v for k,v in combined.items()if k[5]==endpoint},vertices,degree);zz.append(zero);bb.append(bad)
   result.update(zero_faces=zz,bad_faces=bb);result['feasible']=not any(bb)
  rows.append({'simplex':simplex,**result})
  out={'status':'EXACT_CO_INTERVAL_DIAGNOSTIC_ONLY','index':args.index,'sign':args.sign,'mass_multiplier':args.mass,
       'necessary_t_lower':'1/2','necessary_t_upper':'(2*a*(p+q)+2*q-p)/(3*q)',
       'positive_denominator_cleared':'(6*q)^2','profile_degree':degree,'a_degree':adegree,'v_degree':vdegree,
       'domain':data,'cells':len(data['simplices']),'completed':len(rows),'passed':sum(r['feasible']for r in rows),'rows':rows,'elapsed_seconds':time.monotonic()-started}
  path.write_text(json.dumps(out,indent=2,default=str)+'\n')
 print(args.index,args.sign,'mass',args.mass,'cells',len(rows),'passed',sum(r['feasible']for r in rows),flush=True)
if __name__=='__main__':main()
