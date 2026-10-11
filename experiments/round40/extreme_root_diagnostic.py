"""Exact root diagnostics at specified real-domain points, not universal proofs."""
from pathlib import Path
from fractions import Fraction as F
import json,signal,sys,time
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT/'experiments/round39_central'))
from extreme_gap_attempt import unpack
from stationarity import add,mul,scale,derivative,trim
from polynomial_roots import isolate,root_sign

def specialize(poly,point):
 out=[F(0)]*(1+max((k[4] for k in poly),default=0))
 for k,v in poly.items():
  for x,e in zip(point,k[:4]):v*=x**e
  out[k[4]]+=v
 return trim(out)

def main():
 signal.alarm(550);start=time.monotonic();models=json.loads((ROOT/'experiments/round40/extreme_models.json').read_text())['records'];domains=json.loads((ROOT/'experiments/round40/extreme_domains.json').read_text())['domains'];rows=[]
 for model in models:
  dom=next(d for d in domains if (d['event'],d['s'])==(model['event'],model['s']));vertices=[tuple(map(F,v)) for v in dom['vertices']];points=set(v for v in vertices if v[2]>0 and v[3]>0)
  points.update(tuple(sum(vertices[i][j] for i in simplex)/len(simplex) for j in range(4)) for simplex in dom['simplices'])
  for point in sorted(points):
   if point[2]<=0 or point[3]<=0:continue
   alpha,rho,p,q=point;K=[[specialize(unpack(v),point) for v in row] for row in model['K']];d=[specialize(unpack(v),point) for v in model['d']]
   D=add(mul(K[0][0],K[1][1]),scale(mul(K[0][1],K[0][1]),-1));NX=add(mul(K[1][1],d[0]),scale(mul(K[0][1],d[1]),-1));NU=add(mul(K[0][0],d[1]),scale(mul(K[0][1],d[0]),-1));N=add(mul(d[0],NX),mul(d[1],NU));crit=add(mul(derivative(N),D),scale(mul(N,derivative(D)),-1))
   inequalities={'D':(D,True),'NX':(NX,True),'NU':(NU,True),'NX_minus_NU':(add(NX,scale(NU,-1)),True),'MCx':(add(D,scale(NX,-6*(p+q))),False)}
   c_over_3l=(2*q-p)/(3*q);h_over_3r=(2*p-q)/(3*p)
   inequalities['STu']=(add(scale(add(NU,mul([c_over_3l,1-c_over_3l],NX)),6*(p+q)),scale(D,-1)),False)
   inequalities['STw']=(add(scale(mul([2-h_over_3r,h_over_3r],NX),6*(p+q)),scale(D,-1)),False)
   roots=[]
   if crit==[0]:status='IDENTICALLY_ZERO_CRITICAL'
   else:
    status='FINITE_POINT_DIAGNOSTIC'
    for box in isolate(crit):
     signs={name:root_sign(poly,crit,box)[0] for name,(poly,_) in inequalities.items()};violations=[name for name,(_,strict) in inequalities.items() if signs[name]<0 or strict and signs[name]==0]
     roots.append(dict(box=box,signs=signs,violations=violations,scope='No hard-mass reconstruction or global saddle certification'))
   rows.append(dict(event=model['event'],s=model['s'],point=point,status=status,critical=crit,roots=roots))
 result=dict(scope='Finite rational points of real relaxation, not necessarily integer profiles or CP classes',elapsed_seconds=time.monotonic()-start,rows=rows)
 (ROOT/'experiments/round40/extreme_root_diagnostic.json').write_text(json.dumps(result,default=str,indent=2,sort_keys=True)+'\n')
 print(json.dumps(dict(points=len(rows),roots=sum(len(r['roots']) for r in rows),violations=[x['violations'] for r in rows for x in r['roots']]),indent=2))
if __name__=='__main__':main()
