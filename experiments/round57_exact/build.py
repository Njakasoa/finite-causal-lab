"""Construct a rational scalar optimum from floating support hints; exact audit follows."""
from fractions import Fraction as F
from pathlib import Path
import json,time,signal
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent

def rref(a):
 a=[list(map(F,row)) for row in a];piv=[]
 for j in range(len(a[0])-1):
  p=next((i for i in range(len(piv),len(a)) if a[i][j]),None)
  if p is None:continue
  k=len(piv);a[k],a[p]=a[p],a[k];z=a[k][j];a[k]=[v/z for v in a[k]]
  for i in range(len(a)):
   if i!=k:
    z=a[i][j];a[i]=[v-z*w for v,w in zip(a[i],a[k])]
  piv.append(j)
 return a,piv

def main():
 signal.alarm(540);start=time.monotonic();data=json.loads((ROOT/'experiments/round57_search/result.json').read_text())
 n=[1,3,2,3,2,2,1,4];K=[2*v for v in n];delta=[F(-5,8),F(3,8),F(-7,10),F(3,10)]*2;scale=F(2120,7949);h=[scale*x for x in delta]
 chosen=[e for e in data['positive_orbits'] if sum(e['column'][i] for i in(1,3,5,7)) in(2,3) and e['weight']>1e-6]
 cols=[e['column'] for e in chosen];layers=[e['layer'] for e in chosen];N=len(cols)
 marg2=[F(7*n[i],4 if i%4<2 else 5) for i in range(8)]
 A=[];b=[]
 for layer in(2,3):
  for i in range(8):
   A.append([c[i] if lay==layer else 0 for c,lay in zip(cols,layers)]);b.append(marg2[i] if layer==2 else K[i]-marg2[i])
 for i in range(8):
  A.append([c[i]*sum(c[j]*h[j] for j in range(8)) for c in cols]);b.append(K[i]*(4*h[i]-delta[i]))
 reduced,piv=rref([row+[rhs] for row,rhs in zip(A,b)]);assert all(not any(row[:N]) and row[N]==0 for row in reduced[len(piv):])
 free=[j for j in range(N) if j not in piv];weights=[F(0)]*N
 for j in free:weights[j]=F(str(chosen[j]['weight'])).limit_denominator(10000)
 for i,j in enumerate(piv):weights[j]=reduced[i][-1]-sum(reduced[i][k]*weights[k] for k in free)
 assert min(weights)>0,[(i,str(w)) for i,w in enumerate(weights) if w<=0]
 assert all(sum(x*y for x,y in zip(row,weights))==rhs for row,rhs in zip(A,b))
 # Exact Caratheodory-style elimination while preserving every stationarity row.
 eliminations=0
 while True:
  live=[i for i,w in enumerate(weights) if w>0]
  rr,pp=rref([[row[i] for i in live]+[F(0)] for row in A])
  ff=next((i for i in range(len(live)) if i not in pp),None)
  if ff is None:break
  d=[F(0)]*len(live);d[ff]=1
  for i,j in enumerate(pp):d[j]=-rr[i][ff]
  step=min(weights[j]/v for j,v in zip(live,d) if v>0)
  for j,v in zip(live,d):weights[j]-=step*v
  assert min(weights)>=0;eliminations+=1
 assert all(sum(x*y for x,y in zip(row,weights))==rhs for row,rhs in zip(A,b))
 energy=sum(K[i]*delta[i]*h[i] for i in range(8));assert energy==F(16854,7949)
 duals={}
 for layer in(2,3):
  mu=(4-layer)*F(5,8)+layer*F(7,10)
  duals[str(layer)]=[str(scale*scale*((5-2*mu)*(i%4 in(1,3))+(mu*mu-6)/4)) for i in range(8)]
 out=dict(status='EXACT_CONSTRUCTION_REQUIRES_INDEPENDENT_CHECK',profile=dict(m=9,T=4,r=5,q_residue=6,q_period=40,populations=n),potential=list(map(str,h)),scale=str(scale),energy=str(energy),duals=duals,positive_orbits=[dict(layer=lay,column=c,weight=str(w)) for lay,c,w in zip(layers,cols,weights) if w>0],initial_support=N,constraint_rank=len(piv),eliminations=eliminations,elapsed_seconds=time.monotonic()-start)
 (HERE/'certificate.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items() if k not in('positive_orbits','duals')}))
if __name__=='__main__':main()
