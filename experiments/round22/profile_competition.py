"""Bounded test of balanced-block competitors; float discovery, exact energy bounds."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations_with_replacement
from pathlib import Path
import json,signal,sys,time
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))
from experiments.round21_escape.search import instance,optimize
from experiments.round21_escape.build_profiles import coefficients,profile_checks,construct_profile,threshold

def groups_for(m,T,r,q,totals):
 l,k,h,u,v,P=coefficients(m,T,r);a=(m-h)*q+r*(k+1-T);groups=Counter()
 for H in totals:
  cats=[]
  for number,total,high,dstar in ((l,a-H,0,u[0]*q+v[0]),(r,H,1,u[-1]*q+v[-1])):
   low,rem=divmod(total,number)
   if number-rem:cats.append((number-rem,F(low)-dstar,high))
   if rem:cats.append((rem,F(low+1)-dstar,high))
  groups[tuple(cats)]+=1
 return [(n,index,list(cats)) for index,(cats,n) in enumerate(sorted(groups.items()))]

def main():
 started=time.monotonic();out=[]
 for m,T,r,s in ((5,3,2,3),(5,3,2,7)):
  l,k,h,u,v,P=coefficients(m,T,r);q=s+P*((2*m*T-s+P-1)//P);a=(m-h)*q+r*(k+1-T)
  centre=r*(u[-1]*q+v[-1]);dL=u[0]*q+v[0];dH=u[-1]*q+v[-1]
  fL=dL-dL.numerator//dL.denominator;fH=dH-dH.numerator//dH.denominator
  Nmin=T*(l*fL*(1-fL)+r*fH*(1-fH));records=[]
  low=int(centre)-6;high=int(centre)+7
  for totals in combinations_with_replacement(range(low,high),T):
   if sum(totals)!=k*a:continue
   groups=groups_for(m,T,r,q,totals);doc=instance(m,T,r,q,groups)
   if doc['N']>Nmin+6:continue
   delta=[]
   for n,_,cats in groups:
    row=[d for mul,d,high in cats for _ in range(mul)]
    delta.extend([row]*n)
   assert not profile_checks(m,T,r,delta,q=q)
   result=optimize(doc,list(range(len(doc['orbits']))),200) if doc['N']==Nmin else dict(universal_lower=doc['N']/T)
   records.append(dict(totals=totals,norm=doc['N'],minimal_norm=doc['N']==Nmin,instance=doc,optimization=result,
                       seed=construct_profile(m,T,r,q,delta)))
  out.append(dict(m=m,T=T,r=r,residue=s,reference_q=q,Nmin=Nmin,records=records))
 data=dict(kind='balanced_block_competition_v1',cases=out,seconds=time.monotonic()-started,discovery='floating point; final brackets exact rational')
 Path(sys.argv[1]).write_text(json.dumps(data,default=str,sort_keys=True,indent=2)+'\n')
 for case in out:
  print(json.dumps(dict(parameters=[case[k] for k in ('m','T','r','residue')],profiles=[dict(norm=str(c['norm']),minimal=c['minimal_norm'],energy=str(c['optimization'].get('value')),lower=str(c['optimization'].get('lower',c['optimization'].get('universal_lower')))) for c in case['records']]),sort_keys=True))
if __name__=='__main__':signal.alarm(590);main()
