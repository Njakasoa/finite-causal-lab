from pathlib import Path
from fractions import Fraction as F
import json,sys,signal,time
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))
from experiments.round38.central_common_model import candidate
from experiments.round29_canonical.explore import build
from experiments.round21_escape.search import instance,LinearProgram
from experiments.round29_canonical.build import solve_certificate,finish

def run(parameters):
 start=time.monotonic();initial=build(*parameters);doc=instance(*parameters,sorted(initial['groups'],key=lambda g:-g[0]))
 assert len(doc['K'])==8 and [g[0] for g in doc['groups']]==[2,1]
 l=parameters[0]-parameters[2];r=parameters[2]
 a=F(doc['K'][1],2);b=F(doc['K'][3],2);s=a-doc['K'][5]
 c=candidate(l,r,a,b,s);p=c['potential'];K=doc['K']
 energy=sum(k*d*v for k,d,v in zip(K,doc['delta'],p));assert energy==c['energy']
 cost=[3*sum(F(k)*v*v for k,v in zip(o['counts'],p))-sum(F(k)*v for k,v in zip(o['counts'],p))**2 for o in doc['orbits']]
 lp=LinearProgram(doc['A'],doc['b']);reference,maximum,dual=lp.maximize(cost)
 out=dict(parameters=parameters,candidate=c,reference=reference,transport_dual=dual,transport_value=maximum,transport_matches=maximum==energy,elapsed_seconds=time.monotonic()-start)
 try:out.update(status='certified_saddle',certificate=finish(solve_certificate(doc,p)))
 except (ValueError,AssertionError,ArithmeticError)as exc:out.update(status='not_certified',error=repr(exc))
 return out
if __name__=='__main__':
 signal.alarm(470);result=run(tuple(map(int,sys.argv[2:])) if len(sys.argv)>2 else (40,3,25,19));Path(sys.argv[1]).write_text(json.dumps(result,default=str,indent=2,sort_keys=True)+'\n');print(result['status'],result['transport_matches'],result['candidate'])
