from fractions import Fraction as F
from itertools import combinations,product
from math import lcm,gcd
from pathlib import Path
import sys,json,signal
root=Path(__file__).resolve().parents[2];sys.path.insert(0,str(root))
from experiments.round30_central.check import columns,reduce,kernel

def facets(layer,marked):
 pts=columns(layer,marked);n=len(pts);base=pts[0];diff=[[F(a-b)for a,b in zip(c,base)]for c in pts[1:]];_,idx=reduce(diff);d=len(idx);proj=[tuple(c[i]for i in idx)for c in pts];result={}
 for sub in combinations(range(n),d):
  rows=[[F(x)for x in proj[i]]+[F(-1)]for i in sub];null=kernel(rows)
  if len(null)!=1:continue
  v=null[0];vals=[sum(a*b for a,b in zip(v[:-1],c))-v[-1]for c in proj]
  if min(vals)<0<max(vals) or min(vals)==max(vals)==0:continue
  if max(vals)<=0:v=[-a for a in v];vals=[-a for a in vals]
  den=lcm(*(a.denominator for a in v));iv=[int(a*den)for a in v];g=gcd(*iv);iv=tuple(a//g for a in iv);result[iv]=[i for i,x in enumerate(vals)if x==0]
 return dict(layer=layer,marked=marked,columns=pts,dimension=d,coordinates=idx,facets=[dict(normal=v[:-1],rhs=v[-1],tight=result[v])for v in sorted(result)])
if __name__=='__main__':
 signal.alarm(470);d=[facets(1,z)for z in [(0,1),(1,2),(2,3)]];(Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('facets.json')).write_text(json.dumps(d,indent=2)+'\n')
 for x in d:
  print('MARKS',x['marked'],'dim',x['dimension'],'coords',x['coordinates'],'facets',len(x['facets']))
  for v in x['facets']:print(v['normal'],'>=',v['rhs'])
