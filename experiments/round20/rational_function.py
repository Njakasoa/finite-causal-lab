"""Small exact univariate rational functions for bounded symbolic discovery."""
from fractions import Fraction as F


def trim(p):
    p=list(map(F,p))
    while p and not p[-1]:p.pop()
    return tuple(p)


def add(a,b):return trim([(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0) for i in range(max(len(a),len(b)))])
def neg(a):return tuple(-x for x in a)


def mul(a,b):
    c=[F(0)]*max(0,len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]+=x*y
    return trim(c)


def divmod_poly(a,b):
    a=trim(a);b=trim(b);assert b
    q=[F(0)]*max(0,len(a)-len(b)+1)
    while a and len(a)>=len(b):
        d=len(a)-len(b);c=a[-1]/b[-1];q[d]=c
        a=add(a,(F(0),)*d+tuple(-c*x for x in b))
    return trim(q),a


def gcd(a,b):
    while b:a,b=b,divmod_poly(a,b)[1]
    return tuple(x/a[-1] for x in a) if a else ()


def derivative(p):return trim([i*p[i] for i in range(1,len(p))])
def evaluate(p,x):
    value=F(0)
    for c in reversed(p):value=value*x+c
    return value


class Rational:
    def __init__(self,p=0,q=(1,)):
        if isinstance(p,Rational):self.p,self.q=p.p,p.q;return
        if isinstance(p,(int,F)):p=(p,)
        p,q=trim(p),trim(q);assert q
        if not p:self.p,self.q=(),(F(1),);return
        g=gcd(p,q);p=divmod_poly(p,g)[0];q=divmod_poly(q,g)[0];scale=q[-1]
        self.p,self.q=tuple(x/scale for x in p),tuple(x/scale for x in q)
    def __bool__(self):return bool(self.p)
    def __add__(self,other):
        other=Rational(other);return Rational(add(mul(self.p,other.q),mul(other.p,self.q)),mul(self.q,other.q))
    __radd__=__add__
    def __neg__(self):return Rational(neg(self.p),self.q)
    def __sub__(self,other):return self+-Rational(other)
    def __rsub__(self,other):return Rational(other)+-self
    def __mul__(self,other):
        other=Rational(other);return Rational(mul(self.p,other.p),mul(self.q,other.q))
    __rmul__=__mul__
    def __truediv__(self,other):
        other=Rational(other);assert other;return Rational(mul(self.p,other.q),mul(self.q,other.p))
    def __rtruediv__(self,other):return Rational(other)/self
    def __pow__(self,n):
        assert n>=0
        result=Rational(1)
        for _ in range(n):result=result*self
        return result
    def at(self,x):return evaluate(self.p,x)/evaluate(self.q,x)
    def encode(self):return dict(numerator=list(map(str,self.p)),denominator=list(map(str,self.q)))
