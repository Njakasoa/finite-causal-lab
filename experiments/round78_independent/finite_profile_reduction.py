"""Exact margin bounds reducing selected phases to finitely many CP profiles.

Each bound is a substituted rational Farkas identity K(p+q)-1 >= 0.
The resulting integer enumeration includes singleton hard intervals.
"""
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
from experiments.round76_independent.linear import dot,serialize
from experiments.round76_independent.model import pencil,margin_map,profile_rhs,hard_cells,anchored_hard_family
from experiments.round76_independent.search_cp import cp_class
from .margin_cones import margins
from .discover_margin_certificates import find_certificate

HERE=Path(__file__).resolve().parent


def find_bound(source):
    matrix=[];rhs=[]
    for j,target in enumerate((-1,0,0,0,0,0)):
        row=[r[j] for _,r,_ in source]+[-int(j in (3,4))]
        matrix.extend((row,[-x for x in row]));rhs.extend((target,-target))
    solution=feasible(matrix,rhs)
    if solution is None:return None
    weights,K=solution[:-1],solution[-1]
    total=tuple(sum(w*r[j] for w,(_,r,_) in zip(weights,source)) for j in range(6))
    assert K>0 and total==(-1,0,0,K,K,0) and min(weights)>=0
    return dict(K=K,weights=weights,total_row=total,
                strict_upper_bound_l_and_r=3*K,max_l_and_r=ceil(3*K)-1,
                active=[dict(name=name,row=row,weight=w) for w,(name,row,strict) in zip(weights,source) if w])


def enumerate_profiles(cells,context,sign,max_value):
    mass_map,directions,compatibility=margin_map(2,cells)
    assert not directions
    feasible_profiles=[];counts=Counter()
    for l in range(3,max_value+1):
        for r in range(3,max_value+1):
            if not (2*l>r and 2*r>l):continue
            for a in range(1,l):
                if not 0<a-sign<l:continue
                for b in range(1,r):
                    if not 0<b+sign<r:continue
                    counts['positive_integer_profiles']+=1
                    target=profile_rhs(2,F(a,l),F(b,r),F(1,l),F(1,r),sign)
                    if any(dot(row,target) for row in compatibility):
                        counts['soft_compatibility_failed']+=1;continue
                    sm=[dot(row,target) for row in mass_map]
                    if min(sm)<0:counts['soft_nonnegativity_failed']+=1;continue
                    ht=profile_rhs(1,F(a,l),F(b,r),F(1,l),F(1,r),sign)
                    family=anchored_hard_family(hard_cells(*context),ht)
                    if family is None:counts['hard_nonnegativity_failed']+=1;continue
                    cp=cp_class(l,r,a,b,sign)
                    if cp is None:counts['CP_failed']+=1;continue
                    counts['CP_margin_feasible']+=1
                    feasible_profiles.append(dict(profile=(l,r,a,b,sign),CP=cp,soft_masses=sm,hard_interval=family[-1],
                                                  endpoint_or_singleton_retained=True))
    return dict(counts=counts,CP_margin_feasible=feasible_profiles)


def run(input_path,output,max_size_bound):
    started=time.monotonic();source_data=json.loads(input_path.read_text());records=[];labels=defaultdict(list)
    for source_record in source_data['records']:
        cells=tuple((kind,tuple(cell)) for kind,cell in source_record['cells'])
        context=tuple(source_record['context']);sign=source_record['sign']
        record=dict(source_index=source_record['source_index'],rank=source_record['rank'],cells=cells,context=context,sign=sign)
        if source_record['certificate']:
            record.update(status='EXCLUDED_BY_MARGIN_FARKAS',certificate=source_record['certificate'])
        else:
            bound=find_bound(margins(cells,context,sign))
            if bound is None:
                record.update(status='NO_FINITE_MARGIN_BOUND')
            elif bound['max_l_and_r']>max_size_bound:
                record.update(status='FINITE_BOUND_NOT_ENUMERATED',bound=bound)
            else:
                enumeration=enumerate_profiles(cells,context,sign,bound['max_l_and_r'])
                record.update(status='EXCLUDED_BY_FINITE_CP_REDUCTION' if not enumeration['CP_margin_feasible'] else 'CP_MARGIN_PROFILES_REMAIN',
                              bound=bound,enumeration=enumeration)
                print(record['source_index'],context,sign,record['status'],'Lmax',bound['max_l_and_r'],
                      'profiles',len(enumeration['CP_margin_feasible']),flush=True)
        records.append(record);labels[record['source_index']].append(record)
        with output.with_suffix('.jsonl').open('a') as journal:journal.write(json.dumps(serialize(record))+'\n')
    closed=[i for i,rows in labels.items() if all(r['status'].startswith('EXCLUDED_') for r in rows)]
    result=dict(status='EXACT_UNIFORM_FINITE_PROFILE_REDUCTION',elapsed_seconds=time.monotonic()-started,
                parameters=dict(max_enumerated_proven_l_r_bound=max_size_bound,arithmetic='Fraction',mass_boundaries_included=True),
                scope='Only records with an exact Farkas bound followed by its full finite integer enumeration are excluded. No other bounded absence is a theorem.',
                summary=dict(status_counts=Counter(row['status'] for row in records),fully_excluded_supports=closed,
                             fully_excluded_rank_counts=Counter(labels[i][0]['rank'] for i in closed)),records=records,
                input_sha256=hashlib.sha256(input_path.read_bytes()).hexdigest(),
                source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    output.write_text(json.dumps(serialize(result),indent=2)+'\n')
    print(json.dumps(serialize({k:v for k,v in result.items() if k!='records'}),indent=2))


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--input',type=Path,default=HERE/'margin_certificates.json')
    parser.add_argument('--output',type=Path,default=HERE/'finite_profile_reduction.json')
    parser.add_argument('--max-enumerated-bound',type=int,default=24)
    args=parser.parse_args();signal.alarm(540)
    output=args.output
    if output.is_dir() or not output.suffix:output=output/'finite_profile_reduction.json'
    output.parent.mkdir(parents=True,exist_ok=True)
    if output.with_suffix('.jsonl').exists():raise FileExistsError(output.with_suffix('.jsonl'))
    run(args.input,output,args.max_enumerated_bound)


if __name__=='__main__':main()
