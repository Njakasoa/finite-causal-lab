"""Reconcile S3 with the independently checked primal/Farkas certificates."""
from fractions import Fraction as F
from pathlib import Path
import json,sys
ROOT=Path(__file__).resolve().parents[2]
def check():
 out=[]
 for rec in json.loads((ROOT/'experiments/round26_equal/cases.json').read_text())['cases']:
  if rec['T']!=3:continue
  m,r=rec['m'],rec['r'];l=m-r;mu=F(m,3);f=F(rec['f']);assert mu.denominator==1 and f in (F(1,3),F(2,3))
  y=rec['high_counts']if f==F(1,3)else[r-a for a in rec['high_counts']]
  assert sum(y)==r;lo=F(r*(r-mu),r+3*mu);up=F(r*(4*mu-r),6*mu-r)
  hall=[(2*F(mu-a,l)-F(a,r)<=1 and 2*F(a,r)-F(mu-a,l)<=1)for a in y]
  assert hall==[lo<=a<=up for a in y]
  # These statuses are backed by a separate complete rational verifier.
  assert all(hall)==rec['solution']['feasible']
  out.append(dict(name=rec['name'],normalized_counts=y,lower=str(lo),upper=str(up),attains=all(hall)))
 assert len(out)==3 and sum(x['attains']for x in out)==1
 return dict(status='PASS',profiles=out)
if __name__=='__main__':print(json.dumps(check(),indent=2,sort_keys=True))
