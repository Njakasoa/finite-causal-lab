"""Exact diagnostic of the y=0 rare/rare projection; finite evidence only."""
from fractions import Fraction as F
from pathlib import Path
import json,signal
from outer_candidate import matrix,solve
HERE=Path(__file__).resolve().parent

def projected(parameters):
    l,r,a,b,s=map(F,parameters);m=l+r
    f=(a-s/3)/l;g=(b+s/3)/r;K=l*f+r*g
    A=2*m-3*K;B=3*l*r-m*(r*f+l*g);D=3*l*r*A*B-2*m**3*s*s
    C1=6*s*l*r*(g-f)*(m*K-(l*l-l*r+r*r))/D
    C2=m*(g-f)*(3*l*r*A*(1-f-g)-2*m*s*s)/D
    x=(1-f)/2+C1/4-r*C2/2;z=(1-g)/2+C1/4+l*C2/2
    u=(1-f)/2-C1/2-r*C2/2;w=(1-g)/2-C1/2+l*C2/2
    return [x,F(0),z,u,w],dict(A=A,B=B,D=D,C1=C1,C2=C2)

def check(row):
    l,r,a,b,s=map(F,row['parameters']);alpha=a/l;rho=b/r;als=(a-s)/l;rhs=(b+s)/r
    L1=max(F(0),4*alpha+rhs-1);U1=min(4*alpha,2-2*rho-2*als)
    L2=max(F(0),4*rho+als-1);U2=min(4*rho,2-2*alpha-2*rhs)
    assert L1<=U1 and L2<=U2
    M,bvec,c=matrix(U1,row['parameters'])
    # Replace the hard square switch by a no-cooccurrence cube at the V corner.
    t=U1+2*rho+2*als-2
    M[2][3]+=(2*l-r)*t/3;M[3][2]+=(2*l-r)*t/3
    p,co=projected(row['parameters'])
    ids=(0,2,3,4);direct=solve([[M[i][j]for j in ids]for i in ids],[bvec[i]for i in ids])
    assert direct==[p[i]for i in ids]
    low=sum(M[1][j]*p[j]for j in range(5))-bvec[1]
    high=low+(2*l-r)*p[0]*(U1-L1)/3+(2*r-l)*p[2]*(U2-L2)/3
    return dict(parameters=row['parameters'],q_class=row['q_class'],projection=list(map(str,p)),coefficients={k:str(v)for k,v in co.items()},intervals=[[str(L1),str(U1)],[str(L2),str(U2)]],residual_range=[str(low),str(high)],positive_gaps=all(p[i]>0 for i in ids),y_equation_feasible=low<=0<=high)
if __name__=='__main__':
    signal.alarm(470)
    rows=[json.loads(line)for line in (HERE/'boundary_search.jsonl').read_text().splitlines()]
    data=[check(row)for row in rows]
    result=dict(scope='finite diagnostic; no universal theorem',controls=len(data),nonpositive_gaps=[x for x in data if not x['positive_gaps']],infeasible_y=[x for x in data if not x['y_equation_feasible']],cases=data)
    (HERE/'v_projection.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps({k:v for k,v in result.items()if k!='cases'},indent=2))
