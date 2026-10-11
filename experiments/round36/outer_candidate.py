"""One exact exploratory IG class; no numerical solver or optimality assertion."""
from fractions import Fraction as F
from pathlib import Path
import json,signal

def matrix(tau,parameters=(8,5,3,1,1)):
    l,r,a,b,s=map(F,parameters);m=l+r
    alpha,rho,als,rhs=a/l,b/r,(a-s)/l,(b+s)/r
    f,g=(a-s/3)/l,(b+s/3)/r
    t1,t2=(2*l-r)/3,(2*r-l)/3
    taup=max(F(0),4*rho+als-1);nu=4*alpha-tau;nup=4*rho-taup
    cells=[]
    def add(layer,As,S,weight):
        counts=[F(0)]*8
        for i in As:counts[i]+=1
        counts[4+S]+=1
        cells.append((layer,counts,weight*(t1 if layer==1 else t2)))
    for I,J,K,v in [(1,0,0,tau),(0,1,0,2-tau-2*als),(0,0,1,2-tau-2*rho),(0,1,1,tau+2*rho+2*als-2)]:add(1,[I,2+J],K,v)
    for n,L,v in [(0,0,1-nu-rhs),(1,0,nu),(0,1,rhs)]:add(1,[1]*n+[0]*(2-n),2+L,v)
    for I,J,K,v in [(0,0,0,2-2*alpha-taup-2*rhs),(1,0,0,2*alpha),(0,1,0,taup),(0,0,1,2*rhs)]:add(2,[I,2+J],2+K,v)
    for n,L,v in [(0,0,1-nup-als),(1,0,nup),(0,1,als)]:add(2,[3]*n+[2]*(2-n),L,v)
    raw=[(0,0,0,0,0),(1,0,0,0,0),(0,1,0,0,0),(0,1,1,0,0),(0,0,0,0,0),(0,0,0,1,0),(0,0,0,0,0),(0,0,0,0,1)]
    pop=[2*(l-a),2*a,2*(r-b),2*b,l-a+s,a-s,r-b-s,b+s]
    assert [sum(v*co[i]for layer,co,v in cells)for i in range(8)]==pop
    M=[[F(0)]*5 for _ in range(5)]
    def outer(vec,scale):
        for i in range(5):
            for j in range(5):M[i][j]+=scale*vec[i]*vec[j]
    for row,n in zip(raw,pop):outer(row,3*n)
    for layer,counts,weight in cells:outer([sum(counts[j]*raw[j][i]for j in range(8))for i in range(5)],-weight)
    U=(a,r,b,-(a-s),-(b+s));V=(-2*r*a,2*r*l,2*l*b,-r*(a-s),l*(b+s))
    outer(U,-2/m);outer(V,-2*m/(9*l*l*r*r))
    linear=[2*a*(1-f),-2*s/3,2*b*(1-g),(a-s)*(1-f),(b+s)*(1-g)]
    return M,linear,cells

def solve(M,b):
    A=[list(row)+[v]for row,v in zip(M,b)]
    for j in range(len(b)):
        pivot=next(i for i in range(j,len(b))if A[i][j]);A[j],A[pivot]=A[pivot],A[j]
        c=A[j][j];A[j]=[v/c for v in A[j]]
        for i in range(len(b)):
            if i!=j:
                c=A[i][j];A[i]=[a-c*b for a,b in zip(A[i],A[j])]
    return [row[-1]for row in A]

def run():
    rows=[]
    for tau in map(F,('11/10','6/5','13/10','7/5','3/2')):
        M,b,cells=matrix(tau);p=solve(M,b);x,y,z,u,w=p
        rows.append(dict(tau=str(tau),potential=list(map(str,p)),energy=str(sum(a*c for a,c in zip(b,p))),quadric=str(x*y+z*u),x_minus_z=str(x-z),x_minus_u=str(x-u),feasible=all(v>=0 for l,c,v in cells)))
    return dict(schema='finite-causal/outer-candidate/v1',parameters=dict(m=13,T=3,r=5,q_residue=39,q_modulus=60),scope='exact exploration, no global optimality claim',samples=rows)
if __name__=='__main__':
    signal.alarm(470)
    result=run();Path(__file__).with_name('candidate.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n');print(json.dumps(result,indent=2))
