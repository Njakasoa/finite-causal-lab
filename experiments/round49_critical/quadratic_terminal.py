"""Physically signed quadratic constraints, valid without dividing by D or NX."""
from fractions import Fraction as F
from pathlib import Path
import argparse,json,signal,sys,time
from critical_model import model,ROOT
from terminal_analysis import terminal,interval
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'experiments/round40_central'))
from certificate_tools import strip_positive_size,digest,polynomial_digest
from bernstein_exact import affine_integer,integer_to_bernstein,integer_from_bernstein
from polynomial_exact import plus,times,scaled,variable,constant,divide_linear


def main():
 signal.alarm(530);p=argparse.ArgumentParser();p.add_argument('--output',type=Path,default=HERE/'quadratic_terminal.json');args=p.parse_args();start=time.monotonic();data=model()
 domain=next(d for d in json.loads((ROOT/'experiments/round39/line_domains.json').read_text())['domains'] if d['s']==-1 and d['triangle']=='low' and d['event']=='p10' and d['ordering']=='A<B')
 ids=domain['simplices'][0];vs=[tuple(map(F,domain['vertices'][i])) for i in ids]
 critical,factors=strip_positive_size(terminal(data['critical']));assert factors==1
 cp,ca=affine_integer(critical,vs,17);c,b=integer_to_bernstein(cp,17,0)
 al,rho,p,q,nu=[variable(i) for i in range(5)];T=plus(p,q);delta=plus(constant(1),scaled(al,-1),scaled(rho,-1),q)
 candidates=[('NX H',times(data['NX'],data['H'])),('T delta^2 D(NZ-nu NX)',scaled(times(T,delta,delta,data['D'],data['order']),-1))]
 rows=[]
 for name,raw in candidates:
  raw_terminal=terminal(raw)
  _,removed=strip_positive_size(raw_terminal)
  # Remove exactly the one common T, preserving the multiplier's powers.
  native,remainder=divide_linear(raw_terminal,2,3);assert not remainder
  degree=max(sum(k[:4]) for k in native);assert degree<=17
  power,a=affine_integer(native,vs,degree);h,hb=integer_to_bernstein(power,17,0);assert hb==b and integer_from_bernstein(h,17,0)==power
  rows.append(dict(form=name,removed_positive_total_factors=removed,parameter_degree=degree,
   native_size_order=min(k[2]+k[3] for k in native),minimum_local_degree_at_V0=min(sum(k[:4]) for k in power),
   coefficient_interval=interval(c,h,ca,a),source_digest=polynomial_digest(native),coefficient_digest=digest([(list(k),v) for k,v in sorted(h.items())]),positive_scale=[a,hb]))
 result=dict(status='QUADRATIC_TERMINAL_DIAGNOSTIC',simplex=0,vertex_indices=ids,domain_digest=digest(domain),records=rows,
 scope='NX H=-tau NX^2 m11<=0 and D(NZ-nu NX)=D^2(Z-nu X)/(3T)<=0 at full stationarity, even if D or NX is zero. Terminal coefficients only.',elapsed_seconds=time.monotonic()-start)
 args.output.write_text(json.dumps(result,sort_keys=True,indent=2)+'\n');print(json.dumps(result,sort_keys=True))
if __name__=='__main__':main()
