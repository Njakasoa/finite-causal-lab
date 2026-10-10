"""Exact independent audit of Claude34's ABSTRACT NG pencil, not an IG case."""
from fractions import Fraction as F
from copy import deepcopy
from pathlib import Path
import json, signal

def a(p,q): return [p[0]+q[0],p[1]+q[1]]
def neg(p): return [-p[0],-p[1]]
def mul(p,q): return [p[0]*q[0]+5*p[1]*q[1],p[0]*q[1]+p[1]*q[0]]
def rat(x):return [F(x),F(0)]
def positive(p):
    x,y=p
    if y==0:return x>0
    if x==0:return y>0
    if x>0 and y>0:return True
    if x<0 and y<0:return False
    return x*x>5*y*y if x>0 else 5*y*y>x*x

def check(raw):
    assert raw['scope']=='abstract PSD pencil; not an IG instance'
    def pair(p):
        assert len(p)==2 and all(isinstance(x,str) for x in p)
        return [F(x) for x in p]
    t=pair(raw['theta']);p=[pair(x) for x in raw['potential']];E=pair(raw['energy'])
    assert positive(t) and positive(a(rat(1),neg(t)))
    # M=I+theta Q, Q has off-diagonals 1/2 on (x,v) and (z,u).
    rhs=[rat(1),rat(0),rat('1/4'),rat('1/4')]
    for i,j in [(0,1),(1,0),(2,3),(3,2)]:
        assert a(p[i],mul(mul(t,rat('1/2')),p[j]))==rhs[i]
    x,v,z,u=p
    assert a(mul(x,v),mul(z,u))==rat(0)
    assert positive(z) and positive(u) and positive(a(x,neg(z))) and positive(a(x,neg(u)))
    ratio=[F(-2),F(1)]
    assert z==mul(ratio,x) and u==z
    assert a(x,mul(rat('1/4'),a(z,u)))==E
    assert E[1]!=0 # sqrt(5) is irrational.
    # On [0,1], eigenvalues 1 +/- theta/2 are >= 1/2.
    assert all(F(1)+sgn*endpoint/2>0 for endpoint in [F(0),F(1)] for sgn in [-1,1])
    # Stationarity and p'Qp=0 give the global pencil minimum by convexity.
    assert a(mul(t,t),a(mul(rat(-36),t),rat(4)))==rat(0)
    assert positive(a(t,rat('-111/1000'))) and positive(a(rat('112/1000'),neg(t)))
    return True

if __name__=='__main__':
    signal.alarm(470)
    raw=json.loads(Path(__file__).with_name('geometric_control.json').read_text());check(raw)
    mutations=[]
    for name,alter in [
        ('false_ig_claim',lambda d:d.__setitem__('scope','IG instance')),
        ('wrong_theta',lambda d:d.__setitem__('theta',['3/40','0'])),
        ('wrong_energy',lambda d:d.__setitem__('energy',['9/16','1/5'])),
        ('wrong_potential',lambda d:d['potential'][0].__setitem__(1,'1/4')),
        ('floating_point',lambda d:d['potential'][0].__setitem__(1,0.25))]:
        d=deepcopy(raw);alter(d)
        try:check(d)
        except (AssertionError,ValueError,TypeError):mutations.append(name)
        else:raise AssertionError('mutation survived: '+name)
    print(json.dumps(dict(status='PASS',scope=raw['scope'],mutations_rejected=mutations,
         correction='theta = 18-8sqrt(5) lies in (0.111,0.112), not approximately 0.075',
         rationality_universal_ig='not decided'),indent=2,sort_keys=True))
