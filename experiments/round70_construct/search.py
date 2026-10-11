"""Exact stationary-root search, continuous rational profiles then bounded CP.

Uses only stdlib and frozen exact primitives. One process, alarm540s.
No profile Bernstein computation and no claim from a bounded absence.
"""
import argparse
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import lcm
from pathlib import Path
from random import Random
import hashlib
import json
import signal
import time

from experiments.round69_construct.search import fixed,split,primitive,isolated_roots,replace_t,margin_feasible,active_dual_slacks,mul,add,scale,val
from experiments.round52_arithmetic.realization import realize
from experiments.round68.model import reconstruct
from experiments.round68.inequalities import sources
from experiments.round66_review.model import reconstruct as independent_profile,margin_rows
from experiments.round64_review.coverage import verify as verify_coverage

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
CONTEXTS=((114,-1),(114,1),(115,1))


def encode(value):return json.dumps(value,sort_keys=True,separators=(',',':'),default=str)


def profile_record(point,sign):
    alpha,rho,p,q=point;l,r=1/p,1/q;a0,b0=alpha/p,rho/q
    populations=(l-a0,a0,r-b0,b0,l-a0+sign,a0-sign,r-b0-sign,b0+sign)
    integers=all(x.denominator==1 for x in (l,r,a0,b0))
    cp=realize(*map(int,(l,r,a0,b0)),sign) if integers else None
    return {'point':list(map(str,point)),'l_r_a0_b0':list(map(str,(l,r,a0,b0))),'populations':list(map(str,populations)),'integer_profile':integers,'CP_class':cp}


def physical(point,sign):
    alpha,rho,p,q=point
    if min(p,q,2*p-q,2*q-p)<=0:return False
    return min(alpha,1-alpha,rho,1-rho,alpha-sign*p,1-alpha+sign*p,rho+sign*q,1-rho-sign*q)>0


def classify(index,sign,point,model,necessary,counters):
    angular=split(fixed(model['angular'],point));radial=split(fixed(model['radial'],point))
    E=add(mul(angular[0],radial[1]),scale(mul(angular[1],radial[0]),-1))
    resultant=primitive(E)
    metadata=profile_record(point,sign)|{'index':index,'sign':sign,'context':[1,0,1]}
    if not any(resultant):return {'degeneracy':metadata|{'reason':'identically_zero_resultant','angular':angular,'radial':radial}},[]
    roots=isolated_roots(resultant);counters['isolated_roots']+=len(roots)
    records=[]
    for root in roots:
        if root.sign(angular[1]):N,D=scale(angular[0],-1),angular[1]
        elif root.sign(radial[1]):N,D=scale(radial[0],-1),radial[1]
        elif root.sign(angular[0]) or root.sign(radial[0]):
            records.append(metadata|{'status':'INCONSISTENT_ZERO_T_SLOPES','root':root.record(),'resultant':list(map(str,resultant))});counters['inconsistent_zero_t_slopes']+=1;continue
        else:
            records.append(metadata|{'status':'FREE_T_UNRESOLVED','root':root.record(),'resultant':list(map(str,resultant))});counters['free_t_unresolved']+=1;continue
        if root.sign(D)<0:N,D=scale(N,-1),scale(D,-1)
        assert root.sign(D)>0
        assert root.sign(add(mul(angular[0],D),mul(angular[1],N)))==0
        assert root.sign(add(mul(radial[0],D),mul(radial[1],N)))==0
        checks=[('t>1',add(N,scale(D,-1)),True),('weak_exposure',add(mul([F(1),F(1),F(-1)],D),scale(N,-1)),False)]
        checks +=[(name,replace_t(fixed(poly,point),N,D),name=='R') for name,poly in necessary]
        checked=[];failure=None
        for name,poly,strict in checks:
            direction=root.sign(poly);checked.append([name,direction])
            if direction<0 or (strict and direction==0):
                failure={'constraint':name,'sign':direction,'polynomial':list(map(str,poly))};counters['reject:'+name]+=1;break
        record=metadata|{'root':root.record(),'resultant':list(map(str,resultant)),'t_numerator':list(map(str,N)),'t_denominator':list(map(str,D)),'checked_signs':checked,'global_optimality_established':False}
        if failure:record.update(status='STATIONARY_ROOT_NECESSARY_REJECTED',rejection=failure)
        else:
            counters['necessary_stationary_candidates']+=1;dual=[]
            for layer in (1,2):
                for name,poly in active_dual_slacks(model,layer):
                    cleared=replace_t(fixed(poly,point),N,D);direction=root.sign(cleared)
                    dual.append({'cell':name,'sign':direction,'polynomial':list(map(str,cleared))})
            failed=[row for row in dual if row['sign']<0]
            label='CP' if metadata['CP_class'] else 'INTEGER_NONCP' if metadata['integer_profile'] else 'RELAXED_RATIONAL'
            record.update(status=label+('_LAYER_DUALS_REJECTED' if failed else '_STATIONARY_LAYER_DUALS_FEASIBLE'),dual_slacks=dual)
            counters['full_layer_duals_rejected' if failed else 'full_layer_duals_passed']+=1
        record['root']=root.record();records.append(record)
    C=model['C_t'].evaluate(point+(F(0),F(0)));factor=36*C*(point[2]+point[3]);assert factor>0
    qpoly=scale(E,1/factor)
    samples=[(a,val(qpoly,a)) for a in (F(1,2),F(5,8),F(3,4),F(7,8),F(1))]
    minimum=min(samples,key=lambda item:item[1])
    return {'resultant_degree':len(resultant)-1,'root_count':len(roots),'minimum_Q_sample':[str(x) for x in minimum],'profile':metadata,'Q_polynomial':list(map(str,qpoly))},records


def rational_points(data,seed):
    points=[tuple(map(F,v)) for v in data['vertices']];seen=set(points)
    center=tuple(sum(v[i] for v in points)/len(points) for i in range(4));seen.add(center)
    for left,right in combinations(points,2):seen.add(tuple((x+y)/2 for x,y in zip(left,right)))
    for vertex in points:
        for epsilon in (F(1,2),F(1,8),F(1,64)):
            seen.add(tuple((1-epsilon)*x+epsilon*y for x,y in zip(vertex,center)))
    random=Random(seed)
    for simplex in data['simplices']:
        vertices=[points[i] for i in simplex]
        seen.add(tuple(sum(v[i] for v in vertices)/len(vertices) for i in range(4)))
        for _ in range(20):
            weights=[random.randint(1,17) for _ in vertices];total=sum(weights)
            seen.add(tuple(sum(w*v[i] for w,v in zip(weights,vertices))/total for i in range(4)))
    return sorted(seen)


def main():
    signal.alarm(540);started=time.monotonic()
    parser=argparse.ArgumentParser();parser.add_argument('--mode',choices=('continuous','cp'),default='continuous');parser.add_argument('--max-size',type=int,default=30);parser.add_argument('--max-seconds',type=int,default=480);parser.add_argument('--output',type=Path,required=True);args=parser.parse_args()
    assert not args.output.exists(),'Preserve previous data: choose a new output.'
    models={key:reconstruct(*key,1,0,1) for key in CONTEXTS};necessary={}
    for key in CONTEXTS:
        names,polys=sources(*key,1,0,1,exact_co=True,a_low_co=True);necessary[key]=list(zip(names,polys[2:]))
    counters=Counter();roots=[];degeneracies=[];negative=[];minima={};blocks=[];ledger=hashlib.sha256();stopped=False
    out={'status':'RUNNING','parameters':{'mode':args.mode,'max_size':args.max_size,'max_seconds':args.max_seconds,'seed':7001,'context':[1,0,1],'a_interval':['1/2','1'],'a_upper_excluded':True,'t_strict_lower':'1'},'stationary_roots':roots,'degeneracies':degeneracies,'nonpositive_Q_samples':negative,'blocks':blocks}
    def process(index,sign,point):
        nonlocal stopped
        if time.monotonic()-started>args.max_seconds:stopped=True;return
        counters['profile_cases']+=1
        if not physical(point,sign):counters['nonphysical_samples']+=1;return
        if not margin_feasible(models[index,sign],point):counters['marginally_empty_cases']+=1;ledger.update(encode([index,sign,point,'marginally_empty']).encode());return
        counters['marginally_feasible_cases']+=1
        result,records=classify(index,sign,point,models[index,sign],necessary[index,sign],counters)
        roots.extend(records)
        if 'degeneracy' in result:
            degeneracies.append(result['degeneracy']);counters['identically_zero_resultants']+=1
        else:
            value=F(result['minimum_Q_sample'][1]);key=f'{index}:{sign}'
            if key not in minima or value<F(minima[key]['minimum_Q_sample'][1]):minima[key]=result
            if value<=0:negative.append(result)
        ledger.update(encode([index,sign,point,result,records]).encode())
    def save():
        out.update(counters=dict(counters),minimum_Q_samples=minima,ledger_sha256=ledger.hexdigest(),elapsed_seconds=time.monotonic()-started,stopped_at_time_budget=stopped)
        args.output.write_text(json.dumps(out,indent=2,default=str)+'\n')
    if args.mode=='continuous':
        archived=json.loads((ROOT/'experiments/round69/pilot_integer_gaps_first_cells.json').read_text())
        for case in archived['cases']:
            key=case['index'],case['sign'];data=case['domain']
            geometry=verify_coverage(data,margin_rows(independent_profile(*key,1,0,1),key[1]))
            points=rational_points(data,7001+key[0]+key[1]);before=dict(counters)
            for point in points:
                process(*key,point)
                if stopped:break
            blocks.append({'index':key[0],'sign':key[1],'sample_points':len(points),'geometry':geometry,'before':before,'after':dict(counters)})
            save()
            if stopped:break
    else:
        for l,r in product(range(3,args.max_size+1),repeat=2):
            if 2*l<=r or 2*r<=l or l==r:continue
            before=dict(counters)
            for a0,b0,sign in product(range(1,l),range(1,r),(-1,1)):
                populations=(l-a0,a0,r-b0,b0,l-a0+sign,a0-sign,r-b0-sign,b0+sign)
                if min(populations)<=0:continue
                counters['positive_integer_profiles']+=1
                if realize(l,r,a0,b0,sign) is None:continue
                counters['CP_profiles']+=1;point=F(a0,l),F(b0,r),F(1,l),F(1,r)
                for index in (114,115):
                    if (index,sign) in CONTEXTS:process(index,sign,point)
                    if stopped:break
                if stopped:break
            blocks.append({'l':l,'r':r,'before':before,'after':dict(counters)});save()
            if stopped:break
    out['status']='BOUNDED_EXACT_SEARCH_PARTIAL' if stopped else 'BOUNDED_EXACT_SEARCH_COMPLETE'
    out['scope']='Continuous samples or bounded CP profiles only. Exact stationary roots are separated from CP realization, layer dual feasibility and any global saddle.'
    deps=['experiments/round69_construct/search.py','experiments/round69_construct/resultants.json','experiments/round69/pilot_integer_gaps_first_cells.json','experiments/round68/model.py','experiments/round68/inequalities.py','experiments/round52_arithmetic/realization.py']
    out['dependencies_sha256']={name:hashlib.sha256((ROOT/name).read_bytes()).hexdigest() for name in deps};save()
    print(json.dumps({key:out[key] for key in ('status','parameters','counters','ledger_sha256','elapsed_seconds','stopped_at_time_budget')},default=str),flush=True)


if __name__=='__main__':main()
