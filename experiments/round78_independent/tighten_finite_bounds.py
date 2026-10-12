"""Tighten exactly the seven previously proved but unenumerated bounds."""
import argparse
from collections import Counter,defaultdict
from fractions import Fraction as F
import hashlib
import json
from math import ceil
from pathlib import Path
import signal
import time

from experiments.round40_central.rational_lp import feasible
from experiments.round76_independent.linear import serialize
from .margin_cones import margins
from .finite_profile_reduction import enumerate_profiles

HERE=Path(__file__).resolve().parent


def fixed_bound(source,K):
    matrix=[];rhs=[]
    target=(-1,0,0,K,K,0)
    for j,value in enumerate(target):
        row=[r[j] for _,r,_ in source]
        matrix.extend((row,[-x for x in row]));rhs.extend((value,-value))
    weights=feasible(matrix,rhs)
    if weights is None:return None
    assert min(weights)>=0
    total=tuple(sum(w*r[j] for w,(_,r,_) in zip(weights,source)) for j in range(6))
    assert total==target
    return dict(K=K,weights=weights,total_row=total,
                strict_upper_bound_l_and_r=3*K,max_l_and_r=ceil(3*K)-1,
                active=[dict(name=name,row=row,weight=w) for w,(name,row,strict) in zip(weights,source) if w])


def run(input_path,output):
    started=time.monotonic();data=json.loads(input_path.read_text());records=[];labels=defaultdict(list);attempts=[]
    for old in data['records']:
        record=dict(old)
        if old['status']=='FINITE_BOUND_NOT_ENUMERATED':
            cells=tuple((kind,tuple(cell)) for kind,cell in old['cells']);context=tuple(old['context']);sign=old['sign']
            source=margins(cells,context,sign);bound=None
            for K in range(1,ceil(F(old['bound']['K']))):
                candidate=fixed_bound(source,F(K))
                attempts.append(dict(source_index=old['source_index'],context=context,sign=sign,K=K,
                                     found_exact_bound=candidate is not None))
                if candidate is not None:bound=candidate;break
            if bound is None:
                bound={key: (F(value) if key=='K' else value) for key,value in old['bound'].items()}
            enumeration=enumerate_profiles(cells,context,sign,bound['max_l_and_r'])
            record.update(status='EXCLUDED_BY_FINITE_CP_REDUCTION' if not enumeration['CP_margin_feasible'] else 'CP_MARGIN_PROFILES_REMAIN',
                          bound=bound,enumeration=enumeration,prior_proven_bound=old['bound'],bound_tightening_attempted=True)
            print(old['source_index'],context,sign,'K',bound['K'],'Lmax',bound['max_l_and_r'],record['status'],
                  'profiles',len(enumeration['CP_margin_feasible']),flush=True)
        records.append(record);labels[record['source_index']].append(record)
        with output.with_suffix('.jsonl').open('a') as journal:journal.write(json.dumps(serialize(record))+'\n')
    closed=[i for i,rows in labels.items() if all(r['status'].startswith('EXCLUDED_') for r in rows)]
    result=dict(status='EXACT_UNIFORM_FINITE_PROFILE_REDUCTION_REFINED',elapsed_seconds=time.monotonic()-started,
                parameters=dict(only_seven_previously_proved_bounds_tightened=True,arithmetic='Fraction',mass_boundaries_included=True),
                summary=dict(status_counts=Counter(row['status'] for row in records),fully_excluded_supports=closed,
                             fully_excluded_rank_counts=Counter(labels[i][0]['rank'] for i in closed)),
                attempts=attempts,records=records,
                scope='Failed multiplier discovery is not a lower-bound impossibility; all retained successful bounds are checked by exact substitution.',
                input_sha256=hashlib.sha256(input_path.read_bytes()).hexdigest(),source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    output.write_text(json.dumps(serialize(result),indent=2)+'\n')
    print(json.dumps(serialize({k:v for k,v in result.items() if k not in ('records','attempts')}),indent=2))


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--input',type=Path,default=HERE/'finite_profile_reduction.json')
    parser.add_argument('--output',type=Path,default=HERE/'tightened_profile_reduction.json')
    args=parser.parse_args();signal.alarm(540)
    output=args.output
    if output.is_dir() or not output.suffix:output=output/'tightened_profile_reduction.json'
    output.parent.mkdir(parents=True,exist_ok=True)
    if output.with_suffix('.jsonl').exists():raise FileExistsError(output.with_suffix('.jsonl'))
    run(args.input,output)


if __name__=='__main__':main()
