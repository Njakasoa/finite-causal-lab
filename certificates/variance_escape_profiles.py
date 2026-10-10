"""Independent fixed-profile checks, including the full 6x6 inverse equation."""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import json,signal,sys


def require(x,msg):
    if not x:raise ValueError(msg)


def verify(doc):
    require(doc['schema']==1,'schema')
    require(all(doc['parameters'][k]==v for k,v in {'m':3,'T':2,'r':1,'q_parity':'odd'}.items()),'parameter scope')
    cases=doc['cases']
    require({(c['a'],c['b']) for c in cases}=={(a,b) for a in range(-4,5) for b in range(-4,5)} and len(cases)==81,'coverage')
    escaped=0;calendars=0
    for c in cases:
        a,b=c['a'],c['b'];delta=list(map(F,[a,-a,0,b,-b,0]));B=[[F(x) for x in row] for row in c['B']];h=list(map(F,c['inverse']))
        require(len(B)==3 and all(len(row)==3 for row in B) and all(x>=0 for row in B for x in row),'matrix')
        require(B[2][2]==0 and all(B[i][2]==B[2][i]==F(1,2) for i in (0,1)),'layer one degrees')
        require(all(sum(B[i][:2])==sum(B[j][i] for j in (0,1))==F(1,2) for i in (0,1)),'layer zero degrees')
        rho=F(c['rho']);require(B[0][0]-B[0][1]==rho and abs(rho)<=F(1,2),'rho')
        require(len(h)==6 and sum(h[:3])==sum(h[3:])==0,'tangent')
        applied=[h[i]-sum(B[i][j]*h[3+j] for j in range(3)) for i in range(3)]+[h[3+j]-sum(B[i][j]*h[i] for i in range(3)) for j in range(3)]
        require(applied==delta,'inverse equation')
        E=sum(d*x for d,x in zip(delta,h));require(E==F(c['energy']),'energy')
        # Global scalar minimum: either the unrestricted square vanishes or
        # the two factors of its derivative are nonnegative from left to right.
        small,large=sorted((abs(a),abs(b)));sign=(a*b>0)-(a*b<0)
        target=-sign*min(F(small,large),F(1,2)) if large else F(0)
        require(rho==target,'global minimizer')
        expected=2*large*large if 2*small<=large else F(8,3)*(small*small+large*large-small*large)
        require(E==expected,'piecewise energy')
        face=F(c['face_rho']);require(face==(-F(sign,2) if sign else target),'minimum variance face')
        EV=2*(a*a+b*b+2*face*a*b)/(1-face*face)
        require(EV==F(c['face_energy']),'face energy')
        V=sum(B[i][j]*(delta[i]+delta[3+j])**2 for i in range(3) for j in range(3))
        VF=2*(a*a+b*b)+4*face*a*b
        require(V==F(c['variance']) and VF==F(c['face_variance']),'variance')
        escape=bool(small and 2*small<large)
        require((V>VF and E<EV)==escape,'strict escape classification')
        if escape:
            require(EV-E==F(2,3)*(large-2*small)**2 and V-VF==2*small*(large-2*small),'strict gaps')
            escaped+=1
        q0=c['q0'];seed=c['seed'];period=c['period'];H=[[1,0,1],[0,1,1],[1,1,0]]
        require(q0>=13 and q0%2==1 and period>0 and period%2==0,'arithmetic')
        require(all((period*v).denominator==1 for row in B for v in row),'integer block')
        for u in (0,1,2):
            for v in range(period//2):
                q=q0+u*period+2*v
                A=[[F(seed[i][j])+v*H[i][j]+u*period*B[i][j] for j in range(3)] for i in range(3)]
                require(all(x>=0 and x.denominator==1 for row in A for x in row),'integer calendar')
                require(A[2][2]==0 and [sum(row) for row in A]==[q,q,q+1] and [sum(A[i][j] for i in range(3)) for j in range(3)]==[q,q,q+1],'calendar margins')
                d=F(q-1,2)
                require([sum(A[i][:2])-d for i in (0,1)]+[sum(A[i][j] for i in (0,1))-d for j in (0,1)]==[a,-a,b,-b],'calendar profile')
                calendars+=1
    return dict(verified=True,cases=len(cases),strict_escape_cases=escaped,recovery_calendars=calendars,
                universal_classification='analytic VP; finite checks do not replace its proof',global_optimum_claim=False)


if __name__=='__main__':
    signal.alarm(590);print(json.dumps(verify(json.loads(Path(sys.argv[1]).read_text())),sort_keys=True,indent=2))
