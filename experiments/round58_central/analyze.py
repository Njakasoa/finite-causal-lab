from pathlib import Path
from fractions import Fraction as F
from experiments.round57_exact.build import rref
import json
root=Path(__file__).resolve().parents[2]
d=json.loads((root/'experiments/round58_search/central_precise.json').read_text())
for layer in (2,3):
 cols=[e['column'] for e in d['positive_orbits'] if e['layer']==layer and e['weight']>1e-6];N=len(cols)
 rr,pp=rref([[c[i] for c in cols]+[0] for i in range(8)])
 polys=[]
 for free in (i for i in range(N) if i not in pp):
  v=[F(0)]*N;v[free]=1
  for i,j in enumerate(pp):v[j]=-rr[i][free]
  # y=0,z=w ansatz, full normalized cost uses x,u,z.
  cs=[(c[1],c[5],c[3]+c[7]) for c in cols]
  poly=[sum(w*c[i]*c[j] for w,c in zip(v,cs))*(1 if i==j else 2) for i in range(3) for j in range(i,3)]
  if any(poly):polys.append(poly)
 print('layer',layer,'support',N,'rank',len(pp),'nonzero_quadrics',[[str(v) for v in p] for p in polys])
 print('columns',cols)
