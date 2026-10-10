"""Exact recovery of the rare canonical optimum after the tagged discovery."""
from fractions import Fraction as F
from pathlib import Path
import json,signal,sys,time
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))
from experiments.round29_canonical.explore import build
from experiments.round21_escape.search import matrix,LinearProgram,energy
from experiments.round19.analyze_obstruction import solve


def recover():
    doc=build(14,3,5,93);n=len(doc['K'])
    ids=[i for i,o in enumerate(doc['orbits']) if sum(c for j,c in enumerate(o['counts']) if j%4 in (1,3))<=1]
    lp=LinearProgram([[row[i]for i in ids]for row in doc['A']],doc['b']);v,_,_=lp.maximize([F(0)]*len(ids))
    weights=[F(0)]*len(doc['orbits'])
    for i,w in zip(ids,v):weights[i]=w
    M=matrix(doc,weights)
    y=[F(1),F(0),F(-1),F(0),F(-1),F(0),F(1),F(0)]
    constraints=doc['gauges']+[y]
    KKT=[[*(M[i]),*(row[i] for row in constraints)]for i in range(n)]
    KKT += [[*row,*([F(0)]*len(constraints))]for row in constraints]
    rhs=[k*d for k,d in zip(doc['K'],doc['delta'])]+[F(0)]*len(constraints)
    sol=solve(KKT,rhs);h=sol[:n];E=sum(k*d*x for k,d,x in zip(doc['K'],doc['delta'],h))
    cost=[doc['T']*sum(c*x*x for c,x in zip(o['counts'],h))-sum(c*x for c,x in zip(o['counts'],h))**2 for o in doc['orbits']]
    full=LinearProgram(doc['A'],doc['b']);v,maxcost,_=full.maximize(cost)
    dual=solve([[row[i]for row in doc['A']]for i in full.last_basis],[cost[i]for i in full.last_basis])
    slacks=[sum(row[i]*d for row,d in zip(doc['A'],dual))-cost[i]for i in range(len(cost))]
    assert min(slacks)>=0
    station=[[F(o['counts'][i])*sum(c*x for c,x in zip(o['counts'],h)) for o in doc['orbits']]for i in range(n)]
    target=[k*(doc['T']*x-d)for k,x,d in zip(doc['K'],h,doc['delta'])]
    tight=[i for i,s in enumerate(slacks)if not s]
    opt=LinearProgram([[row[i]for i in tight]for row in doc['A']+station],doc['b']+target)
    v,_,_=opt.maximize([F(0)]*len(tight));weights=[F(0)]*len(cost)
    for i,w in zip(tight,v):weights[i]=w
    assert maxcost==E;assert sum(w*c for w,c in zip(weights,cost))==E
    e,h2,_=energy(doc,weights,True);assert e==E
    return dict(instance=doc,potential=h,energy=E,dual=dual,slacks=slacks,weights=weights,
                rare_ids=ids,tight_ids=tight,low_contrasts=[h[1]-h[0],h[5]-h[4]],
                high_contrasts=[h[3]-h[2],h[7]-h[6]])

if __name__=='__main__':
    signal.alarm(460);start=time.monotonic();doc=recover();Path(sys.argv[1]).write_text(json.dumps(doc,default=str,indent=2,sort_keys=True)+'\n')
    print(json.dumps(dict(energy=str(doc['energy']),value=float(doc['energy']),
       h=list(map(str,doc['potential'])),low=list(map(str,doc['low_contrasts'])),high=list(map(str,doc['high_contrasts'])),
       support=sum(x>0 for x in doc['weights']),tight=len(doc['tight_ids']),seconds=time.monotonic()-start),sort_keys=True))
