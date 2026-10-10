"""One canonical T3 control; floats discover, Fractions certify every bound."""
from fractions import Fraction as F
from pathlib import Path
import json, signal, sys, time
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT))
from experiments.round21_escape.search import instance, optimize, energy, LinearProgram


def build(m=9,T=3,r=4,q=6):
    l=m-r;k,h=divmod(T*r,m);a=(m-h)*q+r*(k+1-T)
    dL=F((T-k)*a,T*l);dH=F(k*a,T*r)
    fL=dL%1;fH=dH%1;K=l*fL+r*fH;assert K.denominator==1
    b=int(r*fH);e=int(T*(r*fH-b));groups=[]
    for number,j in ((T-e,b),(e,b+1)):
        if not number:continue
        markedL=int(K)-j
        cats=[(l-markedL,-fL,False),(markedL,1-fL,False),
              (r-j,-fH,True),(j,1-fH,True)]
        groups.append((number,[],[(n,d,high) for n,d,high in cats if n]))
    return instance(m,T,r,q,groups)


def main():
    start=time.monotonic();doc=build(*map(int,sys.argv[2:])) if len(sys.argv)>2 else build()
    result=optimize(doc,list(range(len(doc['orbits']))),iterations=160)
    result['scope']='fixed canonical; PB implies global after exact certificate'
    result['discovery_only']='Floating Frank-Wolfe steps, final rational primal and LP dual enclosure only.'
    result['seconds']=time.monotonic()-start
    out=dict(instance=doc,result=result)
    target=Path(sys.argv[1]);target.write_text(json.dumps(out,default=str,indent=2,sort_keys=True)+'\n')
    print(json.dumps(dict(seconds=result['seconds'],orbits=len(doc['orbits']),
                         upper=float(result['value']),lower=float(result['lower']),
                         potential=list(map(float,result['h'])),
                         iterations=result['iterations']),sort_keys=True))

if __name__=='__main__':
    signal.alarm(460);main()
