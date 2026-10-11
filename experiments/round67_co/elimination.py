"""Eliminate the affine Gt equation, retaining singular compressed cases."""
from fractions import Fraction as F
from pathlib import Path
import argparse,json,signal,time
from experiments.round62_pure_cube.universal_polynomial import Poly,variable
from experiments.round62_pure_cube.probe_universal import affine_integer,bernstein
from experiments.round64_double.strict_probe import faces
from experiments.round66_line.model import moments
from experiments.round66_line.domain import domain
HERE=Path(__file__).resolve().parent

def coefficient(poly,power):return Poly({k[:5]+(0,):c for k,c in poly.terms.items()if k[5]==power})

def eliminate(index,sign):
 m=moments(index,sign,0,0,-1);A0,A1,A2=(coefficient(m['A'],i)for i in range(3));B0,B1=(coefficient(m['B'],i)for i in range(2))
 assert not A2.derivative(4).terms and not B1.derivative(4).terms
 D=2*B0*A2-B1*A1;C=2*B1*A0-B0*A1;delta=4*A0*A2-A1*A1
 K=B0*B0*A2-B0*B1*A1+B1*B1*A0
 H=B0.derivative(4)*delta-A0.derivative(4)*D-A1.derivative(4)*C
 assert not(m['Gt']-(C-D*variable(5))).terms
 Ga0,Ga1,Ga2=(coefficient(m['Ga'],i)for i in range(3))
 assert not(Ga0*D*D+Ga1*C*D+Ga2*C*C-2*K*H).terms
 assert not(D*D+B1*B1*delta-4*A2*K).terms
 assert not(A1*D+2*A2*C-B1*delta).terms
 return dict(C=C,D=D,delta=delta,K=K,H=H)

def main():
 signal.alarm(540);started=time.monotonic();ap=argparse.ArgumentParser();ap.add_argument('--index',type=int,choices=(56,57),required=True);ap.add_argument('--sign',type=int,choices=(-1,1),required=True);args=ap.parse_args();data=domain(args.index,args.sign,0,0,-1)
 model=eliminate(args.index,args.sign);a=variable(4);polys={name:P.substitute([variable(i)if i!=4 else(1+a)*F(1,2)for i in range(6)])for name,P in model.items()if name in('D','H')}
 rows=[]
 for name,P in polys.items():
  degree=max(sum(k[:4])for k in P.terms);adegree=max(k[4]for k in P.terms);cells=[]
  for simplex in data['simplices']:
   vv=[data['vertices'][i]for i in simplex];vv+=[vv[0]]*(5-len(vv));power,scale=affine_integer(P.terms,vv,degree);co,extra=bernstein(power,degree,(adegree,0))
   negative=sum(v<0 for v in co.values());positive=sum(v>0 for v in co.values());zz,bb=(faces(co,vv,degree)if not negative else([],[]))
   cells.append({'simplex':simplex,'negative_coefficients':negative,'positive_coefficients':positive,'positive_strict':not negative and not bb,'excluded_faces':zz,'bad_faces':bb})
  rows.append({'name':name,'profile_degree':degree,'a_degree':adegree,'terms':len(P.terms),'cells':len(cells),'positive_strict_cells':sum(r['positive_strict']for r in cells),'rows':cells});print(args.index,args.sign,name,'terms',len(P.terms),'degree',degree,adegree,'passed',rows[-1]['positive_strict_cells'],'/',len(cells),flush=True)
  out={'status':'EXACT_ELIMINATION_DIAGNOSTIC_ONLY','index':args.index,'sign':args.sign,'polynomials':rows,'elapsed_seconds':time.monotonic()-started};(HERE/f'eliminate{args.index}_{args.sign}.json').write_text(json.dumps(out,indent=2,default=str)+'\n')
if __name__=='__main__':main()
