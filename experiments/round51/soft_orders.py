"""Finite over-cover of soft threshold weak orders, with exact affine margins.
No assertion of algebraic feasibility or energy stationarity is made.
"""
from fractions import Fraction as F
from itertools import combinations,product
from pathlib import Path
import json,sys,time,signal
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'experiments/round39_central'))
from phase_tables import solve_affine
C=[('c',j,k) for j,k in product(range(2),repeat=2)]
L=[('l',e,k) for e,k in product(range(2),repeat=2)]
EVENTS=C+L
PATTERNS=[('01;0',0,0),('1;01',0,1),('12;1',1,0),('2;12',1,1),('12;0',1,0),('2;01',0,1)]
def constraints(eh,lh,t_order,ab_order):
 # Cube threshold J+tK; line threshold eh+lh*t-ab+e*a+L*b.
 cube=[C[0],C[1],C[2],C[3]] if t_order<0 else [C[0],C[2],C[1],C[3]]
 line=[L[0],L[2],L[1],L[3]] if ab_order<0 else [L[0],L[1],L[2],L[3]]
 tied=[]
 if t_order==0:tied.append((cube[1],cube[2]))
 if ab_order==0:tied.append((line[1],line[2]))
 groups=[frozenset([e]) for e in EVENTS]
 for x,y in tied:
  gx=next(g for g in groups if x in g);gy=next(g for g in groups if y in g);groups=[g for g in groups if g not in (gx,gy)]+[gx|gy]
 groups=sorted(groups,key=lambda g:sorted(g));index={e:i for i,g in enumerate(groups) for e in g};edges=set()
 for chain in (cube,line):
  for x,y in zip(chain,chain[1:]):
   if index[x]!=index[y]:edges.add((index[x],index[y]))
 for _,j,k in C:
  if k!=lh:continue
  for _,e,ll in L:
   # Fractional remainder is negative only for e=L=0, positive otherwise.
   lower=(eh-j<=0) if e==ll==0 else (eh-j<0)
   x,y=(('l',e,ll),('c',j,k)) if lower else (('c',j,k),('l',e,ll))
   if index[x]==index[y]:return groups,None
   edges.add((index[x],index[y]))
 return groups,edges

def orders(groups,edges):
 if edges is None:return
 def rec(left,out):
  if not left:yield out;return
  minimal=sorted(i for i in left if not any(y==i and x in left for x,y in edges))
  for n in range(1,len(minimal)+1):
   for chosen in combinations(minimal,n):
    yield from rec(left-set(chosen),out+[sorted(e for i in chosen for e in groups[i])])
 yield from rec(set(range(len(groups))),[])

def support(order,triangle,phase):
 position={tuple(e):i for i,group in enumerate(order) for e in group}
 cells=[];jks=[(0,0),(1,0),(0,1)] if triangle=='low' else [(1,0),(0,1),(1,1)]
 for j,k in jks:
  threshold=2*position['c',j,k];ii=[0,1] if phase==threshold else [int(phase>threshold)]
  cells.extend(('cube',(i,j,k)) for i in ii)
 for l in range(2):
  low=2*position['l',0,l];high=2*position['l',1,l]
  ns=[0] if phase<low else [0,1] if phase==low else [1] if phase<high else [1,2] if phase==high else [2]
  cells.extend(('line',(n,l)) for n in ns)
 return tuple(sorted(cells))

def build():
 results=[];unique={}
 for eh,lh,t,ab in product(range(2),range(2),(-1,0,1),(-1,0,1)):
  groups,edges=constraints(eh,lh,t,ab);rows=list(orders(groups,edges));counter=0
  for order in rows:
   for triangle in ('low','high'):
    for phase in range(-1,2*len(order)):
     cells=support(order,triangle,phase);key=repr(cells);counter+=1
     if key not in unique:
      rank,masses,kernel,residual=solve_affine(cells)
      unique[key]=dict(cells=cells,rank=rank,particular=[[str(x)for x in row]for row in masses],kernel=[[str(x)for x in row]for row in kernel],consistency=[[str(x)for x in row]for row in residual])
  results.append(dict(epsilon_h=eh,L_h=lh,t_order=t,ab_order=ab,weak_orders=rows,phase_instances=counter))
 return dict(status='EXACT_COMBINATORIAL_OVER_COVER',scope='1000 one-hard-pair; includes infeasible threshold orders and margin profiles. Not an optimum certificate.',orders=results,supports=list(unique.values()))
if __name__=='__main__':
 signal.alarm(540);start=time.monotonic();d=build();d['elapsed_seconds']=time.monotonic()-start;Path(__file__).with_suffix('.json').write_text(json.dumps(d,indent=2)+'\n');print(json.dumps(dict(orders=sum(len(x['weak_orders'])for x in d['orders']),phase_instances=sum(x['phase_instances']for x in d['orders']),supports=len(d['supports']),elapsed_seconds=d['elapsed_seconds'])))
