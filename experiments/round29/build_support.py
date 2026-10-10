"""Exact support reduction preserving marginals and the inverse-energy potential."""
from pathlib import Path
from fractions import Fraction as F
import json,sys,signal
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))
from experiments.round28.build_orbits import build_case
from experiments.round21_escape.search import LinearProgram,rref

def solve(A,b):
 rows,rhs,piv=rref(A,b);x=[F(0)]*len(A[0])
 for row,v,i in zip(rows,rhs,piv):x[i]=v
 return x

def case(parameters,kind):
 m,T,r,q=parameters;doc=build_case(m,T,r,q);sizes=doc['category_sizes'];groups=doc['groups'];active=[4*g+i for g in range(2)for i in range(4)if groups[g]*sizes[g][i]];v=len(active);g=sum(t>0 for t in groups)
 K=[groups[i//4]*sizes[i//4][i%4]for i in active];delta=[doc['charges'][i%4]for i in active];orb=[];source=[];marg=[];rhs=[]
 for layer in doc['layers']:
  for o in layer['orbits']:orb.append(dict(layer=layer['layer'],counts=[o['counts'][i]for i in active]));source.append(o['uniform_mass'])
 for layer in doc['layers']:
  for i,a in enumerate(active):marg.append([F(o['counts'][i])if o['layer']==layer['layer']else F(0)for o in orb]);rhs.append(layer['margins'][a])
 if kind=='scalar_optimal':
  ids=[i for i,o in enumerate(orb)if sum(c*d for c,d in zip(o['counts'],delta))==0];lp=LinearProgram([[row[i]for i in ids]for row in marg],rhs);points=[]
  for z in range(min(32,len(ids))):
   cost=[int(i==z)for i in range(len(ids))];point,_,_=lp.maximize(cost);points.append(point)
  source=[F(0)]*len(orb)
  for a,i in enumerate(ids):source[i]=sum(p[a]for p in points)/len(points)
 counts=[o['counts']for o in orb];matrix=[[F(T*K[i]if i==j else 0)-sum(w*c[i]*c[j]for w,c in zip(source,counts))for j in range(v)]for i in range(v)]
 gauges=[[F(sizes[a//4][a%4])if a//4==z else F(0)for a in active]for z in range(2)if groups[z]]
 potential=solve(matrix+gauges,[n*d for n,d in zip(K,delta)]+[F(0)]*len(gauges));E=sum(n*d*x for n,d,x in zip(K,delta,potential));N=sum(n*d*d for n,d in zip(K,delta))
 if kind=='scalar_optimal':assert E==N/T
 forced=[[F(c[i])*sum(a*x for a,x in zip(c,potential))for c in counts]for i in range(v)];force_rhs=[n*(T*x-d)for n,x,d in zip(K,potential,delta)];A=marg+forced;b=rhs+force_rhs
 rows,_,_=rref(A,b);rank=len(rows);assert rank<=len(doc['layers'])*(v-g)+(v-g-1)<=17
 weights=source[:];steps=[]
 while True:
  ids=[i for i,w in enumerate(weights)if w];sub=[[row[i]for i in ids]for row in A];red,_,piv=rref(sub,[F(0)]*len(sub));free=next((j for j in range(len(ids))if j not in piv),None)
  if free is None:break
  direction=[F(0)]*len(ids);direction[free]=1
  for row,j in zip(red,piv):direction[j]=-row[free]
  assert min(direction)<0<max(direction);theta=min(weights[i]/x for i,x in zip(ids,direction)if x>0);steps.append(dict(direction=[[i,x]for i,x in zip(ids,direction)if x],theta=theta))
  for i,x in zip(ids,direction):weights[i]-=theta*x
  assert min(weights)>=0
 optimal_face_rank=None
 if kind=='scalar_optimal':
  tight=[z for z,c in enumerate(counts)if sum(a*x for a,x in zip(c,potential))==0]
  optimal_face_rank=len(rref([[row[z]for z in tight]for row in A],[F(0)]*len(A))[0]);assert optimal_face_rank<=16
 return dict(parameters=parameters,kind=kind,optimal_face_rank=optimal_face_rank,active_categories=active,orbits=orb,source_weights=source,potential=potential,energy=E,norm=N,steps=steps,final_weights=weights,rank=rank,potential_dimension=v-g-1,margin_ranks=[len(rref([[F(o['counts'][i])for o in orb if o['layer']==layer['layer']]for i in range(v)],[F(0)]*v)[0])for layer in doc['layers']],support_bound=len(doc['layers'])*(v-g)+(v-g-1))
def build():return dict(schema='finite-causal/constant-support-v1',cases=[case(p,k)for p,k in [([9,3,4,6],'uniform_energy'),([13,5,5,1],'uniform_energy'),([8,4,3,9],'scalar_optimal'),([8,8,3,20],'scalar_optimal')]])
if __name__=='__main__':signal.alarm(470);Path(sys.argv[1]).write_text(json.dumps(build(),default=str,indent=2,sort_keys=True)+'\n')
