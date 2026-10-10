"""Universal finite matrix certificate for the three-bit transportation hull."""
from fractions import Fraction as F
from itertools import combinations,product
from pathlib import Path
import json,sys
CORNERS=list(product(range(2),repeat=3))
def determinant(a):
 if len(a)==1:return a[0][0]
 return sum((-1)**j*a[0][j]*determinant([row[:j]+row[j+1:]for row in a[1:]])for j in range(len(a)))
def inverse(a):
 d=determinant(a);n=len(a)
 return [[F((-1)**(i+j)*determinant([row[:i]+row[i+1:]for k,row in enumerate(a)if k!=j]),d)for j in range(n)]for i in range(n)]
def build():
 bases=[];parity=[]
 for ids in combinations(range(8),4):
  a=[[1]*4]+[[CORNERS[i][k]for i in ids]for k in range(3)];d=determinant(a);bases.append(dict(ids=ids,determinant=d))
  if abs(d)==2:
   inv=inverse(a);rays=[]
   for entering in range(8):
    if entering in ids:continue
    v=(1,)+CORNERS[entering];slopes=[-sum(x*y for x,y in zip(row,v))for row in inv];rays.append(dict(entering=entering,slopes=slopes))
   modular=[]
   for rhs in product(range(2),repeat=4):
    old=[sum(x*y for x,y in zip(row,rhs))for row in inv]
    modular.append(dict(rhs=rhs,coordinates=old,integral=all(x.denominator==1 for x in old)))
   parity.append(dict(ids=ids,inverse=inv,rays=rays,modular=modular))
 return dict(schema='finite-causal/cube-parity-v1',corners=CORNERS,bases=bases,parity_bases=parity,counterexample=dict(rhs=[2,1,1,1],weights=['1/2','0','0','1/2','0','1/2','1/2','0'],forbidden_parity=1))
if __name__=='__main__':Path(sys.argv[1]).write_text(json.dumps(build(),default=str,indent=2,sort_keys=True)+'\n')
