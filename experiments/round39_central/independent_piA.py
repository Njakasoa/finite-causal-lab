"""Independent pi=lambda model from pair differences in each transport cell.

Does not import stationarity.py, phase_tables.py, or its matrix constructor.
Only sparse polynomial arithmetic is shared with the builder.
"""
from fractions import Fraction as F
from itertools import combinations
from polynomial_exact import constant,variable,plus,times,scaled,diff,divide_linear


def reduction(s,triangle):
    al,ro,p,q,lam=[variable(i) for i in range(5)];one=constant(1);zero={};pq=times(p,q);sumsize=plus(p,q)
    als=plus(al,scaled(p,-s));rhs=plus(ro,scaled(q,s))
    # Category amplitude rows after imposing x=w=X, z=lambda X, y=X-lambda U.
    rows=[(zero,zero),(one,zero),(one,scaled(lam,-1)),(plus(one,lam),scaled(lam,-1)),
          (zero,zero),(zero,one),(zero,zero),(one,zero)]
    q00=plus(constant(2),scaled(ro,-2),scaled(als,-2));q10=scaled(ro,2);q01=scaled(als,2)
    hard=[((1,2,4),q00),((0,3,4),q10),((0,2,5),q01),((0,3,5),zero)]
    line_n=plus(scaled(al,4),scaled(q00,-1));v=plus(line_n,rhs,constant(-1))
    hard += [((1,0,6),plus(one,scaled(rhs,-1))),((1,1,6),zero),
             ((0,0,7),plus(rhs,scaled(v,-1))),((1,0,7),v)]
    Ic=plus(scaled(ro,4),als,constant(-1))
    if triangle=='low':
        cube00=scaled(plus(one,scaled(al,-1),scaled(rhs,-1)),2);cube10=scaled(al,2);cube01=scaled(rhs,2)
        extra=plus(Ic,scaled(cube00,-1))
        soft=[((3,0,6),cube00),((2,1,6),plus(cube10,scaled(extra,-1))),((3,1,6),extra),((2,0,7),cube01),((3,0,7),zero)]
    else:
        cube10=scaled(plus(one,scaled(rhs,-1)),2);cube01=scaled(plus(one,scaled(al,-1)),2);cube11=scaled(plus(al,rhs,constant(-1)),2)
        soft=[((2,1,6),plus(cube10,scaled(Ic,-1))),((3,1,6),Ic),((2,0,7),cube01),((3,0,7),zero),((2,1,7),cube11)]
    soft += [((3,2,4),plus(one,scaled(als,-1))),((2,2,5),als)]
    K=[[{} for _ in range(2)] for _ in range(2)]
    def quadratic(row,weight):
        for i in range(2):
            for j in range(2):K[i][j]=plus(K[i][j],times(weight,row[i],row[j]))
    for cells,contrast in [(hard,plus(scaled(q,2),scaled(p,-1))),(soft,plus(scaled(p,2),scaled(q,-1)))]:
        for word,weight in cells:
            cleared_weight=scaled(times(sumsize,contrast,weight),3)
            for i,j in combinations(word,2):quadratic([plus(rows[i][k],scaled(rows[j][k],-1)) for k in range(2)],cleared_weight)
    # The raw pair energy is projected onto U and the orthogonal type direction.
    Uhat=[plus(times(al,q),times(p,plus(one,scaled(ro,-1),times(lam,ro))),scaled(pq,-s)),
          plus(scaled(times(lam,p),-1),scaled(times(al,q),-1),scaled(pq,s))]
    Vhat=[plus(constant(2),scaled(al,-2),ro,scaled(times(lam,ro),2),scaled(q,s)),
          plus(scaled(lam,-2),scaled(al,-1),scaled(p,s))]
    quadratic(Uhat,constant(-18));quadratic(Vhat,scaled(times(sumsize,sumsize),-2))
    fa=plus(constant(3),scaled(al,-3),scaled(p,s));gr=plus(constant(3),scaled(ro,-3),scaled(q,-s))
    b=[scaled(times(q,al,fa),2),scaled(pq,-2*s),scaled(times(p,ro,gr),2),times(q,als,fa),times(p,rhs,gr)]
    d=[plus(b[0],b[1],times(lam,b[2]),b[4]),plus(scaled(times(lam,b[1]),-1),b[3])]
    D=plus(times(K[0][0],K[1][1]),scaled(times(K[0][1],K[0][1]),-1))
    NX=plus(times(K[1][1],d[0]),scaled(times(K[0][1],d[1]),-1));NU=plus(times(K[0][0],d[1]),scaled(times(K[0][1],d[0]),-1))
    N=plus(times(d[0],NX),times(d[1],NU));critical=plus(times(diff(N),D),scaled(times(N,diff(D)),-1))
    return {'K':K,'d':d,'D':D,'N':N,'NX':NX,'NU':NU,'critical':critical}


def obstruction(doc,kappa):
    if '_obstruction_basis' not in doc:
        critical,remainder=divide_linear(doc['critical'],2,3)
        if remainder:raise ValueError('positive p+q factor does not divide critical polynomial')
        determinant,remainder=divide_linear(doc['D'],2,3)
        if remainder:raise ValueError('positive p+q factor does not divide determinant')
        multiplier=times(determinant,doc['d'][0],plus(doc['NU'],scaled(doc['NX'],-1)))
        doc['_obstruction_basis']=(critical,multiplier)
    critical,multiplier=doc['_obstruction_basis']
    return plus(critical,scaled(multiplier,kappa))
