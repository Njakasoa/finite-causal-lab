"""Exact sign-multiplier discovery with angular/radial and all mass signs."""
from fractions import Fraction as F
from pathlib import Path
import argparse,json,signal,time
from experiments.round62_pure_cube.probe_universal import affine_integer,bernstein
from experiments.round64_double.strict_probe import faces
from experiments.round66_line.domain import domain
from experiments.round40_central.rational_lp import feasible
from experiments.round67_review.full_stationarity import mass_polynomials
from .transform import clear_co
HERE=Path(__file__).resolve().parent

def discover(values,orientation):
 keys=sorted(set().union(*(row.keys()for row in values)))
 constraints=[]
 for key in keys:
  a,b=(values[i].get(key,F(0))for i in range(2));nn=[row.get(key,F(0))for row in values[2:]]
  row=(-b,b,*nn);constant=orientation*a
  if not any(row):
   if constant<0:return {'feasible':False,'reason':'negative_constant_coefficient'},None
   continue
  constraints.append((row,constant))
 # Homogeneous positive scalings of a coefficient inequality are redundant.
 unique={}
 for row,constant in constraints:
  scale=abs(next(v for v in row if v));normalized=tuple(v/scale for v in row)
  value=constant/scale
  if normalized not in unique or value<unique[normalized]:unique[normalized]=value
 constraints=list(unique.items());selected=set();x=[F(0)]*(len(values))
 for iteration in range(100):
  violated=[(sum(a*b for a,b in zip(row,x))-constant,i)for i,(row,constant)in enumerate(constraints)]
  violated=sorted((value,i)for value,i in violated if value>0)
  if not violated:
   c=x[0]-x[1];dd=x[2:]
   combined={key:orientation*values[0].get(key,F(0))+c*values[1].get(key,F(0))-sum(d*row.get(key,F(0))for d,row in zip(dd,values[2:]))for key in keys}
   assert all(v>=0 for v in combined.values())
   return {'feasible':True,'orientation':orientation,'c':c,'d':dd,'iterations':iteration,'constraints':len(selected),'unique_constraints':len(constraints),'positive_coefficients':sum(v>0 for v in combined.values())},combined
  selected.update(i for _,i in violated[-20:]);ordered=sorted(selected)
  x=feasible([constraints[i][0]for i in ordered],[constraints[i][1]for i in ordered])
  if x is None:return {'feasible':False,'reason':'infeasible_constant_multiplier_ansatz','orientation':orientation,'iterations':iteration+1,'constraints':len(selected),'unique_constraints':len(constraints)},None
 return {'feasible':False,'reason':'constraint_generation_bound','orientation':orientation,'constraints':len(selected)},None

def main():
 signal.alarm(540);started=time.monotonic();ap=argparse.ArgumentParser();ap.add_argument('--index',type=int,choices=(56,57),required=True);ap.add_argument('--sign',type=int,choices=(-1,1),required=True);ap.add_argument('--cell',type=int);args=ap.parse_args();assert(args.index,args.sign)!=(57,-1)
 data=domain(args.index,args.sign,0,0,-1);mm=mass_polynomials(args.index,args.sign)
 inequalities=[row['reduced_numerator']for row in mm['mass_numerators']]+[mm['r_w'],mm['scale_bounds']['X'],mm['scale_bounds']['w']]
 names=[f"mass{row['layer']}:{row['kind']}{row['cell']}"for row in mm['mass_numerators']]+['r_w','X<=1/2','w<=1/2']
 source=[mm['angular'],mm['radial']]+inequalities
 assert all(k[5]<=1 for P in source for k in P.terms)
 polys=[clear_co(P,1).terms for P in source];degree=max(sum(k[:4])for P in polys for k in P);adegree=max(k[4]for P in polys for k in P);vdegree=1
 path=HERE/f'allmass{args.index}_{args.sign}{"_cell"+str(args.cell)if args.cell is not None else""}.json'
 rows=[]
 for number,simplex in enumerate(data['simplices']):
  if args.cell is not None and number!=args.cell:continue
  vertices=[data['vertices'][i]for i in simplex];vertices+=[vertices[0]]*(5-len(vertices));values=[]
  for P in polys:
   transformed,scale=affine_integer(P,vertices,degree);co,extra=bernstein(transformed,degree,(adegree,vdegree));values.append({k:F(value,scale*extra)for k,value in co.items()})
  attempts=[]
  for orientation in(1,-1):
   result,combined=discover(values,orientation)
   if result['feasible']:
    zz=[];bb=[]
    for endpoint in(0,1):
     zero,bad=faces({k:v for k,v in combined.items()if k[5]==endpoint},vertices,degree);zz.append(zero);bb.append(bad)
    result.update(zero_faces=zz,bad_faces=bb);result['feasible']=not any(bb)
   attempts.append(result)
   if result['feasible']:break
  row={'number':number,'simplex':simplex,'feasible':any(a['feasible']for a in attempts),'attempts':attempts};rows.append(row)
  out={'status':'EXACT_ALL_MASS_CONSTANT_MULTIPLIER_DIAGNOSTIC_ONLY','index':args.index,'sign':args.sign,
       'equations':['angular','radial'],'nonnegative_polynomials':names,'co_interval_exact':True,
       'profile_degree':degree,'a_degree':adegree,'v_degree':vdegree,'domain':data,
       'cells':len(data['simplices']),'completed':len(rows),'passed':sum(r['feasible']for r in rows),'rows':rows,'elapsed_seconds':time.monotonic()-started}
  path.write_text(json.dumps(out,indent=2,default=str)+'\n');print(args.index,args.sign,number,'passed',row['feasible'],'total',sum(r['feasible']for r in rows),'/',len(rows),flush=True)
if __name__=='__main__':main()
