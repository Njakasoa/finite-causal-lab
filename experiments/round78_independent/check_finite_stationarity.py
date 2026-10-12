"""Exact full-interval stationarity on the finitely reduced CP profiles.

The finite lists are exhaustive only because each domain has its own proved
Farkas population bound. Declared zero-mass columns remain exposed.
"""
import argparse
from collections import Counter,defaultdict
from fractions import Fraction as F
import hashlib
from itertools import combinations
import json
from pathlib import Path
import signal
import time

from experiments.round76_independent.linear import determinant,dot,serialize,solve,rank
from experiments.round76_independent.model import (pencil,at_parameter,exposed_dual,ALL_CELLS,
                                                  column,raw_row,threshold_rows,dual_map)
from experiments.round76_independent.pencil import reconstruct,line_numerator
from experiments.round76_independent.search_cp import isolated_root,sign_at_root,classify
from experiments.round76_independent import polynomial as P

HERE=Path(__file__).resolve().parent


def positive_definite(matrix):
    minors=[determinant([row[:k] for row in matrix[:k]]) for k in range(1,6)]
    assert min(minors)>0
    return minors


def endpoint(data,theta):
    solution=solve(at_parameter(data,theta),data['rhs'])
    assert solution is not None and not solution[1]
    vector=solution[0]
    circuit=dot(vector,[dot(row,vector) for row in data['D']])
    result=dict(theta=theta,potential=vector,hard_circuit=circuit,
                hard_masses=[b+theta*d for b,d in zip(data['hard_base'],data['hard_direction'])],
                soft_masses=data['soft_masses'],declared_zero_mass_cells_remain_tight=True)
    if circuit:
        result['status']='EXCLUDED_DECLARED_HARD_CIRCUIT';return result
    x,y,z,u,w=vector
    eh,lh,order=data['context']
    branch=x>max(z,u)>0 and w>0
    if eh!=lh:branch=branch and ((w<x) if order<0 else (w>x))
    if not branch:
        result['status']='EXCLUDED_STRICT_BRANCH';return result
    hard=exposed_dual(1,data['hard_cells'],vector)
    soft=exposed_dual(2,data['soft_cells'],vector)
    if hard is None or soft is None:
        result['status']='EXCLUDED_FULL_REDUCED_COSTS';return result
    result.update(status='VALID_RATIONAL_FULL_STATIONARITY_CANDIDATE',hard_dual=hard,soft_dual=soft)
    return result


def full_algebraic_duals(data,certificate,root):
    """Check all 28 reduced costs in Q(theta), including the free rank5 price."""
    nums=certificate['potential_numerators']
    def cost(layer,cell):
        value=line_numerator(raw_row(layer,*cell),certificate)
        return P.mul(value,value)
    def evaluate_sign(poly):
        sign,proof=sign_at_root(poly,root)
        assert sign is not None
        return sign,proof
    answers=[]
    for layer,cells in ((1,data['hard_cells']),(2,data['soft_cells'])):
        costs=[cost(layer,cell) for cell in cells]
        if layer==1:
            chosen=next(indices for indices in combinations(range(len(cells)),6)
                        if rank([list(column(layer,*cells[i])) for i in indices])==6)
            rows=[list(column(layer,*cells[i])) for i in chosen]
            selected=[costs[i] for i in chosen]
            degree=max(len(poly) for poly in selected)
            coefficients=[]
            for j in range(degree):
                answer=solve(rows,[poly[j] if j<len(poly) else F(0) for poly in selected])
                assert answer is not None and not answer[1]
                coefficients.append(answer[0])
            dual=[P.trim(tuple(row[i] for row in coefficients)) for i in range(6)]
        else:
            price_map,free=dual_map(cells)
            dual=[]
            for row in price_map:
                poly=(F(0),)
                for value,price in zip(row,costs):poly=P.add(poly,P.scale(price,value))
                dual.append(poly)
            if free:
                lower,upper,_=threshold_rows(cells)
                def extremum(rows,maximize):
                    chosen=None
                    for row in rows:
                        poly=line_numerator(row,certificate)
                        if chosen is None:chosen=poly;continue
                        sign,_=evaluate_sign(P.sub(poly,chosen))
                        if (sign>0 if maximize else sign<0):chosen=poly
                    return chosen
                lo,hi=extremum(lower,True),extremum(upper,False)
                zeta=P.scale(P.add(lo,hi),F(1,2)) if lo is not None and hi is not None else lo if lo is not None else hi
                assert zeta is not None
                pi=P.add(P.mul(nums[2],nums[2]),P.scale(P.mul(nums[2],P.add(nums[1],zeta)),2))
                dual=[P.add(poly,P.scale(pi,value)) for poly,value in zip(dual,free[0])]
        slacks=[]
        for cell in ALL_CELLS:
            price=(F(0),)
            for value,poly in zip(column(layer,*cell),dual):price=P.add(price,P.scale(poly,value))
            slack=P.sub(cost(layer,cell),price);sign,proof=evaluate_sign(slack)
            slacks.append(dict(cell=cell,numerator=slack,sign=sign,proof=proof))
        declared=[slacks[ALL_CELLS.index(cell)] for cell in cells]
        assert all(row['sign']==0 for row in declared)
        if min(row['sign'] for row in slacks)<0:
            return dict(status='EXCLUDED_FULL_REDUCED_COSTS',layer=layer,slacks=slacks)
        answers.append(dict(layer=layer,dual_numerators=dual,slacks=slacks))
    return dict(status='VALID_ALGEBRAIC_FULL_STATIONARITY_CANDIDATE',layers=answers)


def check_profile(source_record,profile_record):
    cells=tuple((kind,tuple(cell)) for kind,cell in source_record['cells'])
    context=tuple(source_record['context']);profile=tuple(profile_record['profile'])
    data=pencil(*profile,cells,*context)
    assert data is not None
    lo,hi=data['interval']
    assert (lo,hi)==tuple(map(F,profile_record['hard_interval']))
    result=dict(profile=profile,context=context,cells=cells,interval=(lo,hi),
                endpoint_PD_minor_lists=[positive_definite(at_parameter(data,t)) for t in sorted({lo,hi})])
    endpoints=[endpoint(data,t) for t in sorted({lo,hi})]
    result['endpoints']=endpoints
    if any(row['status'].startswith('VALID_') for row in endpoints):
        result['status']='VALID_ENDPOINT_CANDIDATE';return result
    if lo==hi:
        result['status']='EXCLUDED_SINGLETON';return result
    certificate=reconstruct(data);root=isolated_root(certificate,data['interval'])
    result.update(determinant=certificate['determinant'],potential_numerators=certificate['potential_numerators'],
                  critical_polynomial=certificate['critical_polynomial'],root=root)
    if root['status']=='NO_INTERIOR_ROOT':
        result['status']='EXCLUDED_NO_INTERIOR_ROOT';return result
    if root['status']=='FLAT':
        # E''=0 entails Dv=0 on the PD interval, so x=0 by IC76.
        assert certificate['potential_numerators'][0]==(F(0),)
        result['status']='EXCLUDED_FLAT_X_ZERO';return result
    classification=classify(data,certificate,root);result['classification']=classification
    if classification['status']=='EXACT_NECESSARY_CONDITION_FAILED':
        result['status']='EXCLUDED_INTERIOR_NECESSARY_SIGN';return result
    if classification['status']=='UNRESOLVED_ROOT_SIGNS':
        result['status']='UNRESOLVED_INTERIOR_ROOT_SIGNS';return result
    dual=full_algebraic_duals(data,certificate,root);result['full_dual_verification']=dual
    result['status']='VALID_INTERIOR_CANDIDATE' if dual['status'].startswith('VALID_') else 'EXCLUDED_INTERIOR_FULL_DUAL'
    return result


def run(input_path,output):
    started=time.monotonic();source=json.loads(input_path.read_text());records=[];labels=defaultdict(list)
    counts=Counter();profile_count=0
    for old in source['records']:
        record=dict(old)
        if old['status']=='CP_MARGIN_PROFILES_REMAIN':
            checked=[]
            for profile in old['enumeration']['CP_margin_feasible']:
                result=check_profile(old,profile);checked.append(result);counts[result['status']]+=1;profile_count+=1
            record['stationarity_checks']=checked
            record['status']='EXCLUDED_BY_FINITE_STATIONARITY' if all(row['status'].startswith('EXCLUDED_') for row in checked) else 'STATIONARITY_CANDIDATE_OR_UNRESOLVED'
            print(old['source_index'],old['context'],old['sign'],record['status'],dict(Counter(r['status'] for r in checked)),flush=True)
        records.append(record);labels[record['source_index']].append(record)
        with output.with_suffix('.jsonl').open('a') as journal:journal.write(json.dumps(serialize(record))+'\n')
    closed=[i for i,rows in labels.items() if all(r['status'].startswith('EXCLUDED_') for r in rows)]
    result=dict(status='EXACT_FINITE_STATIONARITY_CHECK',elapsed_seconds=time.monotonic()-started,
                parameters=dict(all_proven_finite_CP_lists=True,all_hard_endpoints=True,singletons=True,
                                declared_zero_mass_cells_remain_tight=True,arithmetic='Fraction',max_seconds=540),
                summary=dict(profile_pencils_checked=profile_count,profile_status_counts=counts,
                             record_status_counts=Counter(row['status'] for row in records),fully_excluded_supports=closed,
                             fully_excluded_rank_counts=Counter(labels[i][0]['rank'] for i in closed)),records=records,
                input_sha256=hashlib.sha256(input_path.read_bytes()).hexdigest(),
                source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    output.write_text(json.dumps(serialize(result),indent=2)+'\n')
    print(json.dumps(serialize({k:v for k,v in result.items() if k!='records'}),indent=2))


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--input',type=Path,default=HERE/'tightened_profile_reduction.json')
    parser.add_argument('--output',type=Path,default=HERE/'finite_stationarity.json')
    args=parser.parse_args();signal.alarm(540)
    output=args.output
    if output.is_dir() or not output.suffix:output=output/'finite_stationarity.json'
    output.parent.mkdir(parents=True,exist_ok=True)
    if output.with_suffix('.jsonl').exists():raise FileExistsError(output.with_suffix('.jsonl'))
    run(args.input,output)


if __name__=='__main__':main()
