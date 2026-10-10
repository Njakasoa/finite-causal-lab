"""Independent Fraction check of the five-variable covariance certificate."""
from fractions import Fraction as F
from pathlib import Path
import json
import signal


def check():
    # Category order A0,A1,A2,B0,B1,B2; no Claude tables imported.
    rows=[(0,0,1,1,0,1),(0,0,1,1,1,0),(0,0,1,2,0,0),
          (0,1,0,0,0,2),(0,1,0,0,1,1),(0,1,0,0,2,0),
          (0,1,0,1,0,1),(0,1,0,1,1,0),(1,0,0,0,0,2),
          (1,0,0,0,1,1),(1,0,0,0,2,0),(1,0,0,1,0,1),(1,0,0,1,1,0)]
    K=list(map(F,[2,1,2,6,2,2]));delta=list(map(F,['-1/9','8/9','-1/3','-1/9','-1/3','2/3']))
    N=sum(k*d*d for k,d in zip(K,delta));D=F(94,81)
    def residual(variables):
        y,a2,a3,b2,b3=variables;p=a2+2*a3+b2+2*b3
        weights=[F(2,3)-p,p,F(4,3),b3,b2,F(1,9)-b2-b3,y,F(8,9)-y,a3,a2,F(2,9)-a2-a3,F(4,3)-y,F(4,9)+y]
        for layer in (1,2):
            degrees=[sum(w*row[i] for w,row in zip(weights,rows) if row[2]+row[4]+row[5]==layer) for i in range(6)]
            u=[F(8,9),F(8,9),F(2,3),F(8,9),F(2,3),F(2,3)]
            assert degrees==[k*(v if layer==1 else 1-v) for k,v in zip(K,u)]
        sums=[sum(n*d for n,d in zip(row,delta)) for row in rows]
        V=sum(w*s*s for w,s in zip(weights,sums));eps=2*y+2*a3+2*b2+6*b3
        assert V==D+eps
        R=[sum(w*n[i]*s for w,n,s in zip(weights,rows,sums))-V/N*K[i]*delta[i] for i in range(6)]
        return eps,R
    eps,R0=residual([F(0)]*5)
    assert R0==list(map(F,['13/45','-2/45','-11/45','-11/45','9/45','2/45']))
    Q0=sum(v*v/k for v,k in zip(R0,K));grad=[]
    for j in range(5):
        eps,R=residual([F(int(i==j)) for i in range(5)])
        grad.append(eps+F(2,3)*sum(v*(w-v)/k for v,w,k in zip(R0,R,K)))
    assert Q0==F(127,1215)
    assert grad==list(map(F,['82/45','22/81','988/405','848/405','2464/405']))
    mu=Q0/3;constant=F(9,25)**2*N*N/(10*(3*N-D-mu))
    assert constant==F(5832,498575)
    return dict(verified=True,variance_floor=str(D),residual_class_sums=list(map(str,R0)),
                mu=str(mu),nonnegative_orthant_gradient=list(map(str,grad)),
                lower_bound=str(constant),ray_gap=str(constant-F(324,27875)),
                method='affine identities determined by zero and five basis vectors; convex quadratic tangent exact',
                equality_correction='finite reciprocal equality iff residual=0; positive residual cannot satisfy Lr=Tr',
                no_formal_compilation=True)


if __name__=='__main__':
    signal.alarm(590)
    print(json.dumps(check(),sort_keys=True,indent=2))
