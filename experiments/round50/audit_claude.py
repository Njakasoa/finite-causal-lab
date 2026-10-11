"""Audit selected manual Claude50 identities; reject the missing lambda factor."""
from pathlib import Path
from fractions import Fraction as F
import argparse,json,signal,sys,time
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'experiments/round50_scalar'))
from scalar_model import source,plus,times,scaled,variable,constant,diff,evaluate

def endpoint(poly):
 out={}
 for k,v in poly.items():
  j=k[:4]+(0,);out[j]=out.get(j,F(0))+v
 return {k:v for k,v in out.items() if v}
def audit(s):
 al,r,p,q,la=[variable(i) for i in range(5)];one=constant(1);T=plus(p,q);f=plus(al,scaled(p,F(-s,3)));g=plus(r,scaled(q,F(s,3)));als=plus(al,scaled(p,-s));rs=plus(r,scaled(q,s));om=plus(one,scaled(la,-1));beta=plus(one,scaled(times(la,la),-1));P=plus(beta,la);d=plus(g,scaled(f,-1));v0=plus(scaled(al,6),scaled(r,3),scaled(p,-2*s),scaled(q,s),constant(-3));v2=plus(scaled(r,4),als,constant(-3));sig1=plus(r,als);sig2=plus(al,rs);m=source(s)
 fm=times(f,plus(one,scaled(f,-1)));gn=times(g,plus(one,scaled(g,-1)))
 B=plus(scaled(times(q,T,plus(constant(2),la),fm),9),scaled(times(p,T,plus(one,scaled(la,2)),gn),9),scaled(times(p,q,T,om,plus(one,scaled(la,-1),scaled(f,-1),scaled(g,-1))),6*s))
 A1=scaled(times(T,T,plus(one,scaled(times(d,d),-1))),18)
 B1=scaled(times(T,plus(times(q,fm),times(p,gn))),27)
 Bp1=plus(scaled(times(T,plus(times(q,fm),scaled(times(p,gn),2))),9),scaled(times(p,q,T,plus(f,g)),6*s))
 Ap1=scaled(times(T,plus(times(q,plus(constant(3),al,scaled(r,-5),scaled(q,-s))),times(p,plus(scaled(r,-2),scaled(al,4),scaled(p,-2*s))),times(T,d,plus(constant(4),scaled(r,-2),als)))),12)
 assert m['B']==B and endpoint(m['A'])==A1 and endpoint(m['B'])==B1 and endpoint(diff(m['B']))==Bp1 and endpoint(diff(m['A']))==Ap1
 L1=plus(scaled(times(plus(one,scaled(sig1,-1)),plus(one,beta),plus(one,beta)),2),scaled(times(sig1,P,P),2),one,scaled(v0,3))
 L2=plus(scaled(times(plus(one,scaled(sig2,-1)),P,P),2),scaled(times(sig2,plus(one,P),plus(one,P)),2),times(plus(one,scaled(v2,-1)),plus(scaled(beta,2),la),plus(scaled(beta,2),la)),scaled(times(v2,P,P),4))
 D=plus(scaled(times(q,al),6),scaled(times(p,plus(one,scaled(r,-1)),beta,beta),6),scaled(times(p,r,P,P),6),scaled(times(q,als,la,la),3),scaled(times(p,rs),3))
 U=times(om,plus(times(q,plus(al,scaled(p,-s))),p,scaled(times(p,r),-1),times(p,la)))
 omega=plus(scaled(beta,2),scaled(al,-2),rs,times(plus(scaled(r,2),scaled(als,-1)),la))
 A=plus(scaled(times(T,D),9),scaled(times(T,plus(scaled(q,2),scaled(p,-1)),L1),-3),scaled(times(T,plus(scaled(p,2),scaled(q,-1)),L2),-3),scaled(times(U,U),-18),scaled(times(T,T,omega,omega),-2))
 assert A==m['A']
 # The claimed reconstruction omitted lambda in R3-R4=2t2*kappa*X*lambda.
 v=[one,beta,la,la,one];tau=[scaled(times(la,la),-1),one,la,la,constant(-1)];eps=[one,{}, {},{},constant(-1)];kap=[{}, {},la,scaled(la,-1),{}];tangent=[{},scaled(la,-2),one,one,{}]
 dot=lambda a,b:plus(*(times(x,y) for x,y in zip(a,b)))
 for z in (tau,eps,kap):assert not dot(z,v) and not dot(z,tangent)
 actual=plus(kap[2],scaled(kap[3],-1));assert actual==scaled(la,2) and actual!=constant(2)
 return dict(s=s,scalar_identities=6,orthogonality_identities=6,missing_lambda_error_detected=True)
def main():
 signal.alarm(120);start=time.monotonic();p=argparse.ArgumentParser();p.add_argument('--output',type=Path,default=HERE/'claude_verification.json');args=p.parse_args();rows=[audit(s) for s in (-1,1)]
 m=source(-1);pt=(F(1,4),F(3,4),F(1,4),F(1,4),F(1));scale=9*pt[2]*pt[3]*(pt[2]+pt[3]);values={k:str(evaluate(poly,pt)/scale) for k,poly in [('A',m['A']),('B',m['B']),('A_prime',diff(m['A'])),('B_prime',diff(m['B']))]};assert values==dict(A='128/9',B='16/3',A_prime='28/3',B_prime='2')
 result=dict(status='PASS',records=rows,polynomial_identities=24,endpoint_profile=values,detected_errors=['Missing lambda in 2t2*kappa*X reconstruction and the related z_A combination. Correct factor is 2t2*kappa*X*lambda.'],scope='Selected exact identities only. No universal exclusion or scalar-certificate impossibility imported; asymptotic/manual decimals not used.',elapsed_seconds=time.monotonic()-start)
 args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n');print(json.dumps(result,sort_keys=True))
if __name__=='__main__':main()
