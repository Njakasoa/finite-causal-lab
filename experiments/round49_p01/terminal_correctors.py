"""Exact necessary coefficient intervals for no-division p01 mass correctors."""
from pathlib import Path
from fractions import Fraction as F
import json,signal,sys,time
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'experiments/round46'))
from reverse_projection import reverse,full_model,plus,times,scaled,strip_positive_size
from polynomial_exact import variable,constant,divide_linear
from bernstein_exact import affine_integer,integer_to_bernstein
from certificate_tools import digest

def terminal(poly):
 out={}
 for key,val in poly.items():
  k=key[:4]+(0,);out[k]=out.get(k,F(0))+val
 return {k:v for k,v in out.items() if v}
def interval(c,h,cs,hs):
 low=F(0);high=None;bad=[]
 for key in set(c)|set(h):
  x,y=F(c.get(key,0),cs),F(h.get(key,0),hs)
  if y>0:low=max(low,-x/y)
  elif y<0:high=x/-y if high is None else min(high,x/-y)
  elif x<0:bad.append(list(key))
 return dict(lower=str(low),upper=None if high is None else str(high),uncorrectable_count=len(bad),uncorrectable_examples=bad[:5],feasible=not bad and(high is None or low<=high))
def main():
 signal.alarm(540);start=time.monotonic();rows=[]
 domains=json.loads((ROOT/'experiments/round39/line_domains.json').read_text())['domains']
 for s,triangle,j in [(-1,'low',0),(-1,'high',1),(1,'high',0)]:
  d=next(d for d in domains if d['s']==s and d['triangle']==triangle and d['event']=='p01' and d['ordering']=='A<B');vs=[tuple(map(F,d['vertices'][i])) for i in d['simplices'][j]]
  m=full_model(s,triangle,'A<B','p01');r=reverse(m);al,rho,p,q,nu=[variable(i) for i in range(5)];T=plus(p,q)
  C=scaled(plus(times(r['NZ'],r['R'][1]),scaled(times(r['NX'],r['R'][3]),-1)),2)
  v0=plus(scaled(al,6),scaled(rho,3),scaled(p,-2*s),scaled(q,s),constant(-3));H=scaled(plus(r['R'][4],times(v0,m['hardfactor'],r['NX'])),-1)
  order=plus(r['NZ'],scaled(times(nu,r['NX']),-1));forms=[('C',C),('NX H',times(r['NX'],H)),('T^3 D order',times(T,T,T,r['D'],order))];converted={}
  for name,raw in forms:
   poly,remainder=divide_linear(terminal(raw),2,3);assert not remainder
   degree=max(sum(k[:4]) for k in poly);assert degree<=17
   power,scale=affine_integer(poly,vs,degree);coeff,b=integer_to_bernstein(power,17,0);converted[name]=(coeff,scale*b)
  c,cs=converted['C'];results=[]
  for name in ('NX H','T^3 D order'):
   h,hs=converted[name];results.append(dict(form=name,interval=interval(c,h,cs,hs)))
  rows.append(dict(s=s,triangle=triangle,simplex=j,results=results));print(rows[-1],flush=True)
  Path(__file__).with_suffix('.json').write_text(json.dumps(dict(scope='Terminal coefficient diagnostics only. NXH<=0 and D(NZ-nu NX)<=0 at stationarity without division; no full certificate asserted.',records=rows,elapsed_seconds=time.monotonic()-start),indent=2,sort_keys=True)+'\n')
if __name__=='__main__':main()
