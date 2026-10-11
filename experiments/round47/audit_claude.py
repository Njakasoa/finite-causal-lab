"""Exact audit of selected analytical claims in Claude47, not its execution claims."""
from fractions import Fraction as F
from pathlib import Path
import argparse,json,signal,sys,time
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'experiments/round45_planar'))
from planar_model import build,plus,times,scaled,variable,constant
from stationarity import parameters,soft_masses,matrix

def residual_identity():
    o=build(1,'low');lam=variable(4);one=constant(1)
    a=[one,one,lam,{},one];u=[{},scaled(lam,-1),{},one,{}]
    dot=lambda x,y:plus(*(times(i,j) for i,j in zip(x,y)))
    ma=[dot(r,a) for r in o['M']];mu=[dot(r,u) for r in o['M']]
    k00,k01,k11=dot(a,ma),dot(a,mu),dot(u,mu);d0,d1=dot(a,o['b']),dot(u,o['b'])
    D=plus(times(k00,k11),scaled(times(k01,k01),-1))
    NX=plus(times(k11,d0),scaled(times(k01,d1),-1));NU=plus(times(k00,d1),scaled(times(k01,d0),-1));N=plus(times(d0,NX),times(d1,NU))
    def derivative(p):return {k[:4]+(k[4]-1,k[5]):v*k[4] for k,v in p.items() if k[4]}
    C=plus(times(derivative(N),D),scaled(times(N,derivative(D)),-1))
    v=[plus(times(x,NX),times(y,NU)) for x,y in zip(a,u)]
    R=[plus(dot(row,v),scaled(times(b,D),-1)) for row,b in zip(o['M'],o['b'])]
    tau=o['tau'];Mt=[[{} for _ in range(5)] for _ in range(5)];Me=[[{} for _ in range(5)] for _ in range(5)]
    for i,j,sgn in [(0,1,-1),(2,3,-1),(0,4,1)]:Mt[i][j]=Mt[j][i]=scaled(tau,sgn)
    Me[0][0]=scaled(tau,-2);Me[0][4]=Me[4][0]=tau
    e=[scaled(lam,-1),{},one,{},{}]
    for i in range(5):
        cleared=plus(times(tau,NX,R[i]),times(R[1],dot(Mt[i],v)),scaled(times(plus(R[1],R[4]),dot(Me[i],v)),-1))
        assert not plus(scaled(cleared,2),times(tau,C,e[i]))
    return 5

def solve(M,b):
    A=[row[:]+[v] for row,v in zip(M,b)]
    for i in range(len(b)):
        j=next(j for j in range(i,len(b)) if A[j][i]);A[i],A[j]=A[j],A[i];z=A[i][i];A[i]=[v/z for v in A[i]]
        for j in range(len(b)):
            if j!=i:z=A[j][i];A[j]=[v-z*w for v,w in zip(A[j],A[i])]
    return [r[-1] for r in A]

def pivots(M):
    A=[r[:] for r in M];out=[]
    for k in range(len(A)):
        z=A[k][k];out.append(z)
        if z<=0:return out
        for i in range(k+1,len(A)):
            for j in range(k+1,len(A)):A[i][j]-=A[i][k]*A[k][j]/z
    return out

def profile():
    p=parameters(37,43,9,31,1);s=soft_masses(p,'1000','A<B','low',6)
    assert s['weights']==list(map(F,['40/1591','18/37','64/43','1088/1591','159/1591','8/37']))
    v0=3*(2*p['f']+p['g'])-3;assert v0==F(941,1591)
    P=[(F(t,1591),F(m,1591)) for t,m in [(0,534),(0,941),(688,253),(688,0),(534,0)]]
    # Enumerate intersections of every pair of the six half-space boundaries.
    al,ro,als,rhs=(p[k] for k in ('alpha','rho','alpha_s','rho_s'))
    bounds=[(F(1),F(0),max(F(0),2*ro+2*als-2)),(-F(1),F(0),-min(2*ro,2*als)),(F(0),F(1),F(0)),(F(0),-F(1),-rhs),(F(1),F(1),v0+rhs-1),(-F(1),-F(1),-v0)]
    found=set()
    for i,(a,b,c) in enumerate(bounds):
        for d,e,f in bounds[i+1:]:
            det=a*e-b*d
            if det:
                t,m=(c*e-b*f)/det,(a*f-c*d)/det
                if all(aa*t+bb*m>=cc for aa,bb,cc in bounds):found.add((t,m))
    assert found==set(P)
    rows=[]
    for theta,m in P:
        eta=v0-m-theta;M,b,cells=matrix(p,'1000',s,theta=theta,eta=eta)
        assert all(isinstance(x,F) for row in M for x in row) and all(isinstance(x,F) for x in b)
        assert min(c['weight'] for c in cells)>=0
        ld=pivots(M);assert len(ld)==5 and min(ld)>0
        x,y,z,u,w=solve(M,b);g=[2*p['t1']*(x*y-x*x+z*u),2*p['t1']*x*(w-x)]
        cut=[g[0]*(t-theta)+g[1]*(mm-m) for t,mm in P]
        rows.append(dict(theta=str(theta),m=str(m),LDL_pivots=list(map(str,ld)),gradient=list(map(str,g)),minimum_vertex_cut=str(min(cut)),single_point_exclusion=any(g) and min(cut)>=0))
    return dict(profile=[37,43,9,31,1],soft_masses=list(map(str,s['weights'])),polygon=[list(map(str,v)) for v in P],vertices=rows,scope='Five prescribed vertices only. Positive definiteness for this polygon follows by convexity; no PD assertion for all parameter profiles.')

def main():
    signal.alarm(550);start=time.monotonic();p=argparse.ArgumentParser();p.add_argument('--output',type=Path,default=Path(__file__).with_name('claude_verification.json'));args=p.parse_args()
    result=dict(status='PASS',residual_identities=residual_identity(),profile=profile(),scope='Analytical formulas independently checked. Claimed Claude files/executions absent and not accepted as evidence.',elapsed_seconds=time.monotonic()-start)
    args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n');print(json.dumps(result,sort_keys=True))
if __name__=='__main__':main()
