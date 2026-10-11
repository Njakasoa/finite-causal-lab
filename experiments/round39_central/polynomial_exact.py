"""Sparse rational polynomial arithmetic, with no transport-model imports."""
from fractions import Fraction as F


ZERO=(0,0,0,0,0)


def constant(v):return {ZERO:F(v)} if v else {}


def variable(i):
    k=[0]*5;k[i]=1;return {tuple(k):F(1)}


def plus(*polys):
    out={}
    for p in polys:
        for k,v in p.items():out[k]=out.get(k,0)+v
    return {k:v for k,v in out.items() if v}


def times(*polys):
    out=constant(1)
    for p in polys:
        tmp={}
        for k,v in out.items():
            for q,w in p.items():
                key=tuple(x+y for x,y in zip(k,q));tmp[key]=tmp.get(key,0)+v*w
        out={k:v for k,v in tmp.items() if v}
    return out


def scaled(p,v):return {k:w*v for k,w in p.items() if w*v}


def diff(p):
    return {k[:4]+(k[4]-1,):v*k[4] for k,v in p.items() if k[4]}


def evaluate(p,point):return sum(v*__import__('functools').reduce(lambda x,z:x*z,(t**i for t,i in zip(point,k)),F(1)) for k,v in p.items())


def divide_linear(p,i,j,ci=F(1),cj=F(1)):
    """Exact division by ci*x_i+cj*x_j, returning quotient and remainder."""
    work=dict(p);out={}
    while any(k[i] for k in work):
        k=max((k for k in work if k[i]),key=lambda k:k[i]);v=work[k]/ci
        q=list(k);q[i]-=1;q=tuple(q);out[q]=out.get(q,0)+v
        work[k]-=v*ci
        if not work[k]:del work[k]
        qj=list(q);qj[j]+=1;qj=tuple(qj);work[qj]=work.get(qj,0)-v*cj
        if not work[qj]:del work[qj]
    return {k:v for k,v in out.items() if v},work


