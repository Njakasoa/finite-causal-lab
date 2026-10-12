"""Exact univariate polynomials over Fraction, coefficients in ascending order."""
from fractions import Fraction as F


def trim(p):
    p=list(map(F,p))
    while len(p)>1 and not p[-1]:
        p.pop()
    return tuple(p or (F(0),))


def add(p,q):
    return trim([(p[i] if i<len(p) else 0)+(q[i] if i<len(q) else 0) for i in range(max(len(p),len(q)))])


def neg(p):
    return tuple(-x for x in p)


def sub(p,q):
    return add(p,neg(q))


def mul(p,q):
    out=[F(0)]*(len(p)+len(q)-1)
    for i,x in enumerate(p):
        for j,y in enumerate(q):
            out[i+j]+=x*y
    return trim(out)


def scale(p,c):
    return trim([c*x for x in p])


def derivative(p):
    return trim([i*x for i,x in enumerate(p)][1:])


def evaluate(p,x):
    value=F(0)
    for c in reversed(p):
        value=value*x+c
    return value


def divide(p,q):
    p=list(trim(p));q=trim(q)
    assert q != (F(0),)
    out=[F(0)]*max(1,len(p)-len(q)+1)
    while len(p)>=len(q) and trim(p)!=(F(0),):
        n=len(p)-len(q);c=p[-1]/q[-1];out[n]=c
        for i,x in enumerate(q):p[n+i]-=c*x
        p=list(trim(p))
    return trim(out),trim(p)


def exact_divide(p,q):
    out,remainder=divide(p,q)
    assert remainder==(F(0),)
    return out


def gcd(p,q):
    while q!=(F(0),):
        p,q=q,divide(p,q)[1]
    return scale(p,1/p[-1])


def interpolate(xs,ys):
    out=(F(0),)
    for i,(x,y) in enumerate(zip(xs,ys)):
        basis=(F(1),);denominator=F(1)
        for j,z in enumerate(xs):
            if i!=j:
                basis=mul(basis,(-z,F(1)));denominator*=x-z
        out=add(out,scale(basis,y/denominator))
    assert all(evaluate(out,x)==y for x,y in zip(xs,ys))
    return out


def interval_multiply(a,b):
    v=[x*y for x in a for y in b]
    return min(v),max(v)


def interval_evaluate(p,interval):
    out=(F(0),F(0))
    for c in reversed(p):
        lo,hi=interval_multiply(out,interval)
        out=(lo+c,hi+c)
    return out


def sturm(p):
    p=trim(p)
    if len(p)<=1:return [p]
    out=[p,derivative(p)]
    while out[-1]!=(F(0),):
        remainder=neg(divide(out[-2],out[-1])[1])
        if remainder==(F(0),):break
        out.append(remainder)
    return out


def variations(chain,x):
    values=[evaluate(p,x) for p in chain]
    signs=[1 if x>0 else -1 for x in values if x]
    return sum(a!=b for a,b in zip(signs,signs[1:]))


def root_count(p,lo,hi):
    assert evaluate(p,lo) and evaluate(p,hi)
    chain=sturm(p)
    return variations(chain,lo)-variations(chain,hi)
