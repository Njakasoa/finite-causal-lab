"""All hard-mass correctors: exact necessary terminal coefficient constraints."""
from fractions import Fraction as F
from pathlib import Path
import json,signal,time
from mass_model import source,ROOT
from terminal_correctors import terminal,interval
from polynomial_exact import divide_linear
from bernstein_exact import affine_integer,integer_to_bernstein

def main():
 signal.alarm(540);start=time.monotonic();rows=[]
 for s,j in [(-1,7),(1,0)]:
  m=source(s,'high');d=next(d for d in json.loads((ROOT/'experiments/round39/line_domains.json').read_text())['domains'] if d['s']==s and d['triangle']=='high' and d['event']=='p01' and d['ordering']=='A<B');vs=[tuple(map(F,d['vertices'][i])) for i in d['simplices'][j]];converted={}
  for name,raw in [('C',m['critical']),*m['correctors'].items()]:
   poly,rem=divide_linear(terminal(raw),2,3);assert not rem
   power,a=affine_integer(poly,vs,17);coeff,b=integer_to_bernstein(power,17,0);converted[name]=(coeff,a*b)
  c,cs=converted['C'];results=[]
  for name in m['correctors']:
   h,hs=converted[name];results.append(dict(mass=name,interval=interval(c,h,cs,hs)))
  row=dict(s=s,simplex=j,results=results);rows.append(row);print(row,flush=True)
  Path(__file__).with_suffix('.json').write_text(json.dumps(dict(records=rows,elapsed_seconds=time.monotonic()-start,scope='Terminal diagnostic only; all correctors are nonpositive square-mass forms at stationarity.'),indent=2)+'\n')
if __name__=='__main__':main()
