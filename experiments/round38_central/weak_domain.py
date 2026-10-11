"""Exact finite probes of relaxations of the CH margin domain."""
from fractions import Fraction as F
from math import comb
from pathlib import Path
import json,signal
from model import restrict
signal.alarm(570)
counts={name:[0,0] for name in ('mu2_only','mu2_mu1','mu2_upper','sum_one','support')};examples={}
for l,r in ((F(3),F(4)),(F(5),F(3)),(F(4),F(5)),(F(5),F(8)),(F(20),F(15)),(F(100),F(150))):
 for s in (-1,1):
  for fi in range(1,20):
   for gi in range(1,20):
    f,g=F(fi,20),F(gi,20);a=l*f+F(s,3);b=r*g-F(s,3)
    if min(l-a,a,r-b,b,l-a+s,a-s,r-b-s,b+s)<=0:continue
    doc=restrict(l,r,a,b,s);mu1,mu2=doc['means'];al,ro,als,rhs=(doc[key] for key in ('alpha','rho','alpha_s','rho_s'))
    cond={'mu2_only':mu2>=F(5,3),'mu2_mu1':F(5,3)<=mu2<=2 and mu1<=2,
          'mu2_upper':F(5,3)<=mu2<=2 and 6*f+g<=4 and 4*f+3*g<=4,
          'sum_one':F(5,3)<=mu2<=2 and f+g>=1,
          'support':F(5,3)<=mu2<=2 and al+rhs>=1 and max(F(0),2*ro+2*als-2,3*mu1-4)<=min(2*ro,2*als,3*mu1-3)}
    C=doc['C'];d=len(C)-1;co=[sum(C[j]*F(comb(i,j),comb(d,j)) for j in range(i+1)) for i in range(d+1)]
    bad=not all(v>0 for v in co)
    for name,ok in cond.items():
     if ok:
      counts[name][0]+=1;counts[name][1]+=bad
      if bad and name not in examples:examples[name]={'parameters':list(map(str,(l,r,f,g,s))),'coefficients':list(map(str,co))}
result={'scope':'finite rational relaxed-domain diagnostic only','counts_cases_bad':counts,'examples':examples}
Path(__file__).with_name('weak_domain.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n');print(json.dumps(counts,sort_keys=True))
