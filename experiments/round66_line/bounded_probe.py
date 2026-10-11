"""Exact diagnostic with the necessary CO bound 1/2 <= t <= 2a."""
from fractions import Fraction as F
from pathlib import Path
import argparse,json,signal,time
from experiments.round62_pure_cube.universal_polynomial import variable,Poly
from experiments.round62_pure_cube.probe_universal import affine_integer,bernstein
from experiments.round64_double.strict_probe import faces
from .model import moments
from .mass import numerator
from .domain import domain
from .probe import local_separator
HERE=Path(__file__).resolve().parent

def clip_separator(values,bound=F(10**6)):
 """Bounded rational discovery in (c,d), d<=0; failure is not a theorem."""
 polygon=[(-bound,-bound),(bound,-bound),(bound,F(0)),(-bound,F(0))]
 keys=sorted(set().union(*(v.keys()for v in values)))
 for key in keys:
  a,b,n=(v.get(key,F(0))for v in values)
  if not b and not n:
   if a<0:return {'feasible':False,'reason':'negative_constant_coefficient'}
   continue
  out=[]
  for left,right in zip(polygon,polygon[1:]+polygon[:1]):
   fl=a+b*left[0]+n*left[1];fr=a+b*right[0]+n*right[1]
   if fl>=0:out.append(left)
   if (fl<0 and fr>0)or(fl>0 and fr<0):
    ratio=fl/(fl-fr);out.append(tuple(x+ratio*(y-x)for x,y in zip(left,right)))
  polygon=list(dict.fromkeys(out))
  if not polygon:return {'feasible':False,'reason':'empty_bounded_multiplier_polygon','bound':bound}
 c,d=(sum(p[i]for p in polygon)/len(polygon)for i in range(2))
 assert d<=0 and all(values[0].get(k,F(0))+c*values[1].get(k,F(0))+d*values[2].get(k,F(0))>=0 for k in keys)
 return {'feasible':True,'c':c,'d':d,'polygon_vertices':len(polygon),'bound':bound}

def main():
 signal.alarm(540);start=time.monotonic();ap=argparse.ArgumentParser();ap.add_argument('--index',type=int,required=True);ap.add_argument('--sign',type=int,choices=(-1,1),required=True);ap.add_argument('--mass',action='store_true');args=ap.parse_args()
 index,sign=args.index,args.sign;data=domain(index,sign,0,0,-1);mm=moments(index,sign,0,0,-1)
 a,v=variable(4),variable(5);tsub=[variable(i)if i!=5 else F(1,2)+(2*a-F(1,2))*v for i in range(6)];asub=[variable(i)if i!=4 else(1+a)*F(1,2)for i in range(6)]
 source=[mm['Ga'],mm['Gt']]+([numerator(index,sign)]if args.mass else[])
 polys=[P.substitute(tsub).substitute(asub).terms for P in source]
 degree=max(sum(k[:4])for P in polys for k in P);adegree=max(k[4]for P in polys for k in P);vdegree=max(k[5]for P in polys for k in P)
 rows=[];path=HERE/f'bounded{index}_{sign}_{"mass"if args.mass else"gradient"}.json'
 for simplex in data['simplices']:
  vv=[data['vertices'][i]for i in simplex];vv+=[vv[0]]*(5-len(vv));values=[]
  for P in polys:
   transformed,scale=affine_integer(P,vv,degree);co,extra=bernstein(transformed,degree,(adegree,vdegree));values.append({k:F(c,scale*extra)for k,c in co.items()})
  result=clip_separator(values)if args.mass else local_separator(*values)
  if result['feasible']:
   c,d=result['c'],result.get('d',F(0));combined={k:values[0].get(k,F(0))+c*values[1].get(k,F(0))+(d*values[2].get(k,F(0))if args.mass else 0)for k in set().union(*(v.keys()for v in values))}
   zz=[];bb=[]
   for endpoint in (0,vdegree):
    zero,bad=faces({k:c for k,c in combined.items()if k[5]==endpoint},vv,degree);zz.append(zero);bb.append(bad)
   result.update(zero_faces=zz,bad_faces=bb);result['feasible']=not any(bb)
  rows.append({'simplex':simplex,**result})
  out={'status':'EXACT_BOUNDED_T_DIAGNOSTIC_ONLY','index':index,'sign':sign,'mass_multiplier':args.mass,'domain':data,'degree':degree,'a_degree':adegree,'v_degree':vdegree,'cells':len(data['simplices']),'completed':len(rows),'passed':sum(r['feasible']for r in rows),'rows':rows,'elapsed_seconds':time.monotonic()-start}
  path.write_text(json.dumps(out,indent=2,default=str)+'\n')
 print(index,sign,'mass',args.mass,'cells',len(rows),'passed',sum(r['feasible']for r in rows),flush=True)
if __name__=='__main__':main()
