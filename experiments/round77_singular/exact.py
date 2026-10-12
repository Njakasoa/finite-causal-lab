"""Independent standard-library exact arithmetic for SG77 certificates."""
from fractions import Fraction as F


def dot(a,b):
    return sum((F(x)*F(y) for x,y in zip(a,b)),F(0))


def transpose(a):
    return list(map(list,zip(*a)))


def matmul(a,b):
    return [[dot(row,col) for col in transpose(b)] for row in a]


def eliminate(a,width=None):
    a=[list(map(F,row)) for row in a]
    width=len(a[0]) if width is None else width
    pivots=[]
    for j in range(width):
        k=len(pivots)
        i=next((i for i in range(k,len(a)) if a[i][j]),None)
        if i is None: continue
        a[k],a[i]=a[i],a[k]
        v=a[k][j]; a[k]=[x/v for x in a[k]]
        for i in range(len(a)):
            if i!=k and a[i][j]:
                v=a[i][j]; a[i]=[x-v*y for x,y in zip(a[i],a[k])]
        pivots.append(j)
        if len(pivots)==len(a): break
    return a,pivots


def rank(a):
    return len(eliminate(a)[1])


def nullspace(a):
    table,pivots=eliminate(a); n=len(a[0]); out=[]
    for j in range(n):
        if j in pivots: continue
        v=[F(0)]*n; v[j]=F(1)
        for i,k in enumerate(pivots): v[k]=-table[i][j]
        assert all(dot(row,v)==0 for row in a)
        out.append(v)
    return out


def solve(a,b):
    n=len(a[0]); table,pivots=eliminate([list(row)+[x] for row,x in zip(a,b)],n)
    if any(not any(row[:n]) and row[n] for row in table): return None
    v=[F(0)]*n
    for i,j in enumerate(pivots): v[j]=table[i][n]
    assert all(dot(row,v)==x for row,x in zip(a,b))
    return v,nullspace(a)


def determinant(a):
    a=[list(map(F,row)) for row in a]; d=F(1)
    for j in range(len(a)):
        i=next((i for i in range(j,len(a)) if a[i][j]),None)
        if i is None: return F(0)
        if i!=j: a[i],a[j]=a[j],a[i]; d=-d
        v=a[j][j]; d*=v
        for i in range(j+1,len(a)):
            q=a[i][j]/v
            for k in range(j+1,len(a)): a[i][k]-=q*a[j][k]
    return d


def serialize(value):
    if isinstance(value,F): return str(value)
    if isinstance(value,dict): return {k:serialize(v) for k,v in value.items()}
    if isinstance(value,(list,tuple)): return [serialize(v) for v in value]
    return value


# Sparse multivariate polynomials. Used for proof identities, not interpolation.
VARIABLES=('l','r','a','b','s','Q','k')
ZERO=(0,)*len(VARIABLES)


def const(c):
    return {} if not c else {ZERO:F(c)}


def var(name):
    powers=list(ZERO); powers[VARIABLES.index(name)]=1
    return {tuple(powers):F(1)}


def add(*ps):
    out={}
    for p in ps:
        for powers,c in p.items(): out[powers]=out.get(powers,F(0))+c
    return {powers:c for powers,c in out.items() if c}


def scale(p,c):
    return {powers:v*c for powers,v in p.items() if v*c}


def mul(p,q):
    out={}
    for x,a in p.items():
        for y,b in q.items():
            powers=tuple(i+j for i,j in zip(x,y))
            out[powers]=out.get(powers,F(0))+a*b
    return {powers:c for powers,c in out.items() if c}


def polynomial_record(p):
    return [dict(powers=powers,coefficient=c) for powers,c in sorted(p.items())]
