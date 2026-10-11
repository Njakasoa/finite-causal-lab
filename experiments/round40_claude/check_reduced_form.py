"""Exact generic check of Claude R2 after correcting omega for price zero."""
from pathlib import Path
import argparse,json,signal,sys,time
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT/'experiments/round40_central'))
from line_symbolic import full_model
from polynomial_exact import variable,constant,plus,times,scaled

def formula(s,event):
 al,ro,p,q,lam=[variable(i) for i in range(5)];one=constant(1)
 t=plus(p,q);C=plus(scaled(q,2),scaled(p,-1));H=plus(scaled(p,2),scaled(q,-1))
 als=plus(al,scaled(p,-s));rhs=plus(ro,scaled(q,s))
 An=plus(times(al,q),scaled(times(ro,p),-1),scaled(times(p,q),-s));B=plus(rhs,scaled(al,-2))
 omega={} if event=='zero' else scaled(plus(al,scaled(ro,3),scaled(q,s),constant(-1)),2)
 kap=plus(scaled(times(C,plus(one,scaled(ro,-1),scaled(als,-1))),2),scaled(times(H,plus(al,rhs)),2))
 Q=plus(times(C,C),scaled(times(C,H),3),times(H,H))
 common=plus(scaled(times(p,An),18),scaled(times(t,t,B),4))
 M=[[{} for _ in range(4)] for _ in range(4)]
 M[0][0]=scaled(Q,2);M[0][1]=plus(scaled(times(t,kap),-3),scaled(common,-1))
 M[0][2]=plus(scaled(times(ro,plus(times(C,C),scaled(times(C,H),6),scaled(times(H,H),4))),2),scaled(times(t,H,omega),-3))
 M[0][3]=scaled(times(Q,als),2)
 M[1][1]=plus(scaled(times(t,C,plus(constant(3),scaled(ro,-2),scaled(als,-2))),6),scaled(times(t,H,plus(al,rhs)),12),scaled(times(An,An),-18),scaled(times(t,t,B,B),-2))
 M[1][2]=scaled(times(ro,common),-1)
 M[1][3]=times(als,plus(scaled(times(q,An),18),scaled(times(t,t,B),2)))
 M[2][2]=plus(scaled(times(ro,p,t),36),scaled(times(ro,ro,p,p),-18),scaled(times(ro,ro,t,t),-8))
 M[2][3]=times(ro,als,plus(scaled(times(p,q),18),scaled(times(t,t),4)))
 M[3][3]=plus(scaled(times(q,t,als),18),scaled(times(q,q,als,als),-18),scaled(times(t,t,als,als),-2))
 for i in range(4):
  for j in range(i):M[i][j]=M[j][i]
 K11=plus(scaled(times(Q,plus(lam,scaled(als,-1)),plus(lam,scaled(als,-1))),2),scaled(times(q,t,als,plus(one,scaled(als,-1))),18))
 # R4 first identity, multiplied by rho*9pq(p+q).
 q00=plus(constant(2),scaled(ro,-2),scaled(als,-2))
 first=[scaled(times(t,H,plus(omega,scaled(ro,-2))),3),
        scaled(times(t,ro,plus(times(C,q00),scaled(times(H,plus(al,rhs)),2))),-3),
        plus(scaled(times(p,t,ro,plus(one,scaled(ro,-1))),-36),scaled(times(t,H,omega,ro),-3)),
        scaled(times(t,t,ro,als),-6)]
 first_constant=scaled(times(p,t,ro,plus(one,scaled(ro,-1))),18)
 theta_first=[{},scaled(times(t,C,ro),-3),{},scaled(times(t,C),3)]
 # R4 row-w identity after multiplication by 9pq(p+q).
 gamma=[plus(scaled(times(t,H),-6),scaled(times(p,p),18),scaled(times(t,t),-4)),
        plus(scaled(times(p,t),18),scaled(times(p,An),18),scaled(times(t,t,B),-2)),
        plus(scaled(times(p,p,ro),18),scaled(times(t,t,ro),-4)),
        plus(scaled(times(p,q,als),-18),scaled(times(t,t,als),2))]
 v0=plus(scaled(al,4),scaled(q00,-1),rhs,constant(-1))
 last=[times(rhs,x) for x in gamma];last[1]=plus(last[1],scaled(times(t,C,v0),-3))
 last_constant=scaled(times(rhs,p,t,plus(constant(3),scaled(ro,-3),scaled(q,-s))),-3)
 return M,K11,(first,first_constant,theta_first,last,last_constant)

def main():
 signal.alarm(550);parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,default=ROOT/'experiments/round40_claude/reduced_form_verification.json');args=parser.parse_args();start=time.monotonic();rows=[]
 for event in ('zero','p00'):
  for s in (-1,1):
   model=full_model(s,'low','A<B',event);M,K11,r4=formula(s,event)
   indices=((1,),(0,4),(2,),(3,));projected=[[plus(*[model['M'][i][j] for i in I for j in J]) for J in indices] for I in indices]
   differences=[(i,j) for i in range(4) for j in range(i,4) if M[i][j]!=projected[i][j]]
   ro=variable(1);total=plus(variable(2),variable(3));first,fc,ft,last,lc=r4
   first_actual=[plus(*[times(ro,model['M'][1][i]) for i in I],*[scaled(model['M'][2][i],-1) for i in I]) for I in indices]
   theta_actual=[plus(*[times(ro,model['Mt'][1][i]) for i in I],*[scaled(model['Mt'][2][i],-1) for i in I]) for I in indices]
   last_actual=[plus(*[model['M'][4][i] for i in I]) for I in indices]
   r4_ok=(first==first_actual and ft==theta_actual and fc==scaled(times(total,plus(model['b'][2],scaled(times(ro,model['b'][1]),-1))),3) and last==last_actual and lc==scaled(times(total,model['b'][4]),-3))
   row=dict(event=event,s=s,matrix_mismatches=differences,k11_identity=K11==model['K'][1][1],r4_identities=r4_ok);rows.append(row);print(row,flush=True)
 result=dict(status='PASS' if all(not r['matrix_mismatches'] and r['k11_identity'] and r['r4_identities'] for r in rows) else 'FORMULA_REJECTED',scope='Generic corrected R2 and R4 only, no R3 singular-case or exclusion claim',normalization='9pq(p+q) Psi',records=rows,elapsed_seconds=time.monotonic()-start)
 args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
if __name__=='__main__':main()
