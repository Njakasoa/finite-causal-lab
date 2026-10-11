"""Full line-event model from pair differences, including primal masses.

Variables: (alpha,rho,p=1/l,q=1/r,lambda).  Mhat=9pq(p+q)M,
bhat=3pq b, physical amplitudes=3(p+q)(NX,NU)/D.  Only the
frozen phase catalogue and exact sparse arithmetic are shared.
"""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'experiments/round39_central'))
from polynomial_exact import constant,variable,plus,times,scaled,diff,divide_linear
from phase_tables import supports,solve_affine

RAW=((0,0,0,0,0),(1,0,0,0,0),(0,1,0,0,0),(0,1,1,0,0),
     (0,0,0,0,0),(0,0,0,1,0),(0,0,0,0,0),(0,0,0,0,1))


def full_model(s,triangle,ordering,event):
    al,ro,p,q,lam=[variable(i) for i in range(5)]
    one=constant(1);als=plus(al,scaled(p,-s));rhs=plus(ro,scaled(q,s))
    thresholds,_=supports('1000',ordering,triangle,0)
    phase=2*thresholds.index(event)
    _,softcells=supports('1000',ordering,triangle,phase)
    rank,weights,kernel,consistency=solve_affine(softcells)
    assert rank==6 and not kernel and not consistency,'line event requires its full-rank affine marginal system'
    def form(row):
        c,a,r,asp,rsp=row
        return plus(constant(c),scaled(al,a),scaled(ro,r),scaled(als,asp),scaled(rhs,rsp))
    q00=plus(constant(2),scaled(ro,-2),scaled(als,-2));q10=scaled(ro,2);q01=scaled(als,2)
    v=plus(scaled(al,4),scaled(q00,-1),rhs,constant(-1))
    hard=[((1,2,4),q00,1,0),((0,3,4),q10,-1,0),((0,2,5),q01,-1,0),((0,3,5),{},1,0),
          ((1,0,6),plus(one,scaled(rhs,-1)),0,-1),((1,1,6),{},0,1),
          ((0,0,7),plus(rhs,scaled(v,-1)),1,1),((1,0,7),v,-1,-1)]
    soft=[]
    for (kind,indices),row in zip(softcells,weights):
        if kind=='cube':
            I,J,K=indices;word=(2+I,J,6+K)
        else:
            n,L=indices;word=(3,)*n+(2,)*(2-n)+(4+L,)
        soft.append((word,form(row),0,0))
    total=plus(p,q);hardfactor=scaled(times(total,plus(scaled(q,2),scaled(p,-1))),3)
    softfactor=scaled(times(total,plus(scaled(p,2),scaled(q,-1))),3)
    M=[[{} for _ in range(5)] for _ in range(5)]
    Mt=[[{} for _ in range(5)] for _ in range(5)];Me=[[{} for _ in range(5)] for _ in range(5)]
    def outer(matrix,row,weight):
        for i in range(5):
            for j in range(5):
                if row[i] and row[j]:matrix[i][j]=plus(matrix[i][j],scaled(weight,row[i]*row[j]))
    for cells,factor in ((hard,hardfactor),(soft,softfactor)):
        for word,weight,t,e in cells:
            for i,j in combinations(word,2):
                row=[RAW[i][k]-RAW[j][k] for k in range(5)]
                outer(M,row,times(factor,weight))
                if t:outer(Mt,row,scaled(factor,t))
                if e:outer(Me,row,scaled(factor,e))
    pq=times(p,q)
    U=[times(al,q),p,times(ro,p),plus(scaled(times(al,q),-1),scaled(pq,s)),plus(scaled(times(ro,p),-1),scaled(pq,-s))]
    V=[scaled(al,-2),constant(2),scaled(ro,2),plus(scaled(al,-1),scaled(p,s)),rhs]
    for row,factor in ((U,constant(-18)),(V,scaled(times(total,total),-2))):
        for i in range(5):
            for j in range(5):M[i][j]=plus(M[i][j],times(factor,row[i],row[j]))
    fa=plus(constant(3),scaled(al,-3),scaled(p,s));gr=plus(constant(3),scaled(ro,-3),scaled(q,-s))
    b=[scaled(times(q,al,fa),2),scaled(pq,-2*s),scaled(times(p,ro,gr),2),times(q,als,fa),times(p,rhs,gr)]
    P=[(one,{}),(one,scaled(lam,-1)),(lam,{}),({},one),(one,{})]
    K=[[plus(*[times(M[i][j],P[i][u],P[j][v]) for i in range(5) for j in range(5)]) for v in range(2)] for u in range(2)]
    d=[plus(*[times(b[i],P[i][u]) for i in range(5)]) for u in range(2)]
    D=plus(times(K[0][0],K[1][1]),scaled(times(K[0][1],K[0][1]),-1))
    NX=plus(times(K[1][1],d[0]),scaled(times(K[0][1],d[1]),-1))
    NU=plus(times(K[0][0],d[1]),scaled(times(K[0][1],d[0]),-1))
    N=plus(times(d[0],NX),times(d[1],NU));critical=plus(times(diff(N),D),scaled(times(N,diff(D)),-1))
    Vn=[plus(times(row[0],NX),times(row[1],NU)) for row in P]
    residual=[plus(*[times(M[i][j],Vn[j]) for j in range(5)],scaled(times(b[i],D),-1)) for i in range(5)]
    qt=[plus(*[times(Mt[i][j],Vn[j]) for j in range(5)]) for i in range(5)]
    qe=[plus(*[times(Me[i][j],Vn[j]) for j in range(5)]) for i in range(5)]
    den=times(hardfactor,NX)
    assert qt[1]==scaled(den,-1) and qt[4]==den and not qe[1] and qe[4]==den,'normal directions must reproduce the two reconstruction pivots'
    theta=residual[1]
    # qt[w]=den cancels the apparent square denominator of the old generic
    # reconstruction.  Both theta and eta have the same linear denominator.
    eta=scaled(plus(residual[4],theta),-1)
    masses=[plus(times(den,weight),scaled(theta,t),scaled(eta,e)) for _,weight,t,e in hard]
    assert critical==scaled(plus(times(NU,residual[1]),scaled(times(NX,residual[2]),-1)),2),'envelope derivative identity'
    return {'s':s,'triangle':triangle,'ordering':ordering,'event':event,'phase':phase,'M':M,'b':b,'Mt':Mt,'Me':Me,'P':P,
            'K':K,'d':d,'D':D,'NX':NX,'NU':NU,'N':N,'critical':critical,'hardfactor':hardfactor,
            'theta_num':theta,'theta_den':den,'eta_num':eta,'eta_den':den,'hard_mass_nums':masses,
            'hard_mass_den':den,'residual':residual,'qtheta':qt,'qeta':qe,'soft_weights':[weight for _,weight,_,_ in soft]}
