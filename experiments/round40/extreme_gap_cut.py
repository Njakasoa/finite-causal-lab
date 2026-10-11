"""Necessary lambda upper-bound candidates certified by Bernstein gap sign."""
from pathlib import Path
from fractions import Fraction as F
from math import comb,lcm
import argparse,json,signal,sys,time
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT/'experiments/round39_central'))
from polynomial_exact import plus,times,scaled
from bernstein_exact import affine_integer,integer_to_bernstein,integer_from_bernstein
from extreme_gap_attempt import unpack

def interval_substitute(poly,lo,hi):
 out={}
 for k,v in poly.items():
  for j in range(k[4]+1):
   key=k[:4]+(j,);out[key]=out.get(key,F(0))+v*comb(k[4],j)*lo**(k[4]-j)*(hi-lo)**j
 return {k:v for k,v in out.items() if v}

def main():
 signal.alarm(550);parser=argparse.ArgumentParser();parser.add_argument('--cutoffs',nargs='+',type=F,default=[F(1,2),F(2,3),F(3,4)]);parser.add_argument('--output',default='extreme_gap_cut.json');args=parser.parse_args();start=time.monotonic();models=json.loads((ROOT/'experiments/round40/extreme_models.json').read_text())['records'];domains=json.loads((ROOT/'experiments/round40/extreme_domains.json').read_text())['domains'];records=[]
 for m in models:
  dom=next(d for d in domains if (d['event'],d['s'])==(m['event'],m['s']));K=[[unpack(p) for p in row] for row in m['K']];d=[unpack(p) for p in m['d']];gap=plus(times(plus(K[0][0],K[0][1]),d[1]),scaled(times(plus(K[1][1],K[0][1]),d[0]),-1))
  for cutoff in args.cutoffs:
   poly=interval_substitute(gap,cutoff,F(1));deg=max(sum(k[:4]) for k in poly);ldeg=max(k[4] for k in poly);den=lcm(*(v.denominator for v in poly.values()));rows=[]
   for i,simplex in enumerate(dom['simplices']):
    verts=[tuple(map(F,dom['vertices'][j])) for j in simplex];power,sc=affine_integer(poly,verts,deg,den);b,bsc=integer_to_bernstein(power,deg,ldeg);assert integer_from_bernstein(b,deg,ldeg)==power
    neg=sum(v<0 for v in b.values());finite=[];strict=[]
    for j,v in enumerate(verts):
     if v[2]+v[3]>0:
      finite.append(j);ex=[0]*4
      if j:ex[j-1]=deg
      # All interval coefficients positive in a pure slice also covers both endpoints.
      if all(b.get(tuple(ex)+(k,),0)>0 for k in range(ldeg+1)):strict.append(j)
    rows.append(dict(simplex=i,negative_count=neg,finite_vertices=finite,strict_vertices=strict,certified=not neg and finite==strict))
   record=dict(event=m['event'],s=m['s'],cutoff=cutoff,charts=rows,all_certified=all(r['certified'] for r in rows));records.append(record);print(m['event'],m['s'],str(cutoff),record['all_certified'],flush=True)
 result=dict(scope='Necessary upper-bound candidates from NU-NX>0; independent model/geometry audit pending',elapsed_seconds=time.monotonic()-start,records=records)
 (ROOT/'experiments/round40'/args.output).write_text(json.dumps(result,default=str,indent=2,sort_keys=True)+'\n')
if __name__=='__main__':main()
