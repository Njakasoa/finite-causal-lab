"""Exact stationary roots for a0=1, b0=r-k, s=-1 near two ratio bands."""
import argparse
from collections import Counter
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import hashlib
import json
import signal
import time

from experiments.round70_construct.search import ROOT,HERE,classify,encode
from experiments.round69_construct.search import margin_feasible
from experiments.round69_construct.search import Root,fixed,replace_t,add,scale,mul,active_dual_slacks
from experiments.round51.exact_rejection import interval
from experiments.round68.model import reconstruct
from experiments.round68.inequalities import sources
from experiments.round52_arithmetic.realization import realize


def root_interval(record,model,necessary,duals):
    data=record['root'];root=Root(list(map(F,data['polynomial'])),*map(F,data['isolating_interval']))
    N,D=map(lambda key:list(map(F,record[key])),('t_numerator','t_denominator'));point=tuple(map(F,record['point']))
    predicates=[('t>1',add(N,scale(D,-1)),True),('weak_exposure',add(mul([F(1),F(1),F(-1)],D),scale(N,-1)),False)]
    predicates +=[(name,replace_t(fixed(poly,point),N,D),name=='R') for name,poly in necessary]
    signs=[]
    for name,poly,strict in predicates:
        direction=root.sign(poly);signs.append({'name':name,'sign':direction,'strict':strict})
    dual_signs=[{'name':name,'sign':root.sign(replace_t(fixed(poly,point),N,D))} for name,poly in duals]
    for _ in range(200):
        nl,nh=interval(N,root.low,root.high);dl,dh=interval(D,root.low,root.high)
        if dl>0 and root.high-root.low<=F(1,2**30):break
        root.refine()
    assert dl>0
    bounds=[nl/dl,nl/dh,nh/dl,nh/dh]
    return {'a':root.record(),'t_interval':[str(min(bounds)),str(max(bounds))],'all_necessary_signs':signs,'layer_dual_signs':dual_signs,'negative_necessary':[row['name'] for row in signs if row['sign']<0 or (row['strict'] and row['sign']==0)],'negative_layer_duals':[row['name'] for row in dual_signs if row['sign']<0]}


def main():
    signal.alarm(540);started=time.monotonic()
    parser=argparse.ArgumentParser();parser.add_argument('--mode',choices=('pilot','band'),default='pilot');parser.add_argument('--min-l',type=int,default=100);parser.add_argument('--max-l',type=int,default=1000);parser.add_argument('--radius',type=int,default=2);parser.add_argument('--max-seconds',type=int,default=480);parser.add_argument('--output',type=Path,required=True);args=parser.parse_args();assert not args.output.exists()
    model=reconstruct(114,-1,1,0,1);names,polys=sources(114,-1,1,0,1,exact_co=True,a_low_co=True);necessary=list(zip(names,polys[2:]));duals=sum((active_dual_slacks(model,layer) for layer in (1,2)),[])
    counters=Counter();records=[];degeneracies=[];negative=[];details=[];ledger=hashlib.sha256();stopped=False;detail_k=set()
    parameters=vars(args).copy();parameters['output']=str(parameters['output']);parameters['strict_positive_U_band']=args.mode=='band'
    out={'status':'RUNNING','parameters':parameters,'stationary_roots':records,'degeneracies':degeneracies,'negative_Q_profiles':negative,'detailed_roots':details}
    def process(l,r,k,label):
        point=(1/l,1-F(k)/r,1/l,1/r);counters['profiles']+=1
        result,roots=classify(114,-1,point,model,necessary,counters)
        for row in roots:row.update(k=k,label=label)
        records.extend(roots)
        if 'degeneracy' in result:degeneracies.append(result['degeneracy'])
        else:
            if F(result['minimum_Q_sample'][1])<0:negative.append({'k':k,'label':label,**result})
            if roots and (args.mode=='pilot' or k not in detail_k):
                for record in roots:
                    if 't_numerator' in record:details.append({'k':k,'label':label,'profile':record['l_r_a0_b0'],'CP_class':record['CP_class'],**root_interval(record,model,necessary,duals)})
                detail_k.add(k)
                print(json.dumps({'event':'first_root','k':k,'profile':result['profile'],'roots':roots,'detail':details[-1:]},default=str),flush=True)
        ledger.update(encode([l,r,k,label,result,roots]).encode())
    def save():
        out.update(counters=dict(counters),ledger_sha256=ledger.hexdigest(),elapsed_seconds=time.monotonic()-started,stopped_at_time_budget=stopped)
        args.output.write_text(json.dumps(out,indent=2,default=str)+'\n')
    if args.mode=='pilot':
        points=[(F(800,7),F(100),2,'root_relaxed_k2'),(F(2432,5),F(608),3,'root_relaxed_k3'),(F(100),F(87),2,'integer_k2_100_87'),(F(101),F(126),3,'integer_k3_101_126'),(F(113),F(99),2,'CP_strict_U_k2_113_99'),(F(103),F(129),3,'CP_strict_U_k3_103_129')]
        for l,r,k,label in points:process(l,r,k,label)
    else:
        for l in range(args.min_l,args.max_l+1):
            for k,ratio in ((2,F(7,8)),(3,F(5,4))):
                center=(ratio*l).numerator//(ratio*l).denominator
                for r in range(center-args.radius,center+args.radius+1):
                    if time.monotonic()-started>args.max_seconds:stopped=True;break
                    counters['integer_profiles_proposed']+=1
                    if 8*r-(3*k+1)*l<=0:counters['outside_strict_positive_U']+=1;continue
                    if realize(l,r,1,r-k,-1) is None:counters['nonCP_profiles']+=1;continue
                    counters['CP_profiles']+=1
                    point=(F(1,l),1-F(k,r),F(1,l),F(1,r))
                    if not margin_feasible(model,point):counters['marginally_empty_CP_profiles']+=1;continue
                    counters['marginally_feasible_CP_profiles']+=1;process(F(l),F(r),k,f'band_k{k}')
                if stopped:break
            if l%25==0:save()
            if stopped:break
    out['status']='BOUNDED_LARGE_PROFILE_SEARCH_PARTIAL' if stopped else 'BOUNDED_LARGE_PROFILE_SEARCH_COMPLETE'
    out['scope']='Only the stated a0=1,k=2/3 ratio bands; every stationary root is algebraic exact. A rejected stationary root is not a feasible CP stationary candidate or global saddle.'
    deps=['experiments/round68/model.py','experiments/round68/inequalities.py','experiments/round69_construct/search.py','experiments/round52_arithmetic/realization.py']
    out['dependencies_sha256']={name:hashlib.sha256((ROOT/name).read_bytes()).hexdigest() for name in deps};save()
    print(json.dumps({key:out[key] for key in ('status','parameters','counters','ledger_sha256','elapsed_seconds','stopped_at_time_budget')},default=str),flush=True)


if __name__=='__main__':main()
