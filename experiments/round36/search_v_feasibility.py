"""Bounded falsification of a universal conjecture; no sufficiency from grid."""
from fractions import Fraction as F
from pathlib import Path
import json,signal,time
from search_boundary_sign import cp
from v_projection import check
HERE=Path(__file__).resolve().parent

def run():
    start=time.monotonic();tested=0;minimum=None
    with (HERE/'v_feasibility_search.jsonl').open('w')as out:
        for m in range(6,51):
            for r in range(m//3+1,(2*m-1)//3+1):
                l=m-r
                for s in (-1,1):
                    for a in range(1,l):
                        if not 0<a-s<l:continue
                        for b in range(1,r):
                            if not 0<b+s<r:continue
                            f=F(3*a-s,3*l);g=F(3*b+s,3*r)
                            if 2*f+g>1 or f+2*g>1:continue
                            q=cp(l,r,a,b,s)
                            if q is None:continue
                            result=check(dict(parameters=[l,r,a,b,s],q_class=list(q)))
                            tested+=1;out.write(json.dumps(result,sort_keys=True)+'\n')
                            if not(result['positive_gaps']and result['y_equation_feasible']):
                                return dict(status='counterexample_found',tested=tested,result=result,seconds=time.monotonic()-start)
                            if time.monotonic()-start>440:
                                return dict(status='bounded_time_stop',tested=tested,seconds=time.monotonic()-start)
    return dict(status='bounded_search_exhausted',tested=tested,max_m=50,seconds=time.monotonic()-start,no_universal_claim=True)
if __name__=='__main__':
    signal.alarm(470);r=run();(HERE/'v_feasibility_summary.json').write_text(json.dumps(r,indent=2,sort_keys=True)+'\n');print(json.dumps(r,indent=2))
