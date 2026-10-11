"""Necessary two-dimensional relaxations for integer p01 low-minus families."""
from pathlib import Path
from fractions import Fraction as F
from itertools import combinations
import json,time
ROOT=Path(__file__).resolve().parents[2]
def cross(a,b,c):return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
def hull(points):
 points=sorted(set(points))
 if len(points)<=1:return points
 lo=[];hi=[]
 for v in points:
  while len(lo)>1 and cross(lo[-2],lo[-1],v)<=0:lo.pop()
  lo.append(v)
 for v in reversed(points):
  while len(hi)>1 and cross(hi[-2],hi[-1],v)<=0:hi.pop()
  hi.append(v)
 return lo[:-1]+hi[:-1]
def families():
 domain=next(d for d in json.loads((ROOT/'experiments/round39/line_domains.json').read_text())['domains'] if d['s']==-1 and d['triangle']=='low' and d['event']=='p01' and d['ordering']=='A<B')
 out=[]
 for k in (1,2):
  for a in range(1,2*(k+1)):
   rows=[]
   for _,row in domain['inequalities']:
    c,x,y,p,q=map(F,row);rows.append((c+y,a*x+p,q-k*y))
   vertices=set()
   for (c,x,y),(d,u,v) in combinations(rows,2):
    det=x*v-y*u
    if not det:continue
    point=((y*d-c*v)/det,(c*u-x*d)/det)
    if all(c+x*point[0]+y*point[1]>=0 for c,x,y in rows):vertices.add(point)
   polygon=hull(vertices);dimension=0 if len(polygon)<=1 else 1 if len(polygon)==2 else 2
   physical=any(p>0 and q>0 and 2*p>q and 2*q>p for p,q in polygon)
   center=tuple(sum(v[j] for v in polygon)/len(polygon) for j in range(2)) if polygon else (F(0),F(0))
   physical=physical or all(x>0 for x in (center[0],center[1],2*center[0]-center[1],2*center[1]-center[0]))
   out.append(dict(a=a,k=k,dimension=dimension,can_contain_strict_sizes_and_ratios=physical,inequalities=[[str(v) for v in row] for row in rows],vertices=[[str(v) for v in point] for point in polygon],triangles=[[0,j,j+1] for j in range(1,len(polygon)-1)]))
 return out
if __name__=='__main__':
 start=time.monotonic();rows=families();Path(__file__).with_suffix('.json').write_text(json.dumps(dict(scope='Necessary closed family relaxations only. Analytic k<=2, a<2(k+1) reduction requires separate review.',families=rows,elapsed_seconds=time.monotonic()-start),indent=2,sort_keys=True)+'\n')
 print([(r['a'],r['k'],r['dimension'],r['can_contain_strict_sizes_and_ratios'],len(r['triangles'])) for r in rows])
