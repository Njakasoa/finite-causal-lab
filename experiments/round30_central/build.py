"""Exact global controls and a central active-edge obstruction; no discovery."""
from fractions import Fraction as F
from pathlib import Path
import json, signal, sys
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT))
from experiments.round29_canonical.explore import build as base_case
from experiments.round29_canonical.build import solve_certificate,finish
from experiments.round29_canonical.structure import columns,BASIS
from experiments.round21_escape.search import instance,rref
from experiments.round19.analyze_obstruction import solve
from experiments.round30_central.structure import circuits


def make_case(parameters):
    old=base_case(*parameters)
    doc=instance(*parameters,sorted(old['groups'],key=lambda g:-g[0]))
    scalar=doc['N']/(3*doc['N']-doc['D'])
    return finish(solve_certificate(doc,[scalar*d for d in doc['delta']]))


def edge(case):
    doc=case['instance'];cols=columns(1,(1,2));allcols=columns(1,(0,1,2,3))
    A=[[F(v)for v in row]for row in zip(*cols)]
    selected=[0,1,2,3,4,7,8]
    weights=[F(0)]*10
    for j,w in zip(selected,('5/6','25/18','5/6','5/18','5/18','10/9','5/18')):weights[j]=F(w)
    items=circuits(1)[2]
    circuit=next(c for c in items if c['support']==(0,1,2,3,4,8))
    direction=circuit['direction'];matrix=circuit['matrix']
    assert [sum(a*w for a,w in zip(row,weights))for row in A]==doc['b'][:8]
    interval=[max(-w/d for w,d in zip(weights,direction)if d>0),
              min(-w/d for w,d in zip(weights,direction)if d<0)]
    point=list(map(F,('6/5','1/60','1','11/10','21/20')))
    h=[sum(a*b for a,b in zip(row,point))for row in BASIS]
    costs=[sum(c*p for c,p in zip(col,h))**2 for col in cols]
    dual=solve([[row[j]for row in A]for j in selected],[costs[j]for j in selected])
    sums=[sum(c*p for c,p in zip(col,h))for col in allcols]
    slacks=[s*s-sum(c*p for c,p in zip(col,dual))for col,s in zip(allcols,sums)]
    assert min(slacks)>=0 and len(set(sums))==14
    assert {tuple(allcols[i])for i,s in enumerate(slacks)if not s}=={tuple(cols[i])for i in selected}
    # At the genuine unique global optimum, exactly the central cells are tight.
    global_cost=[sum(c*p for c,p in zip(col,case['potential']))**2 for col in allcols]
    global_dual=solve([[F(c)for c in col]for col in cols],
                      [sum(c*p for c,p in zip(col,case['potential']))**2 for col in cols])
    global_slacks=[cost-sum(c*p for c,p in zip(col,global_dual))for col,cost in zip(allcols,global_cost)]
    assert min(global_slacks)>=0
    assert {tuple(allcols[i])for i,s in enumerate(global_slacks)if not s}==set(cols)
    return dict(parameters=[7,3,3,5],layer=1,central_columns=cols,all_columns=allcols,
        margins=doc['b'][:8],support=selected,weights=weights,direction=direction,
        quadratic_matrix=matrix,parameter_interval=interval,point=point,
        raw_potential=h,lower_dual=dual,slacks=slacks,projection_sums=sums,
        global_lower_dual=global_dual,global_slacks=global_slacks)


def build():
    cases=[make_case(p)for p in ((7,3,3,5),(11,3,4,26))]
    central={}
    for layer in (1,2):
        cols,A,items=circuits(layer)
        central[str(layer)]=dict(columns=cols,circuits=items,
            margin_rank=len(rref(A,[F(0)]*len(A))[2]))
    return dict(schema='finite-causal/central-circuits-v1',
        scope='Two global rational controls; active central curved edge; complete central circuit classification.',
        cases=cases,central=central,edge=edge(cases[0]),
        exposure_identities=dict(first_family=[[5,2,4,1],[6,2,4,0]],
                                 second_family=[[0,2,4,6],[1,2,4,5]]))


if __name__=='__main__':
    signal.alarm(460)
    Path(sys.argv[1]).write_text(json.dumps(build(),default=str,indent=2,sort_keys=True)+'\n')
