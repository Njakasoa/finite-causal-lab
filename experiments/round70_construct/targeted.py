"""Exact rational grid on the three resistant114- profile simplexes.

This is a bounded sample construction, never a uniform positivity proof.
All barycentric boundary faces are included; contrast roots use Sturm.
"""
import argparse
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import hashlib
import json
import signal
import time

from experiments.round70_construct.search import ROOT,HERE,encode,physical,classify
from experiments.round68.model import reconstruct
from experiments.round68.inequalities import sources
from experiments.round66_review.model import reconstruct as independent_profile,margin_rows
from experiments.round64_review.coverage import verify as verify_coverage


def compositions(total,length):
    if length==1:
        yield(total,);return
    for first in range(total+1):
        for rest in compositions(total-first,length-1):yield(first,)+rest


def main():
    signal.alarm(540);started=time.monotonic()
    parser=argparse.ArgumentParser();parser.add_argument('--degree',type=int,default=12);parser.add_argument('--max-seconds',type=int,default=480);parser.add_argument('--output',type=Path,required=True);args=parser.parse_args()
    assert not args.output.exists()
    archive=json.loads((ROOT/'experiments/round69/pilot_integer_gaps_first_cells.json').read_text())
    data=next(case['domain'] for case in archive['cases'] if (case['index'],case['sign'])==(114,-1))
    geometry=verify_coverage(data,margin_rows(independent_profile(114,-1,1,0,1),-1))
    points=[tuple(map(F,p)) for p in data['vertices']]
    model=reconstruct(114,-1,1,0,1);names,polys=sources(114,-1,1,0,1,exact_co=True,a_low_co=True);necessary=list(zip(names,polys[2:]))
    counters=Counter();roots=[];degeneracies=[];negative=[];blocks=[];minima=[];ledger=hashlib.sha256();seen=set();stopped=False
    out={'status':'RUNNING','parameters':{'degree':args.degree,'simplex_numbers':[0,3,4],'context':[1,0,1],'index':114,'sign':-1,'max_seconds':args.max_seconds},'geometry':geometry,'stationary_roots':roots,'degeneracies':degeneracies,'nonpositive_Q_samples':negative,'minimum_Q_samples':minima,'blocks':blocks}
    def save():
        out.update(counters=dict(counters),ledger_sha256=ledger.hexdigest(),elapsed_seconds=time.monotonic()-started,stopped_at_time_budget=stopped)
        args.output.write_text(json.dumps(out,indent=2,default=str)+'\n')
    for number in (0,3,4):
        simplex=data['simplices'][number];vertices=[points[i] for i in simplex];before=dict(counters);minimum=None
        rational=set()
        for weights in compositions(args.degree,5):rational.add(tuple(sum(w*v[axis] for w,v in zip(weights,vertices))/args.degree for axis in range(4)))
        if number==0:
            rational.add(tuple(sum(w*v[axis] for w,v in zip((4,4,0,2,0),vertices))/10 for axis in range(4)))
        for point in sorted(rational):
            if point in seen:continue
            if time.monotonic()-started>args.max_seconds:stopped=True;break
            seen.add(point);counters['profile_cases']+=1
            if not physical(point,-1):counters['nonphysical_samples']+=1;continue
            result,records=classify(114,-1,point,model,necessary,counters);roots.extend(records)
            if 'degeneracy' in result:degeneracies.append(result['degeneracy']);counters['identically_zero_resultants']+=1
            else:
                counters['marginally_feasible_cases']+=1
                value=F(result['minimum_Q_sample'][1])
                if minimum is None or value<F(minimum['minimum_Q_sample'][1]):minimum=result
                if value<=0:negative.append(result)
            ledger.update(encode([point,result,records]).encode())
        if minimum:minima.append({'simplex_number':number,**minimum})
        blocks.append({'simplex_number':number,'simplex':simplex,'proposed_rationals':len(rational),'before':before,'after':dict(counters)});save()
        if stopped:break
    out['status']='BOUNDED_TARGETED_RATIONAL_SEARCH_PARTIAL' if stopped else 'BOUNDED_TARGETED_RATIONAL_SEARCH_COMPLETE'
    out['scope']='Only rational profiles of barycentric degree<=the specified denominator on three simplexes; absence does not prove uniform exclusion. Algebraic a roots are exact; global optimality never inferred.'
    dependencies=['experiments/round69/pilot_integer_gaps_first_cells.json','experiments/round69_construct/search.py','experiments/round68/model.py','experiments/round68/inequalities.py']
    out['dependencies_sha256']={name:hashlib.sha256((ROOT/name).read_bytes()).hexdigest() for name in dependencies};save()
    print(json.dumps({key:out[key] for key in ('status','parameters','counters','ledger_sha256','elapsed_seconds','stopped_at_time_budget')},default=str),flush=True)


if __name__=='__main__':main()
