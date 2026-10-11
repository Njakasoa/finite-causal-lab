"""Small exact Sturm and rational interval utilities (standard library only)."""
from fractions import Fraction as F
from stationarity import trim,add,scale,mul,derivative,evaluate


def divide(a,b):
    a,b=trim(a),trim(b)
    if b==[0]:raise ZeroDivisionError
    q=[F(0)]*max(1,len(a)-len(b)+1)
    while a!=[0] and len(a)>=len(b):
        i=len(a)-len(b);v=a[-1]/b[-1];q[i]=v
        for j,w in enumerate(b):a[i+j]-=v*w
        a=trim(a)
    return trim(q),a


def monic(p):return scale(p,1/p[-1]) if p!=[0] else p


def gcd(a,b):
    while b!=[0]:a,b=b,divide(a,b)[1]
    return monic(a)


def squarefree(p):
    p=trim(p)
    if len(p)<=1:return p
    return monic(divide(p,gcd(p,derivative(p)))[0])


def sturm(p):
    p=squarefree(p)
    if len(p)<=1:return [p]
    seq=[p,derivative(p)]
    while True:
        rem=divide(seq[-2],seq[-1])[1]
        if rem==[0]:break
        # Positive rescaling keeps the variation function unchanged.
        seq.append(scale(rem,-1/abs(rem[-1])))
    return seq


def changes(seq,x):
    values=[evaluate(p,x) for p in seq]
    signs=[1 if v>0 else -1 for v in values if v]
    return sum(x!=y for x,y in zip(signs,signs[1:]))


def isolate(p,bits=36):
    p=squarefree(p)
    if len(p)<=1:return []
    for endpoint in [F(0),F(1)]:
        if evaluate(p,endpoint)==0:p=divide(p,[-endpoint,F(1)])[0]
    if len(p)<=1:return []
    seq=sturm(p);todo=[(F(0),F(1),changes(seq,F(0))-changes(seq,F(1)))];out=[]
    while todo:
        lo,hi,count=todo.pop()
        if not count:continue
        if count==1 and hi-lo<=F(1,2**bits):out.append((lo,hi));continue
        mid=(lo+hi)/2
        if evaluate(p,mid)==0:
            eps=min(F(1,2**(bits+2)),(hi-lo)/4)
            left,right=mid-eps,mid+eps
            while changes(seq,left)-changes(seq,right)!=1:eps/=2;left,right=mid-eps,mid+eps
            out.append((left,right))
            todo.extend([(lo,left,changes(seq,lo)-changes(seq,left)),(right,hi,changes(seq,right)-changes(seq,hi))])
        else:
            left_count=changes(seq,lo)-changes(seq,mid)
            todo.extend([(lo,mid,left_count),(mid,hi,count-left_count)])
    return sorted(out)


def interval_mul(a,b):
    v=[x*y for x in a for y in b];return min(v),max(v)


def interval_evaluate(p,box):
    out=(F(0),F(0))
    for v in reversed(p):
        lo,hi=interval_mul(out,box);out=(lo+v,hi+v)
    return out


def root_sign(p,critical,box):
    """Certify sign at the isolated critical root, refining its rational box."""
    p=trim(p)
    if p==[0]:return 0,box
    common=gcd(p,critical)
    if len(common)>1:
        seq=sturm(common)
        if changes(seq,box[0])-changes(seq,box[1]):return 0,box
    seq=sturm(critical);lo,hi=box
    for _ in range(300):
        a,b=interval_evaluate(p,(lo,hi))
        if a>0:return 1,(lo,hi)
        if b<0:return -1,(lo,hi)
        mid=(lo+hi)/2
        if evaluate(critical,mid)==0:
            value=evaluate(p,mid);return int(value>0)-int(value<0),(mid,mid)
        if changes(seq,lo)-changes(seq,mid):hi=mid
        else:lo=mid
    raise ArithmeticError('sign isolation exceeded 300 refinements')
