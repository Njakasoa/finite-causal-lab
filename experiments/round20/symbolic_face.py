"""Exact rational interpolation-free inverse on the one-dimensional face."""
from fractions import Fraction as F
from pathlib import Path
import json,signal,sys,time
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))
from experiments.round20.rational_function import Rational,derivative,mul,add,neg,trim
from experiments.round20.explore_family_optimum import instance,affine,solve


def run(r):
    doc=instance(r);K=doc['K'];delta=doc['delta'];ids=[i for i,o in enumerate(doc['orbits']) if o['face']]
    x,null=affine([[row[i] for i in ids] for row in doc['A']],doc['b']);assert len(null)==1
    w=[Rational(0) for _ in doc['orbits']]
    for i,a,b in zip(ids,x,null[0]):w[i]=Rational((a,b))
    L=[[Rational(3*int(i==j))-sum(z*o['counts'][i]*o['counts'][j]/K[i] for z,o in zip(w,doc['orbits'])) for j in range(6)] for i in range(6)]
    h=solve(L+[list(map(F,K))],delta+[F(0)])
    E=sum(k*d*z for k,d,z in zip(K,delta,h))
    dp=add(mul(derivative(E.p),E.q),neg(mul(E.p,derivative(E.q))))
    return dict(r=r,energy=E.encode(),derivative_numerator=list(map(str,dp)),h=[z.encode() for z in h])


if __name__=='__main__':
    signal.signal(signal.SIGALRM,lambda *_: (_ for _ in ()).throw(TimeoutError('590seconds')));signal.alarm(590)
    start=time.monotonic()
    with Path(sys.argv[1]).open('x') as f:
        for r in (2,4,6,8,10):
            doc=run(r);f.write(json.dumps(doc,sort_keys=True)+'\n');f.flush();print(json.dumps({k:v for k,v in doc.items() if k!='h'}),flush=True)
    print(json.dumps(dict(seconds=time.monotonic()-start)))
