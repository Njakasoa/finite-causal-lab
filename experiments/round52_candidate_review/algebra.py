"""Small exact univariate polynomial and quotient-field arithmetic."""
from fractions import Fraction as F
from itertools import permutations
from math import gcd,lcm

def clean(p):
    p=list(map(F,p)) or [F(0)]
    while len(p)>1 and not p[-1]: p.pop()
    return p

def add(*ps):
    out=[F(0)]*max(map(len,ps))
    for p in ps:
        for i,v in enumerate(p): out[i]+=v
    return clean(out)

def neg(p): return [-v for v in p]
def scale(p,c): return clean([v*c for v in p])
def mul(*ps):
    out=[F(1)]
    for p in ps:
        tmp=[F(0)]*(len(out)+len(p)-1)
        for i,v in enumerate(out):
            for j,w in enumerate(p): tmp[i+j]+=v*w
        out=clean(tmp)
    return out

def deriv(p): return clean([i*p[i] for i in range(1,len(p))])
def value(p,x):
    out=F(0)
    for v in reversed(p): out=out*x+v
    return out

def division(p,q):
    p=clean(p);q=clean(q)
    assert any(q)
    out=[F(0)]*max(1,len(p)-len(q)+1)
    while any(p) and len(p)>=len(q):
        n=len(p)-len(q);c=p[-1]/q[-1];out[n]+=c
        p=add(p,[F(0)]*n+scale(q,-c))
    return clean(out),p

def pgcd(p,q):
    while any(q): p,q=q,division(p,q)[1]
    return scale(p,1/p[-1])

def primitive(p):
    d=lcm(*(v.denominator for v in p));q=[int(v*d) for v in p];g=gcd(*q)
    q=[v//g for v in q]
    return neg(q) if q[-1]<0 else q

def determinant(a):
    n=len(a);out=[F(0)]
    for p in permutations(range(n)):
        s=(-1)**sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))
        out=add(out,scale(mul(*(a[i][p[i]] for i in range(n))),s))
    return out

def bound(p,lo,hi):
    low=high=F(0)
    for c in reversed(p):
        products=(low*lo,low*hi,high*lo,high*hi)
        low,high=min(products)+c,max(products)+c
    return low,high

class Field:
    def __init__(self,modulus): self.modulus=clean(modulus)
    def elem(self,p): return Elem(self,clean(p) if isinstance(p,(list,tuple)) else [F(p)])

class Elem:
    def __init__(self,field,p): self.field=field;self.p=division(p,field.modulus)[1]
    def other(self,x): return x if isinstance(x,Elem) else self.field.elem(x)
    def __add__(self,x): return Elem(self.field,add(self.p,self.other(x).p))
    __radd__=__add__
    def __neg__(self): return Elem(self.field,neg(self.p))
    def __sub__(self,x): return self+-self.other(x)
    def __rsub__(self,x): return self.other(x)+-self
    def __mul__(self,x): return Elem(self.field,mul(self.p,self.other(x).p))
    __rmul__=__mul__
    def inverse(self):
        a,b=self.field.modulus,self.p;x0,x1=[F(0)],[F(1)]
        while any(b):
            q,r=division(a,b);a,b=b,r;x0,x1=x1,add(x0,neg(mul(q,x1)))
        assert len(a)==1 and a[0]
        return Elem(self.field,scale(x0,1/a[0]))
    def __truediv__(self,x): return self*self.other(x).inverse()
    def __rtruediv__(self,x): return self.other(x)*self.inverse()
    def __eq__(self,x): return self.p==self.other(x).p
    def __bool__(self): return any(self.p)
    def __repr__(self): return str([str(v) for v in self.p])
