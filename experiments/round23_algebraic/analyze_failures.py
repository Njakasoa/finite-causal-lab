"""Distinguish basis artifacts from genuine nonquadratic face directions."""
from fractions import Fraction as F
from itertools import combinations_with_replacement
from pathlib import Path
import json,signal,sys,time
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))
from experiments.round21_escape.search import rref,LinearProgram,energy
from experiments.round22_minimal.factor_circuits import factor
from experiments.round23_algebraic.archive_io import load_json


def rank(A):return len(rref(A,[F(0)]*len(A))[1]) if A else 0


def parallelogram_basis(d,ids):
    columns=[tuple(F(row[i]) for row in d['A']) for i in ids];pairs={};moves=[];selected=[]
    for i,j in combinations_with_replacement(range(len(ids)),2):
        key=tuple(a+b for a,b in zip(columns[i],columns[j]));previous=pairs.setdefault(key,(i,j))
        if previous==(i,j):continue
        p,q=previous;v=[F(0)]*len(ids);v[i]+=1;v[j]+=1;v[p]-=1;v[q]-=1
        if not any(v):continue
        moves.append(v)
        if rank(selected+[v])>len(selected):selected.append(v)
    return selected,moves


def vertex_certificate(d,ids):
    d=dict(d,delta=list(map(F,d['delta'])),gauges=[list(map(F,row)) for row in d['gauges']])
    A=[[F(row[i]) for i in ids] for row in d['A']];b=list(map(F,d['b']));lp=LinearProgram(A,b);full=LinearProgram(d['A'],b);candidates=[]
    objectives=[[F(0)]*len(ids)]+[[F(int(j==i)) for j in range(len(ids))] for i in range(len(ids))]+[[-F(int(j==i)) for j in range(len(ids))] for i in range(len(ids))]
    for cost in objectives:
        v,_,_=lp.maximize(cost);w=[F(0)]*len(d['orbits'])
        for i,x in zip(ids,v):w[i]=x
        if w in candidates:continue
        candidates.append(w)
        try:E,h,cost=energy(d,w,True)
        except ValueError:continue
        _,upper,_=full.maximize(cost)
        if upper==E:
            return dict(weights=w,potential=h,energy=E,oracle_value=upper,vertices_tried=len(candidates))
    return None


def main(path,out):
    start=time.monotonic();doc=load_json(path);rows=[]
    for failure in doc['failures']:
        row=failure['row'];d=row['instance'];ids=row['optimization']['face_ids'];basis,moves=parallelogram_basis(d,ids)
        info=dict(summary=failure['summary'],parallelogram_rank=len(basis),parallelogram_count=len(moves),basis=basis)
        if row['dimension']<=3:info['vertex_certificate']=vertex_certificate(d,ids)
        rows.append(info)
        print(json.dumps(dict(parameters=failure['summary']['parameters'],dimension=row['dimension'],quadratic_span=len(basis),vertex_closed=bool(info.get('vertex_certificate')),seconds=time.monotonic()-start)),flush=True)
    out.write_text(json.dumps(dict(schema='finite-causal-lab/failure-analysis/v1',rows=rows),default=str,sort_keys=True,indent=2)+'\n')

if __name__=='__main__':
    signal.signal(signal.SIGALRM,lambda *_: (_ for _ in ()).throw(TimeoutError('590 seconds')));signal.alarm(590)
    main(Path(sys.argv[1]),Path(sys.argv[2]))
