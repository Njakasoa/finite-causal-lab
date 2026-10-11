"""Generic independent transport checks of Claude41 A and C; no exclusion."""
from pathlib import Path
from fractions import Fraction as F
import argparse, json, signal, sys, time
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'experiments/round40_central'))
from line_symbolic import full_model
from polynomial_exact import constant, variable, plus, times, scaled

def monomial(index, exponent):
    key=[0]*5;key[index]=exponent
    return {tuple(key):F(1)}

def check(s,event):
    model=full_model(s,'low','A<B',event)
    al,ro,p,q,lam=[variable(i) for i in range(5)]
    one=constant(1);t=plus(p,q)
    l=monomial(2,-1);r=monomial(3,-1)
    a=times(al,l);b=times(ro,r)
    T=scaled(plus(l,r),F(1,3))
    t1=scaled(plus(scaled(l,2),scaled(r,-1)),F(1,3))
    t2=scaled(plus(scaled(r,2),scaled(l,-1)),F(1,3))
    als=plus(al,scaled(p,-s));rhs=plus(ro,scaled(q,s))
    f=plus(al,scaled(p,F(-s,3)));g=plus(ro,scaled(q,F(s,3)))
    A=plus(a,scaled(b,-1),constant(-s));B=plus(rhs,scaled(al,-2))
    omega={} if event=='zero' else scaled(plus(al,scaled(ro,3),scaled(q,s),constant(-1)),2)
    C=plus(scaled(q,2),scaled(p,-1));H=plus(scaled(p,2),scaled(q,-1))
    kap=plus(scaled(times(C,plus(one,scaled(ro,-1),scaled(als,-1))),2),scaled(times(H,plus(al,rhs)),2))
    An=times(p,q,A);v=[p,An,times(ro,p),scaled(times(als,q),-1)]
    w=[constant(2),B,scaled(ro,2),scaled(als,-1)]
    arrow=[[{} for _ in range(4)] for _ in range(4)]
    arrow[0][0]=scaled(times(t,plus(scaled(p,3),t)),6)
    arrow[0][1]=scaled(times(t,kap),-3)
    arrow[0][2]=plus(scaled(times(t,ro,p),36),scaled(times(t,H,omega),-3))
    arrow[0][3]=scaled(times(t,t,als),-6)
    arrow[1][1]=scaled(times(t,plus(kap,C)),6)
    arrow[2][2]=scaled(times(t,ro,p),36)
    arrow[3][3]=scaled(times(t,als,q),18)
    for i in range(4):
        for j in range(i):arrow[i][j]=arrow[j][i]
    indices=((1,),(0,4),(2,),(3,))
    project=lambda mat:[[plus(*[mat[i][j] for i in I for j in J]) for J in indices] for I in indices]
    M=project(model['M']);Mt=project(model['Mt'])
    for i in range(4):
        for j in range(i,4):
            assert M[i][j]==plus(arrow[i][j],scaled(times(v[i],v[j]),-18),scaled(times(t,t,w[i],w[j]),-2)),('A',s,event,i,j)
    # Gamma numerator in the verified normalization L=9pq(p+q).
    gamma=[plus(scaled(times(t,H),-6),scaled(times(p,p),18),scaled(times(t,t),-4)),
           plus(scaled(times(p,t),18),scaled(times(p,An),18),scaled(times(t,t,B),-2)),
           plus(scaled(times(p,p,ro),18),scaled(times(t,t,ro),-4)),
           plus(scaled(times(p,q,als),-18),scaled(times(t,t,als),2)),
           scaled(times(p,t,plus(one,scaled(g,-1))),-9)]
    norm=scaled(times(p,q,t),9)
    # C multiplied by rho*alphaS: residual identity, without assuming stationarity.
    ca=times(ro,als)
    rhs0=[plus(scaled(times(ca,plus(times(r,T),times(t1,t2))),-2),times(als,T,t2,omega)),
          scaled(times(ca,r,t1),2),scaled(times(ca,r,T),-4),scaled(times(ca,r,l),-2),
          times(ca,r,plus(l,r,scaled(a,-1),scaled(b,-1)))]
    rhs1=[{},{},times(ro,t1,r),times(als,t1,T),{}]
    bp=[scaled(times(t,plus(*[model['b'][i] for i in I])),3) for I in indices]
    for theta_degree,rhs_coeff,mat in [(0,rhs0,M),(1,rhs1,Mt)]:
        rz=mat[2]+([scaled(bp[2],-1)] if theta_degree==0 else [{}])
        ru=mat[3]+([scaled(bp[3],-1)] if theta_degree==0 else [{}])
        for j in range(5):
            lhs=times(t1,ca,gamma[j]) if theta_degree==0 else {}
            difference=plus(lhs,scaled(times(norm,rhs_coeff[j]),-1),scaled(times(r,ro,ru[j]),-1),scaled(times(T,als,rz[j]),-1))
            assert not difference,('C',s,event,theta_degree,j,difference)
    return dict(s=s,event=event,arrow_identities=10,gamma_residual_identities=10)

def main():
    signal.alarm(550);start=time.monotonic()
    parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,default=Path(__file__).with_name('identity_verification.json'));args=parser.parse_args()
    rows=[check(s,event) for event in ('zero','p00') for s in (-1,1)]
    result=dict(status='PASS',records=rows,generic_identities=80,
                scope='A and C only; C holds modulo two stationarity rows, not for arbitrary xi/theta',
                elapsed_seconds=time.monotonic()-start)
    args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps(result))
if __name__=='__main__':main()
