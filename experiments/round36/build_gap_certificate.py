"""Rebuild the quarter-bound certificate; preserve the failed third attempt."""
from pathlib import Path
from itertools import product
from fractions import Fraction as F
import json,sys
from gap_bernstein import build,bernstein
rows=[]
for sign,triangle in product((-1,1),range(2)):
    for gap,poly in zip(('x','z','u','w'),build(sign,triangle,F(1,4))):
        rows.append(dict(sign=sign,triangle=triangle,gap=gap,power_coefficients=[[list(k),str(v)]for k,v in sorted(poly.items())],bernstein=[[list(k),str(v)]for k,v in bernstein(poly)]))
doc=dict(schema='finite-causal/rare-projection-gap/v1',lower_bound='1/4',parameters='r=3+N,l=r(1+T),N>=0,0<=T<=1; triangles f=u/2+v/3,g=v/3 and mirror',scope='projection y=0 only; no global localization claim',rows=rows)
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('gap_certificate.json')
p.write_text(json.dumps(doc,indent=2,sort_keys=True)+'\n')
