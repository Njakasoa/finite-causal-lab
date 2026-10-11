"""Exact Bernstein attempt for NU-NX; failures do not imply saddles."""
from pathlib import Path
from fractions import Fraction as F
from math import lcm,comb
import json,signal,sys,time
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT/'experiments/round39_central'))
from polynomial_exact import plus,times,scaled,divide_linear,constant
from bernstein_exact import affine_integer,integer_to_bernstein,integer_from_bernstein

def unpack(d):
 if d.get('zero'):return {}
 p={tuple(k+m for k,m in zip(row['exponents'],d['monomial'])):F(row['coefficient']) for row in d['terms']}
 for _ in d['linear_factors']:p=times(p,{(0,0,1,0,0):F(1),(0,0,0,1,0):F(1)})
 return p

def main():
 signal.alarm(550);start=time.monotonic();models=json.loads((ROOT/'experiments/round40/extreme_models.json').read_text())['records'];domains=json.loads((ROOT/'experiments/round40/extreme_domains.json').read_text())['domains'];records=[]
 for m in models:
  d=next(d for d in domains if (d['event'],d['s'])==(m['event'],m['s']));K=[[unpack(p) for p in row] for row in m['K']];v=[unpack(p) for p in m['d']]
  gap=plus(times(plus(K[0][0],K[0][1]),v[1]),scaled(times(plus(K[1][1],K[0][1]),v[0]),-1));factors=0
  while True:
   q,r=divide_linear(gap,2,3)
   if r:break
   gap=q;factors+=1
  degree=max(sum(k[:4]) for k in gap);ldegree=max(k[4] for k in gap);den=lcm(*(x.denominator for x in gap.values()));charts=[]
  for i,simplex in enumerate(d['simplices']):
   vertices=[tuple(map(F,d['vertices'][j])) for j in simplex]
   if len(vertices)!=5:charts.append(dict(simplex=i,status='LOWER_DIMENSION_UNRESOLVED'));continue
   power,scale=affine_integer(gap,vertices,degree,den);bern,bscale=integer_to_bernstein(power,degree,ldegree);assert integer_from_bernstein(bern,degree,ldegree)==power
   neg=[(k,v) for k,v in bern.items() if v<0];finite=[];strict=[]
   for j,vx in enumerate(vertices):
    if vx[2]+vx[3]>0:
     finite.append(j);ex=[0]*4
     if j:ex[j-1]=degree
     if any(bern.get(tuple(ex)+(k,),0)>0 for k in range(ldegree+1)):strict.append(j)
   charts.append(dict(simplex=i,status='STRICT_POSITIVE_CANDIDATE' if not neg and finite==strict else 'NOT_CERTIFIED',negative_count=len(neg),negative_examples=[dict(index=k,value=v) for k,v in neg[:4]],finite_vertices=finite,strict_vertices=strict,coefficient_count=comb(degree+4,4)*(ldegree+1)))
  record=dict(event=m['event'],s=m['s'],parameter_degree=degree,lambda_degree=ldegree,removed_p_plus_q=factors,charts=charts);records.append(record);print(m['event'],m['s'],[c['status'] for c in charts],flush=True)
 result=dict(scope='Contrast-gap sufficient certificate attempts only; no universal exclusion before independent coverage/model audit',elapsed_seconds=time.monotonic()-start,records=records)
 (ROOT/'experiments/round40/extreme_gap_attempt.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
if __name__=='__main__':main()
