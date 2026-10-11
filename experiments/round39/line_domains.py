"""Closed necessary parameter domains for two-pair line events.

Fourier-Motzkin producer supplies only linear constraints here. The
triangulation implementation is Sol's shared exact polytope routine; it
is not an independent triangulation audit. All feasible integer profiles
are included, but points of this relaxation need not be CP-realizable.
"""
from fractions import Fraction as F
from pathlib import Path
import json,signal,sys,time
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT/'experiments/round39_central'))
import piA_polytope as polytope
from affine_phase_feasibility import constraints,simplify
from phase_tables import supports

def domain(s,triangle,ordering,event):
    events,_=supports('1000',ordering,triangle,0);phase=2*events.index(event)
    initial,names=constraints('1000',ordering,triangle,phase,s)
    assert all(not row[5] for row,_ in initial),'unexpected free soft mass'
    reduced,contradiction=simplify([(row,strict,{i:F(1)}) for i,(row,strict) in enumerate(initial)])
    if contradiction:return {'status':'EMPTY','s':s,'triangle':triangle,'ordering':ordering,'event':event,'phase':phase}
    rows=[('generic_'+str(i),tuple(row[:5])) for i,(row,_,_) in enumerate(reduced)]
    original=polytope.inequalities
    try:
        polytope.inequalities=lambda _s,_triangle:rows
        doc=polytope.domain(s,triangle)
    finally:polytope.inequalities=original
    doc.update(status='CLOSED_RELAXATION',ordering=ordering,event=event,phase=phase)
    return doc

def main():
    start=time.monotonic();records=[]
    for s in (-1,1):
        for tri in ('low','high'):
            for order in ('A<B','A>B'):
                for event in ('p01','p10'):
                    try:doc=domain(s,tri,order,event)
                    except (AssertionError,IndexError) as exc:doc={'status':'UNRESOLVED_EMPTY_OR_LOWER_DIMENSIONAL','s':s,'triangle':tri,'ordering':order,'event':event,'error':type(exc).__name__}
                    records.append(doc);print(s,tri,order,event,doc['status'],len(doc.get('vertices',[])),len(doc.get('simplices',[])),flush=True)
    result={'scope':'closed real relaxation and candidate pulling triangulations; no energetic conclusion','elapsed_seconds':time.monotonic()-start,'domains':records};Path(sys.argv[1]).write_text(json.dumps(result,default=str,indent=2,sort_keys=True)+'\n')
if __name__=='__main__':signal.alarm(470);main()
