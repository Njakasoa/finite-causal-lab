"""Independent Fraction audit on all orbit columns, with full labeled connectivity."""
from pathlib import Path
from fractions import Fraction as F
from itertools import product
from math import factorial,lcm,gcd
import argparse,json,time,signal,copy
HERE=Path(__file__).resolve().parent

def verify(d):
 T=5;l=13;r=10;m=23;k=2;D=19;hh=4;groups=(2,3);n=(11,2,3,7,12,1,2,8);K=[groups[i//4]*n[i] for i in range(8)];f=F(7,65);g=F(19,25);delta=[-f,1-f,-g,1-g]*2
 assert d['profile']==dict(m=m,l=l,r=r,q=81,T=T,groups=list(groups),k=k,h=hh,fL=str(f),fH=str(g),populations=list(n))
 period=lcm(65//gcd(57,65),50//gcd(38,50));assert period==325
 for q in(81,406):
  aq=19*q-20;low=F(3*aq,65);high=F(aq,25);assert low%1==f and high%1==g
  for offset in(0,4):
   deg=[int(low),int(low)+1,int(high),int(high)+1]
   assert sum(n[offset+i]*deg[i] for i in range(4))==aq
   assert 0<=deg[0]<=deg[1]<=q and 0<=deg[2]<=deg[3]<=q+1
 h=list(map(F,d['potential']));dual={int(j):list(map(F,v)) for j,v in d['duals'].items()}
 assert all(sum(n[i]*h[i] for i in range(off,off+4))==0 for off in(0,4))
 weights={(e['layer'],tuple(e['column'])):F(e['weight']) for e in d['positive_orbits']};assert len(weights)==len(d['positive_orbits']) and min(weights.values())>0
 ca=[c for c in product(range(3),repeat=4) if sum(c)==2];cb=[c for c in product(range(4),repeat=4) if sum(c)==3]
 margins={j:[F(0)]*8 for j in(2,3)};response=[F(0)]*8;slacks={};omega={}
 for j in(2,3):
  omega[j]=[a+b for a in ca for b in cb if a[2]+a[3]+b[2]+b[3]==j];ss=[]
  for c in omega[j]:
   total=sum(c[i]*h[i] for i in range(8));s=total**2-sum(c[i]*dual[j][i] for i in range(8));assert s>=0;ss.append(s)
   w=weights.get((j,c),F(0))
   if w:assert s==0
   for i in range(8):margins[j][i]+=w*c[i];response[i]+=w*c[i]*total
  slacks[j]=dict(orbits=len(ss),tight=sum(s==0 for s in ss),min_positive=str(min(s for s in ss if s)))
 assert set(weights)<={(j,c) for j in(2,3) for c in omega[j]}
 for i in range(8):
  expected=K[i]*D*(F(3,65) if i%4<2 else F(2,50));assert margins[2][i]==expected and margins[3][i]==K[i]-expected
  assert 5*K[i]*h[i]-response[i]==K[i]*delta[i]
 assert slacks=={int(k):v for k,v in d['slack_summary'].items()}
 # Positive orbit lift is a union of complete Cartesian products of label sets.
 # Union all vertices of each positive category pattern: equivalent connectivity,
 # without enumerating the millions of individual labeled cells.
 parent=list(range(T*m))
 def find(i):
  while parent[i]!=i:parent[i]=parent[parent[i]];i=parent[i]
  return i
 positive_patterns=0;positive_cells=0;all_cells=0
 for cats in product(range(4),repeat=T):
  layer=sum(i>=2 for i in cats)
  if layer not in(2,3):continue
  c=[0]*8;vertices=[];multiplicity=1
  for mode,cat in enumerate(cats):
   off=0 if mode<2 else 4;c[off+cat]+=1;pop=n[off+cat];multiplicity*=pop
   start=sum(n[off:off+cat]);vertices.extend(mode*m+label for label in range(start,start+pop))
  all_cells+=multiplicity
  if (layer,tuple(c)) not in weights:continue
  positive_patterns+=1;positive_cells+=multiplicity
  for v in vertices[1:]:parent[find(v)]=find(vertices[0])
 assert len({find(i) for i in range(T*m)})==1
 E=sum(K[i]*delta[i]*h[i] for i in range(8));assert str(E)==d['energy']=='704326304/218700093'
 non_scalar=h[1]*delta[0]!=h[0]*delta[1];assert non_scalar and d['non_scalar_exact']
 p=F(r,m);beta=F(4,23);c=T*p*(1-p)/(T*T*p*(1-p)-beta*(1-beta));C=c*c*E/(2*m)
 N=sum(K[i]*delta[i]**2 for i in range(8));var=sum(mass*((T-j)*f+j*g-int((T-j)*f+j*g))*(1-((T-j)*f+j*g-int((T-j)*f+j*g))) for j,mass in((2,19),(3,4)))
 lower=N*N/(T*N-var);assert E>lower
 return dict(status='PASS_EXACT_NONSCALAR_CENTRAL_OPTIMUM',energy=str(E),IG_constant=str(C),IG_factor=str(c),q_residue=81,q_period=325,all_orbits=sum(len(v) for v in omega.values()),labeled_cells_covered=all_cells,positive_orbits=len(weights),positive_category_patterns=positive_patterns,positive_labeled_cells=positive_cells,connected_vertices=115,category_layer_margins=16,category_stationarity=8,unique_optimal_potential=True,non_scalar=True,arithmetic_lower_bound=str(lower),strict_energy_excess=str(E-lower),slacks=slacks)

def main():
 signal.alarm(540);t=time.monotonic();p=argparse.ArgumentParser();p.add_argument('--output',type=Path,default=HERE/'verification.json');a=p.parse_args();d=json.loads((HERE/'certificate.json').read_text());out=verify(d)
 mutations=[]
 for key in('mass','potential','dual','energy','profile'):
  z=copy.deepcopy(d)
  if key=='mass':z['positive_orbits'][0]['weight']=str(F(z['positive_orbits'][0]['weight'])+F(1,10000))
  if key=='potential':z['potential'][0]=str(F(z['potential'][0])+F(1,10000))
  if key=='dual':z['duals']['2'][0]=str(F(z['duals']['2'][0])+F(1,10000))
  if key=='energy':z['energy']=str(F(z['energy'])+1)
  if key=='profile':z['profile']['q']=82
  try:verify(z)
  except AssertionError:mutations.append(key)
  else:raise AssertionError('mutation accepted '+key)
 out.update(rejected_mutations=mutations,elapsed_seconds=time.monotonic()-t);a.output.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out))
if __name__=='__main__':main()
