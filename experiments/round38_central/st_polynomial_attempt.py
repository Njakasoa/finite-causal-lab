"""Attempt C-2B(1-lambda)Q>0, with full singleton stationarity Q>=0."""
import argparse,json,signal
from fractions import Fraction as F
from pathlib import Path
from time import monotonic
import polynomial_attempt as p


def substitute_lambda(poly,orientation):
 t,z=p.X(1),p.X(4);q=p.add(p.C(1),t)
 L,R=(q,p.C(1)) if orientation==0 else (p.C(1),q)
 P=p.add(p.scale(L,4),R);numer=p.add(L,R,p.scale(p.mul(L,z),3))
 degree=max(k[-1] for k in poly);powersP=[p.power(P,i) for i in range(degree+1)];powersN=[p.power(numer,i) for i in range(degree+1)]
 result={}
 for exponent,coefficient in poly.items():
  j=exponent[-1];key=exponent[:-1]+(0,)
  term=p.mul({key:coefficient},powersP[degree-j],powersN[j])
  for e,value in term.items():result[e]=result.get(e,F(0))+value
 return p.clean(result),degree


def build(sign,orientation,triangle,multiplier=F(2),mode="linear"):
 critical,aa,bb=p.build(sign,orientation,triangle,details=True)
 t,z=p.X(1),p.X(4);q=p.add(p.C(1),t)
 L,R=(q,p.C(1)) if orientation==0 else (p.C(1),q)
 norm=p.scale(p.mul(p.add(L,R),L,L,R,R),9)
 Dnumer=p.add(p.scale(p.mul(L,z),6),p.mul(p.sub(p.scale(L,2),R),p.sub(p.C(1),z)))
 Q=p.sub(p.scale(p.mul(Dnumer,norm,bb),2),p.scale(p.mul(L,aa),3))
 H=p.sub(p.scale(p.mul(L,critical),3),p.scale(p.mul(bb,p.sub(p.C(1),z),Q),multiplier)) if mode=="linear" else p.sub(p.scale(p.mul(L,z,critical),3),p.scale(p.mul(bb,p.power(p.sub(p.C(1),z),2),Q),multiplier))
 return substitute_lambda(H,orientation)


def main():
 signal.alarm(570);parser=argparse.ArgumentParser();parser.add_argument('--minimum-size',type=int,default=15);parser.add_argument('--lambda-degree',type=int,default=8);parser.add_argument('--simplex-degree',type=int,default=4);parser.add_argument('--single',action='store_true');parser.add_argument('--mode',choices=['linear','squared'],default='linear');parser.add_argument('--multiplier',type=F,default=F(2));parser.add_argument('--sign',type=int,choices=[-1,1]);parser.add_argument('--orientation',type=int,choices=[0,1]);parser.add_argument('--triangle',type=int,choices=range(4));parser.add_argument('--output',type=Path,default=Path(__file__).with_suffix('.json'));args=parser.parse_args();started=monotonic();rows=[]
 for sign in ([args.sign] if args.sign is not None else [-1,1]):
  for orientation in ([args.orientation] if args.orientation is not None else [0,1]):
   for triangle in ([args.triangle] if args.triangle is not None else range(4)):
    poly,ld=build(sign,orientation,triangle,args.multiplier,args.mode);degrees,coeffs,count=p.convert(p.shift(poly,args.minimum_size),args.lambda_degree,args.simplex_degree)
    bad=[(list(k),str(v)) for k,v in sorted(coeffs.items()) if v<0]
    item={'s':sign,'orientation':orientation,'triangle':triangle,'terms':len(poly),'degrees':list(degrees),'lambda_clearing_power':ld,'negative_count':len(bad),'negative':bad[:20],'minimum':str(min(coeffs.values())),'coefficient_count':count};rows.append(item);print(sign,orientation,triangle,len(poly),degrees,len(bad),flush=True)
    if args.single:break
   if args.single:break
  if args.single:break
 result={'status':'ATTEMPT','scope':'unverified symbolic combination with full ST inequality','minimum_size':args.minimum_size,'lambda_degree':args.lambda_degree,'simplex_degree':args.simplex_degree,'multiplier':str(args.multiplier),'mode':args.mode,'rows':rows,'elapsed_seconds':monotonic()-started};args.output.write_text(json.dumps(result,sort_keys=True,indent=2)+'\n');print('seconds',result['elapsed_seconds'],flush=True)

if __name__=='__main__':main()
