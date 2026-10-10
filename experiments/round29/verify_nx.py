"""Exact arithmetic control of NX; does not replace its analytical proof."""
from fractions import Fraction as F
import json

def verify():
 m,T,r,q=13,3,6,26;l=m-r;k,h=divmod(T*r,m);a=(m-h)*q+r*(k+1-T)
 dl=F((T-k)*a,T*l);dh=F(k*a,T*r);fl=dl-dl.numerator//dl.denominator;fh=dh-dh.numerator//dh.denominator
 K=l*fl+r*fh;J=T*r*fh;assert K.denominator==J.denominator==1
 b,e=divmod(int(J),T);assert e==1;jA,jS=b,b+1
 alphaA,alphaS=F(K-jA,l),F(K-jS,l);rhoA,rhoS=F(jA,r),F(jS,r)
 conditions=[rhoA+alphaS+min(1,2*alphaA),alphaA+rhoS+min(1,2*rhoA)]
 assert conditions==[F(37,42),F(20,21)] and all(x<=1 for x in conditions)
 sizes=[[l-int(K)+j,int(K)-j,r-j,j]for j in (jA,jS)];assert sizes==[[5,2,5,1],[6,1,4,2]] and min(sum(sizes,[]))>0
 assert k==1 and 0<h<m and fl!=fh and (r*fh).denominator!=1
 assert F((T-k)*(m-h)*63,T*l).denominator==F(k*(m-h)*63,T*r).denominator==1
 return dict(status='PASS',parameters=[m,T,r,q],period=63,fractions=[str(fl),str(fh)],sizes=sizes,conditions=list(map(str,conditions)),scope='arithmetic NX hypotheses only; no explicit optimum computed')
if __name__=='__main__':print(json.dumps(verify(),indent=2,sort_keys=True))
