"""Exact archive triage: norm minima, scalar bounds and known rational competitors."""
from fractions import Fraction as F
from pathlib import Path
from math import lcm
import gzip,hashlib,json,signal,sys
ROOT=Path(__file__).resolve().parents[2]

def read(name):
 p=ROOT/'experiments/round23_algebraic'/name
 return json.loads(gzip.decompress(p.read_bytes()) if p.suffix=='.gz' else p.read_bytes())
def key(d):
 m,T,r,q=[d[k] for k in ('m','T','r','q')];l=m-r;k=T*r//m;h=T*r-k*m
 period=lcm(F((T-k)*(m-h),T*l).denominator,F(k*(m-h),T*r).denominator)
 return m,T,r,q%period

def main():
 closed=read('all_old_faces.json.gz')['successes']+read('support_closures.json.gz')['certificates']+read('boundary_case.json')['certificates'];best={}
 for cert in closed:
  k=key(cert['instance'])
  if k not in best or F(cert['energy'])<F(best[k]['energy']):best[k]=cert
 failures=read('support_closures.json.gz')['failures'];records=[]
 for i,f in enumerate(failures):
  if i==0:continue
  row=f['failure']['row'];d=row['instance'];m,T,r,q=[d[k] for k in ('m','T','r','q')];l=m-r;k=T*r//m;h=T*r-k*m;a=(m-h)*q+r*(k+1-T)
  dl=F((T-k)*a,T*l);dh=F(k*a,T*r);fl=dl-dl.numerator//dl.denominator;fh=dh-dh.numerator//dh.denominator
  n0=T*(l*fl*(1-fl)+r*fh*(1-fh));N=F(d['N']);assert N==n0
  V=F(row['optimization']['minimum_variance']);bound=N*N/(T*N-V);upper=F(best[key(d)]['energy']) if key(d)in best else None
  rt_dimension=sum(len(cats)-1 for _,_,cats in d['groups']);fixed_mode=any(n==1 for n,_,_ in d['groups'])
  rec=dict(archive_index=i,parameters=[m,T,r,q],norm=N,minimum_norm=n0,arithmetic_variance=d['D'],archived_variance=V,scalar_energy_bound=bound,best_closed_upper=upper,scalar_excluded=(upper is not None and bound>upper),competitor=best.get(key(d)),invariant_dimension=rt_dimension,fixed_mode=fixed_mode,rtk_covered=rt_dimension<=2 or(rt_dimension==3 and fixed_mode),origin=row['origin'],selected=i in(2,6,8))
  records.append(rec)
 out=dict(schema='finite-causal-lab/balanced-round25-selection/v1',records=records,selected_indices=[2,6,8],scope='18 archived open profiles only; no new profile scan',all_norm_minimal=True)
 Path(sys.argv[1]).write_text(json.dumps(out,default=str,indent=2,sort_keys=True)+'\n')
 for r in records:print(json.dumps({k:r[k] for k in ('archive_index','parameters','norm','scalar_energy_bound','best_closed_upper','scalar_excluded','invariant_dimension','selected')},default=str))
if __name__=='__main__':signal.alarm(480);main()
