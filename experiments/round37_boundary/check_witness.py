"""Independent full-category primal/dual saddle check, standard rationals only."""
from fractions import Fraction as F
from pathlib import Path
from itertools import product
from copy import deepcopy
import json,sys,signal

def exact(v):
 if isinstance(v,dict):return all(exact(x)for x in v.values())
 if isinstance(v,list):return all(exact(x)for x in v)
 return not isinstance(v,float)
def all_cells(layer):
 result=[]
 def add(As,S):
  counts=[0]*8
  for j in As:counts[j]+=1
  counts[4+S]+=1;result.append(counts)
 for I,J,K in product(range(2),repeat=3):add([I,2+J],K if layer==1 else 2+K)
 for n,L in product(range(3),range(2)):
  add(([1]*n+[0]*(2-n))if layer==1 else([3]*n+[2]*(2-n)),2+L if layer==1 else L)
 return result

def check(doc):
 assert exact(doc)
 assert doc['schema']=='finite-causal/rare-boundary-witness/v1'
 assert doc['scope']=='finite controls with one absent singleton category; universal boundary proof separate'
 assert len(doc['cases'])==3
 energies=[];slacks=0;stationarity=0;support=0;collapsed=0
 expected=[[3,4,1,1,1],[5,3,1,1,-1],[3,4,2,3,-1]]
 for case,parameters in zip(doc['cases'],expected):
  assert case['parameters']==parameters
  l,r,a,b,s=map(F,parameters);m=l+r;c=2*l-r;h=2*r-l
  f=(3*a-s)/(3*l);g=(3*b+s)/(3*r)
  pop=[2*(l-a),2*a,2*(r-b),2*b,l-a+s,a-s,r-b-s,b+s]
  assert min(pop)==0 and sum(n==0 for n in pop)==1 and pop==list(map(F,case['populations']))
  p=list(map(F,case['potential']));assert len(p)==8
  assert sum(pop[i]*p[i]for i in range(4))==sum(pop[i]*p[i]for i in range(4,8))==0
  if case['regime']=='rare':
   assert 2*f+g<=1 and f+2*g<=1
   assert all(p[i+1]-p[i]>=F(1,4)for i in (0,2,4,6)if pop[i]>0 and pop[i+1]>0)
   assert p[0]+p[2]+p[4]==2*p[0]+p[6]
   al,ro,als,rhs=a/l,b/r,(a-s)/l,(b+s)/r
   L1,U1=max(F(0),4*al+rhs-1),min(4*al,2-2*ro-2*als)
   L2,U2=max(F(0),4*ro+als-1),min(4*ro,2-2*al-2*rhs)
   assert case['intervals']==[[str(L1),str(U1)],[str(L2),str(U2)]]
   assert L1<=F(case['tau'])<=U1 and L2<=F(case['tau_prime'])<=U2
   theta=F(case['theta']);assert 0<=theta<=1
   assert F(case['tau'])==(1-theta)*U1+theta*L1
   assert F(case['tau_prime'])==(1-theta)*L2+theta*U2
   low,high=map(F,case['residuals']);assert low<=0<=high and (1-theta)*low+theta*high==0
   if high==low:collapsed+=1;assert low==0 and theta==0
  else:
   assert case['regime']=='dense'and 2*f+g>=2 and f+2*g>=2
  cells=[]
  for row in case['cells']:
   layer=row['layer'];co=row['counts'];w=F(row['weight'])
   assert layer in (1,2)and co in all_cells(layer)and w>=0
   assert (layer,co)not in [(i,j)for i,j,k in cells]
   cells.append((layer,co,w))
  assert len(cells)==14
  for layer in (1,2):
   first=[pop[i]*(2*c/(3*l)if i in (0,1,4,5)else c/(3*r))for i in range(8)]
   target=first if layer==1 else[pop[i]-first[i]for i in range(8)]
   assert [sum(w*co[i]for j,co,w in cells if j==layer)for i in range(8)]==target
   dual=list(map(F,case['duals'][layer-1]));assert len(dual)==8
   for co in all_cells(layer):
    if any(co[i]and not pop[i]for i in range(8)):continue
    slack=sum(co[i]*p[i]for i in range(8))**2-sum(co[i]*dual[i]for i in range(8));assert slack>=0;slacks+=1
   for j,co,w in cells:
    if j==layer and w>0:
     assert sum(co[i]*p[i]for i in range(8))**2==sum(co[i]*dual[i]for i in range(8));support+=1
  delta=[-f,1-f,-g,1-g,-f,1-f,-g,1-g]
  for i in range(8):
   if not pop[i]:continue
   Lp=3*p[i]-sum(w*co[i]*sum(co[j]*p[j]for j in range(8))for layer,co,w in cells)/pop[i]
   assert Lp==delta[i];stationarity+=1
  energy=sum(pop[i]*delta[i]*p[i]for i in range(8));assert energy==F(case['energy']);energies.append(str(energy))
  if 'energy_formula'in case:assert energy==F(case['energy_formula'])
 return dict(status='PASS',cases=3,energies=energies,full_stationarity=stationarity,transport_inequalities=slacks,positive_support_equalities=support,collapsed_rectangle_controls=collapsed)
if __name__=='__main__':
 signal.alarm(470);doc=json.loads(Path(sys.argv[1]).read_text());result=check(doc);mut=[]
 for name,fn in [('schema',lambda d:d.__setitem__('schema','wrong')),('scope',lambda d:d.__setitem__('scope','all T3 solved')),('float',lambda d:d.__setitem__('extra',0.1)),('parameter',lambda d:d['cases'][0]['parameters'].__setitem__(2,4)),('potential',lambda d:d['cases'][0]['potential'].__setitem__(0,'0')),('mass',lambda d:d['cases'][0]['cells'][0].__setitem__('weight','-1')),('population',lambda d:d['cases'][0]['populations'].__setitem__(0,'1')),('energy',lambda d:d['cases'][0].__setitem__('energy','3')),('dual',lambda d:d['cases'][0]['duals'][0].__setitem__(0,'100')),('theta',lambda d:d['cases'][0].__setitem__('theta','-1')),('interval',lambda d:d['cases'][0]['intervals'][0].__setitem__(0,'4')),('dense',lambda d:d['cases'][2].__setitem__('regime','rare')),('duplicate',lambda d:d['cases'][0]['cells'].__setitem__(1,deepcopy(d['cases'][0]['cells'][0])))]:
  bad=deepcopy(doc);fn(bad)
  try:check(bad)
  except (AssertionError,ValueError,KeyError,TypeError,IndexError):mut.append(name)
  else:raise AssertionError('accepted mutation '+name)
 result['mutations_rejected']=mut;print(json.dumps(result,indent=2,sort_keys=True))
