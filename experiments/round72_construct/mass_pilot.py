"""Discovery only: inspect full mass signs on the preserved small CP samples.

The root72 model is used for this exploratory pilot only.  No final independent
verification may use this import as an authority.  No larger profile grid is
introduced: these are the first three marginal CP profiles already selected.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import argparse,json,signal,time

from .model import ALIGNED,physical_catalogue
from .pilot import collapsed,evaluate,weak_exposure

HERE=Path(__file__).resolve().parent
CO_EXCLUDED=frozenset((52,53,74,75,76,77,163,172,173))


def mass_name(row):
    return '%d_%s_%s'%(row['layer'],row['kind'],''.join(map(str,row['cell'])))


def run(reconstruct_model=None):
    if reconstruct_model is None:
        # Discovery may use root72.  The final audit injects the independently
        # re-anchored local RREF model, and never executes this import branch.
        from experiments.round72.full_stationarity import reconstruct as reconstruct_model
    started=time.monotonic()
    source=json.loads((HERE/'pilot.json').read_text())
    original={(r['index'],r['sign'],tuple(r['context'])):r for r in source['rows']}
    rows=[];total=Counter()
    for index,card in physical_catalogue().items():
        if index in ALIGNED|CO_EXCLUDED:continue
        for sign in (-1,1):
            for context in card['contexts']:
                data=reconstruct_model(index,sign,*context)
                exposure_data=(data if 'soft_cells' in data else
                               dict(data,soft_cells=[(k,ix) for k,ix,m,d in data['soft']]))
                samples=original[index,sign,context]['sampled_CP_profiles']
                counters=Counter();negative=Counter();positive=Counter();witnesses={};feasible=[]
                for sample in samples:
                    l,r,A0,B0,s=sample['profile']
                    profile=(F(A0,l),F(B0,r),F(1,l),F(1,r))
                    polynomials={name:collapsed(data[name],profile) for name in ('A','B','Ga','Gb','Nh','Ns')}
                    polynomials.update({mass_name(m):collapsed(m['numerator'],profile) for m in data['masses']})
                    polynomials.update({f'scale_{name}':collapsed(poly,profile) for name,poly in data['scale_bounds'].items()})
                    for i,j in product(range(1,8),repeat=2):
                        a,b=F(i,8),F(j,8)
                        if not weak_exposure(exposure_data,a,b):continue
                        values={name:evaluate(poly,a,b) for name,poly in polynomials.items()}
                        if values['A']<=0 or values['B']<=0:continue
                        counters['weakly_exposed_positive_A_B']+=1
                        neg=[name for name,value in values.items() if name.startswith(('1_','2_')) and value<0]
                        scale_bad=[name for name in ('scale_X','scale_w') if values[name]<0]
                        if not scale_bad:counters['scale_bounds_pass']+=1
                        for name,value in values.items():
                            if value<0:negative[name]+=1
                            if value>0:positive[name]+=1
                        record={'profile':sample['profile'],'CP_class':sample['CP_class'],
                                'a':str(a),'b':str(b),'values':{name:str(value) for name,value in values.items()},
                                'negative_mass_numerators':neg,'failed_scale_bounds':scale_bad,
                                'angular_stationarity':values['Ga']==values['Gb']==0,
                                'global_saddle_established':False}
                        if not neg:counters['all_fourteen_mass_signs_pass']+=1
                        if not neg and not scale_bad:
                            counters['all_mass_and_scale_signs_pass']+=1
                            feasible.append(record)
                        witnesses.setdefault('negative_mass_'+str(len(neg)),record)
                        for name in neg:witnesses.setdefault(name,record)
                rows.append({'index':index,'sign':sign,'context':context,'counters':dict(counters),
                             'negative_sign_counts':dict(negative),'positive_sign_counts':dict(positive),
                             'always_negative_sources':sorted(name for name,count in negative.items()
                                if count==counters['weakly_exposed_positive_A_B'] and count),
                             'feasible_sign_points':feasible,'witnesses':witnesses})
                total.update(counters);total['model_cases']+=1
                print(json.dumps({'event':'case_complete','index':index,'sign':sign,'counters':dict(counters)}),flush=True)
    return {'status':'BOUNDED_ROOT_MODEL_FULL_MASS_DISCOVERY_PILOT','rows':rows,'counters':dict(total),
            'parameters':source['parameters'],'elapsed_seconds':time.monotonic()-started,
            'excluded_from_pilot_by_analytic_CO_reference':sorted(CO_EXCLUDED),
            'scope':'Discovery only, root72 masses; exactly the preserved small CP profiles and angles. Passing signs is not angular stationarity, a complete dual, or a global saddle. Any absence remains bounded.'}


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,default=HERE/'mass_pilot.json')
    args=parser.parse_args();signal.alarm(540);out=run()
    args.output.write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({'status':out['status'],'counters':out['counters'],'elapsed_seconds':out['elapsed_seconds']}),flush=True)


if __name__=='__main__':main()
