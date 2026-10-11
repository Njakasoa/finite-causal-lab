"""Diagnose the failed terminal coefficients and one size-balanced mass corrector."""
from fractions import Fraction as F
from pathlib import Path
import argparse,json,signal,sys,time
from critical_model import model,ROOT
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'experiments/round40_central'))
from certificate_tools import strip_positive_size,digest,polynomial_digest
from bernstein_exact import affine_integer,integer_to_bernstein,integer_from_bernstein
from polynomial_exact import plus,times,scaled,variable,constant,evaluate


def terminal(poly):
 out={}
 for k,v in poly.items():
  key=k[:4]+(0,);out[key]=out.get(key,F(0))+v
 return {k:v for k,v in out.items() if v}


def interval(c,h,ca,ha):
 lo,hi=F(0),None;lower=upper=None;impossible=[]
 for k in sorted(set(c)|set(h)):
  x,y=F(c.get(k,0),ca),F(h.get(k,0),ha)
  if y>0:
   if -x/y>lo:lo,lower=-x/y,k
  elif y<0:
   if hi is None or x/-y<hi:hi,upper=x/-y,k
  elif x<0:impossible.append(list(k))
 return dict(lower=str(lo),upper=None if hi is None else str(hi),lower_row=None if lower is None else list(lower),upper_row=None if upper is None else list(upper),uncorrectable_rows=impossible[:10],uncorrectable_count=len(impossible),feasible=not impossible and (hi is None or lo<=hi))


def main():
 signal.alarm(530);p=argparse.ArgumentParser();p.add_argument('--output',type=Path,default=HERE/'terminal_analysis.json');a=p.parse_args();start=time.monotonic();data=model()
 domain=next(d for d in json.loads((ROOT/'experiments/round39/line_domains.json').read_text())['domains'] if d['s']==-1 and d['triangle']=='low' and d['event']=='p10' and d['ordering']=='A<B')
 ids=domain['simplices'][0];vs=[tuple(map(F,domain['vertices'][i])) for i in ids]
 al,rho,p,q,nu=[variable(i) for i in range(5)];T=plus(p,q);delta=plus(constant(1),scaled(al,-1),scaled(rho,-1),q)
 gamma=times(T,T,T,delta,delta);rows=[];converted={}
 for name,raw in [('critical',data['critical']),('H',data['H']),('T^3 delta^2 H',times(gamma,data['H']))]:
  native,factors=strip_positive_size(terminal(data['H'] if name=='T^3 delta^2 H' else raw))
  if name=='T^3 delta^2 H':native=times(gamma,native)
  degree=max(sum(k[:4]) for k in native)
  power,scale=affine_integer(native,vs,degree)
  bern,b=integer_to_bernstein(power,17,0);assert integer_from_bernstein(bern,17,0)==power
  converted[name]=(bern,scale)
  local=min(sum(k[:4]) for k in power)
  leading={k:v for k,v in power.items() if sum(k[:4])==local}
  bad=[(list(k),v) for k,v in sorted(bern.items()) if v<0]
  rows.append(dict(form=name,positive_total_factors=factors,parameter_degree=degree,coefficient_parameter_degree=17,
   native_size_order=min(k[2]+k[3] for k in native),minimum_local_degree_at_V0=local,
   positive_count=sum(v>0 for v in bern.values()),negative_count=len(bad),negative_examples=bad[:6],
   leading_common_monomial=[min(k[i] for k in leading) for i in range(4)],
   leading_digest=digest([(list(k),v) for k,v in sorted(leading.items())]),positive_scale=[scale,b],
   source_digest=polynomial_digest(native),power_digest=digest([(list(k),v) for k,v in sorted(power.items())]),coefficient_digest=digest([(list(k),v) for k,v in sorted(bern.items())])))
 bary=[F(0),F(1,17),F(0),F(16,17),F(0)]
 params=tuple(sum(w*v[j] for w,v in zip(bary,vs)) for j in range(4));points=[]
 for nval in [F(1),F(999999,1000000)]:
  point=params+(nval,);values={name:evaluate(data[name],point) for name in ['critical','H','NX','NZ','D','order']}
  values['lambda']=values['NZ']/values['NX'];values['gamma']=evaluate(gamma,point)
  values['combined']=values['critical']+values['gamma']*values['H']
  points.append(dict(parameters=list(map(str,point)),barycentric=list(map(str,bary)),values={k:str(v) for k,v in values.items()}))
 c,ca=converted['critical'];h,ha=converted['T^3 delta^2 H']
 result=dict(status='TERMINAL_DIAGNOSTIC',simplex=0,vertex_indices=ids,domain_digest=digest(domain),records=rows,
 gamma='(p+q)^3(1-alpha-rho+q)^2',motivation='Exact size order gap7-4=3, and local order gap at V0. Delta is half the nonnegative soft cube100 mass and vanishes at V0.',
 coefficient_interval=interval(c,h,ca,ha),prescribed_points=points,
 scope='One terminal chart and two exact points suggested by failed coefficients; no IG realization or physical stationarity is asserted. Positive mass implication will require separate NX/D control if this corrector succeeds.',elapsed_seconds=time.monotonic()-start)
 a.output.write_text(json.dumps(result,sort_keys=True,indent=2)+'\n')
 print(json.dumps(dict(records=[{k:v for k,v in r.items() if k not in ['negative_examples','positive_scale']} for r in rows],coefficient_interval=result['coefficient_interval'],points=points,elapsed_seconds=result['elapsed_seconds']),sort_keys=True))
if __name__=='__main__':main()
