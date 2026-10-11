"""Independent period enumeration checks the closed CRT realization algorithm."""
from pathlib import Path
from fractions import Fraction as F
from itertools import product
from math import gcd,lcm
import argparse,importlib.util,json,time,signal
HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('realization_under_test',HERE/'realization.py');module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)

def actual(l,r,a,b,s,q):
 A=(2*l-r)*q-r
 return(2*A)%(3*l)==3*a-s and A%(3*r)==3*b+s

def main():
 signal.alarm(540);start=time.monotonic();p=argparse.ArgumentParser();p.add_argument('--output',type=Path,default=HERE/'verification.json');args=p.parse_args();profiles=possible=0;period_checks=0
 for l,r in product(range(3,10),repeat=2):
  if not(2*l>r and 2*r>l):continue
  c=2*l-r;period=lcm(3*l//gcd(2*c,3*l),3*r//gcd(c,3*r))
  for a,b,s in product(range(1,l),range(1,r),(-1,1)):
   if min(l-a,a,r-b,b,l-a+s,a-s,r-b-s,b+s)<=0:continue
   profiles+=1;solution=module.realize(l,r,a,b,s);residues=[q for q in range(period)if actual(l,r,a,b,s,q)];period_checks+=period
   assert residues==([]if solution is None else[solution['q_residue']])
   if solution is not None:
    assert solution['q_period']==period;possible+=1
 candidate=(4,7,2,1,1);assert module.realize(*candidate)is None
 # Direct parity obstruction, independent of CRT implementation.
 assert(3*candidate[2]-candidate[4])%2==1 and(3*candidate[0])%2==0
 known=module.realize(5,8,3,1,1);assert known=={'q_residue':6,'q_period':60}
 try:
  assert actual(4,7,2,1,1,6)
 except AssertionError:pass
 else:raise AssertionError('infeasible profile accepted')
 doc=dict(status='PASS',profiles_checked=profiles,realizable_profiles=possible,unrealizable_profiles=profiles-possible,individual_residues_checked=period_checks,scan_range=[3,9],rejected_numeric_candidate=list(candidate),obstruction='2A=5 mod12 has no integer solution',known_class=known,scope='Universal CRT theorem proved separately; finite exhaustive period enumeration is a regression, not the proof.',mutations_rejected=['false realization q6 for parity-obstructed profile'],elapsed_seconds=time.monotonic()-start);args.output.write_text(json.dumps(doc,indent=2)+'\n');print(json.dumps(doc,indent=2))
if __name__=='__main__':main()
