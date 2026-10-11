"""Exact CP/PB realization of the rejected algebraic diagnostic, not an optimum."""
from fractions import Fraction as F
from pathlib import Path
import argparse,json,time
HERE=Path(__file__).resolve().parent

def fractional(x):return x-(x.numerator//x.denominator)
def check(q):
 m,T,r=13,3,8;l=m-r;k,h=divmod(T*r,m);c=m-h;A=c*q+r*(k+1-T)
 fl=fractional(F((T-k)*A,T*l));fh=fractional(F(k*A,T*r));K=l*fl+r*fh
 assert K.denominator==1
 high_total=T*r*fh;assert high_total.denominator==1
 b,e=divmod(int(high_total),T);groups=(T-e,e);sizes=[[l-int(K)+j,int(K)-j,r-j,j]for j in (b,b+1)]
 assert groups==(2,1)and sizes==[[2,3,7,1],[3,2,6,2]]
 assert fl==F(8,15)and fh==F(1,6)
 return dict(parameters=[m,T,r,q],l=l,k=k,c=c,h=h,groups=groups,category_sizes=sizes,fL=str(fl),fH=str(fh),laboratory_profile=[5,8,3,1,1])
if __name__=='__main__':
 start=time.monotonic();p=argparse.ArgumentParser();p.add_argument('--output',type=Path,default=HERE/'ig_realization.json');args=p.parse_args();d=check(6)
 try:check(7)
 except AssertionError:pass
 else:raise AssertionError('wrong class accepted')
 d.update(status='PASS',scope='Actual IG/CP canonical profile realizing the algebraic diagnostic rejected by negative soft slack; not a globally optimal irrational witness.',mutations_rejected=['wrong CP class q7'],elapsed_seconds=time.monotonic()-start);args.output.write_text(json.dumps(d,indent=2)+'\n');print(json.dumps(d,indent=2))
