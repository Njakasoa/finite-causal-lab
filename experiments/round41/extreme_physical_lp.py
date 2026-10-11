"""Combine omitted physical gap with necessary reconstructed hard masses."""
from pathlib import Path
from fractions import Fraction as F
from math import lcm,comb
import argparse,json,signal,sys,time
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'experiments/round40'));sys.path.insert(0,str(ROOT/'experiments/round40_central'))
from line_symbolic import full_model
from polynomial_exact import variable,plus,times,scaled
from bernstein_exact import affine_integer,integer_to_bernstein,integer_from_bernstein
from extreme_gap_cut import interval_substitute
from mass_obstruction_attempt import fit
from gap_tail_attempt import zero_faces

def main():
 signal.alarm(550);parser=argparse.ArgumentParser();parser.add_argument('--all-masses',action='store_true');args=parser.parse_args();start=time.monotonic();records=[]
 domains=json.loads((ROOT/'experiments/round40/extreme_domains.json').read_text())['domains']
 for s in (-1,1):
  model=full_model(s,'high','A<B','twoA');t=plus(variable(2),variable(3));t4=times(t,t,t,t)
  masses=[times(t,m) if i<4 else m for i,m in enumerate(model['hard_mass_nums'])]
  indices=[i for i in range(8) if i!=2] if args.all_masses else [5]
  polys=[scaled(masses[2],-1)]+[scaled(masses[i],-1) for i in indices]+[times(t4,plus(model['NU'],scaled(model['NX'],-1)))]
  names=['-t*mass2']+['-mass'+str(i)+('*t' if i<4 else '') for i in indices]+['t^4*(NU-NX)']
  polys=[interval_substitute(p,F(0),F(1,4)) for p in polys]
  domain=next(d for d in domains if d['event']=='twoA' and d['s']==s);vertices=[tuple(map(F,v)) for v in domain['vertices']]
  n=max(sum(k[:4]) for p in polys for k in p);m=max(k[4] for p in polys for k in p);cs=lcm(*(v.denominator for p in polys for v in p.values()));coeffs=[];scales=[]
  for p in polys:
   power,scale=affine_integer(p,vertices,n,cs);b,bs=integer_to_bernstein(power,n,m);assert integer_from_bernstein(b,n,m)==power
   coeffs.append(b);scales.append((scale,bs))
  assert len(set(scales))==1
  keys=sorted(set().union(*(b.keys() for b in coeffs)))
  answer,witness=fit(coeffs,[keys]);row=dict(s=s,polynomials=names,degree=[n,m],basis_count=comb(n+4,4)*(m+1),scale=scales[0],**answer)
  if witness is not None:
   faces=zero_faces(witness,n,vertices);end=zero_faces(witness,n,vertices,True)
   row.update(positive_count=len([v for v in witness.values() if v>0]),interior_zero_faces=faces,lower_endpoint_zero_faces=end,strict_for_physical_sizes=all(f['excluded_by_strict_size_or_ratio'] for f in faces+end),coefficients=[(k,v) for k,v in sorted(witness.items()) if v])
  records.append(row);print(s,row['status'],row.get('multipliers'),row.get('strict_for_physical_sizes'),flush=True)
 result=dict(scope='New physical-constraint certificate ansatz; failed search is not a saddle or impossibility proof',lambda_interval=['0','1/4'],all_masses=args.all_masses,records=records,elapsed_seconds=time.monotonic()-start)
 Path(__file__).with_name('extreme_physical_'+('all' if args.all_masses else 'lean')+'.json').write_text(json.dumps(result,default=str,indent=2,sort_keys=True)+'\n')
if __name__=='__main__':main()
