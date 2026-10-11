"""Independent pair model and small-lambda primal sign diagnostics."""
from pathlib import Path
from fractions import Fraction as F
import json,signal,sys,time
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'experiments/round40_central'))
from line_symbolic import full_model
from polynomial_exact import plus,scaled,times,constant,variable
from bernstein_exact import affine_integer,integer_to_bernstein
from extreme_gap_attempt import unpack
from extreme_gap_cut import interval_substitute

def main():
 signal.alarm(550);start=time.monotonic();rows=[]
 models=json.loads((ROOT/'experiments/round40/extreme_models.json').read_text())['records']
 domains=json.loads((ROOT/'experiments/round40/extreme_domains.json').read_text())['domains']
 for s in (-1,1):
  model=full_model(s,'high','A<B','twoA')
  old=next(m for m in models if m['s']==s and m['event']=='twoA')
  for i in range(2):
   assert model['d'][i]==unpack(old['d'][i])
   for j in range(2):assert model['K'][i][j]==unpack(old['K'][i][j])
  assert model['critical']==unpack(old['critical'])
  dom=next(d for d in domains if d['s']==s and d['event']=='twoA')
  verts=[tuple(map(F,v)) for v in dom['vertices']]
  assert dom['simplices']==[list(range(5))]
  total=plus(variable(2),variable(3))
  polynomials={f'hard_mass_{i}':p for i,p in enumerate(model['hard_mass_nums'])}
  polynomials['mc_x']=plus(model['D'],scaled(times(total,model['NX']),-6))
  for name,p in polynomials.items():
   p=interval_substitute(p,F(0),F(1,4));degree=max(sum(k[:4]) for k in p);ldeg=max(k[4] for k in p)
   power,sc=affine_integer(p,verts,degree);coeff,bsc=integer_to_bernstein(power,degree,ldeg)
   row=dict(s=s,name=name,degree=degree,lambda_degree=ldeg,positive=sum(v>0 for v in coeff.values()),negative=sum(v<0 for v in coeff.values()))
   rows.append(row);print(row,flush=True)
 result=dict(scope='Independent seven polynomial identities per sign; mass sign discovery only',model_identities=14,lambda_interval=['0','1/4'],records=rows,elapsed_seconds=time.monotonic()-start)
 (ROOT/'experiments/round40/extreme_mass_attempt.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
if __name__=='__main__':main()
