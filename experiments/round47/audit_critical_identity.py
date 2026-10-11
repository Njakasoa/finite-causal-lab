"""Independent category-count model45 audit of reverse critical identity47."""
from fractions import Fraction as F
from pathlib import Path
import argparse,json,signal,sys,time
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'experiments/round45_planar'))
from planar_model import build,plus,times,scaled,variable,constant
sys.path.insert(0,str(ROOT/'experiments/round40_central'))
from certificate_tools import polynomial_digest

def audit():
    o=build(1,'low');nu=variable(5);one=constant(1);zero={}
    a=[one,one,zero,nu,one];z=[zero,scaled(nu,-1),one,zero,zero]
    dot=lambda u,v:plus(*(times(x,y) for x,y in zip(u,v)))
    ma=[dot(row,a) for row in o['M']];mz=[dot(row,z) for row in o['M']]
    k00,k01,k11=dot(a,ma),dot(a,mz),dot(z,mz);d0,d1=dot(a,o['b']),dot(z,o['b'])
    D=plus(times(k00,k11),scaled(times(k01,k01),-1))
    NX=plus(times(k11,d0),scaled(times(k01,d1),-1));NZ=plus(times(k00,d1),scaled(times(k01,d0),-1))
    assert plus(times(k00,NX),times(k01,NZ))==times(D,d0)
    assert plus(times(k01,NX),times(k11,NZ))==times(D,d1)
    N=plus(times(d0,NX),times(d1,NZ))
    def derivative(poly):return {k[:5]+(k[5]-1,):v*k[5] for k,v in poly.items() if k[5]}
    C=plus(times(derivative(N),D),scaled(times(N,derivative(D)),-1))
    v=[plus(times(x,NX),times(y,NZ)) for x,y in zip(a,z)]
    R=[plus(dot(row,v),scaled(times(b,D),-1)) for row,b in zip(o['M'],o['b'])]
    assert C==scaled(plus(times(NZ,R[1]),scaled(times(NX,R[3]),-1)),2)
    tau=o['tau'];mt=[[{} for _ in range(5)] for _ in range(5)];me=[[{} for _ in range(5)] for _ in range(5)]
    for i,j,sgn in [(0,1,-1),(2,3,-1),(0,4,1)]:mt[i][j]=mt[j][i]=scaled(tau,sgn)
    me[0][0]=scaled(tau,-2);me[0][4]=me[4][0]=tau
    for m in (mt,me):
        for u in (a,z):
            for w in (a,z):assert not dot(u,[dot(row,w) for row in m])
    assert dot(mt[1],v)==scaled(times(tau,NX),-1)
    assert dot(mt[3],v)==scaled(times(tau,NZ),-1)
    assert not dot(me[1],v) and not dot(me[3],v)
    assert dot(mt[4],v)==times(tau,NX) and dot(me[4],v)==times(tau,NX)
    hashes={}
    for name,p in [('D',D),('NX',NX),('NZ',NZ),('N',N),('critical',C)]:
        assert all(k[4]==0 for k in p)
        hashes[name]=polynomial_digest({k[:4]+(k[5],):v for k,v in p.items()})
    saved=json.loads((ROOT/'experiments/round47_critical/critical_inspection.json').read_text())
    assert hashes['critical']==saved['critical_digest']
    return dict(status='PASS',polynomial_identities=17,critical_digest=hashes['critical'],digests=hashes,
        scope='Independent category-count model45; adjugate, reverse envelope, theta/eta projection and pivot identities. No positivity or full-branch exclusion certified.')

def main():
    signal.alarm(550);start=time.monotonic();p=argparse.ArgumentParser();p.add_argument('--output',type=Path,default=Path(__file__).with_name('critical_identity_verification.json'));args=p.parse_args();result=audit();result['elapsed_seconds']=time.monotonic()-start
    args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n');print(json.dumps(result,sort_keys=True))
if __name__=='__main__':main()
