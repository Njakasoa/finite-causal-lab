"""Small floating Newton discovery; exact root checks are a separate stage.

Every input profile is already in pilot.json.  Floating convergence is never
declared an exact stationary point, a feasible dual, or a global saddle.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import isfinite
from pathlib import Path
import argparse,json,signal,time

from .model import ALIGNED,physical_catalogue
from .pilot import collapsed
from .mass_pilot import CO_EXCLUDED,mass_name
from experiments.round72.full_stationarity import reconstruct

HERE=Path(__file__).resolve().parent


def derivative(poly,axis):
    out={}
    for key,value in poly.items():
        if key[axis]:
            shifted=list(key);shifted[axis]-=1
            out[tuple(shifted)]=value*key[axis]
    return out


def value(poly,a,b):
    return sum(c*a**i*b**j for (i,j),c in poly.items())


def newton(ga,gb,seed):
    jac=[[derivative(poly,axis) for axis in (0,1)] for poly in (ga,gb)]
    a,b=seed
    for iteration in range(60):
        f,g=value(ga,a,b),value(gb,a,b)
        norm=max(abs(f),abs(g))
        if norm<1e-12:return {'a':a,'b':b,'iterations':iteration,'residual':norm},'converged'
        u,v,w,z=(value(p,a,b) for row in jac for p in row)
        det=u*z-v*w
        if abs(det)<1e-18:return None,'near_singular_jacobian'
        da,db=(z*f-v*g)/det,(-w*f+u*g)/det
        magnitude=max(abs(da),abs(db),1e-100)
        step=min(1.,.5/magnitude)
        accepted=False
        for attempt in range(20):
            aa,bb=a-step*da,b-step*db
            if -.1<=aa<=1.1 and -.1<=bb<=1.1:
                trial=max(abs(value(ga,aa,bb)),abs(value(gb,aa,bb)))
                if isfinite(trial) and trial<norm:
                    a,b=aa,bb;accepted=True;break
            step*=.5
        if not accepted:return None,'line_search_stalled'
    return None,'iteration_limit'


def run():
    started=time.monotonic();source=json.loads((HERE/'pilot.json').read_text())
    original={(r['index'],r['sign'],tuple(r['context'])):r for r in source['rows']}
    roots=[];counters=Counter();case_rows=[]
    seeds=tuple(product((.2,.5,.8),repeat=2))
    for index,card in physical_catalogue().items():
        if index in ALIGNED|CO_EXCLUDED:continue
        for sign in (-1,1):
            context=card['contexts'][0];data=reconstruct(index,sign,*context)
            for sample in original[index,sign,context]['sampled_CP_profiles']:
                l,r,A0,B0,s=sample['profile']
                profile=(F(A0,l),F(B0,r),F(1,l),F(1,r))
                exact={name:collapsed(data[name],profile) for name in ('Ga','Gb','A','B','Nh','Ns','t','y')}
                exact.update({mass_name(m):collapsed(m['numerator'],profile) for m in data['masses']})
                exact.update({f'scale_{name}':collapsed(poly,profile) for name,poly in data['scale_bounds'].items()})
                floating={name:{k:float(v) for k,v in poly.items()} for name,poly in exact.items()}
                scales=[max(abs(v) for v in exact[name].values()) for name in ('Ga','Gb')]
                ga={k:float(v/scales[0]) for k,v in exact['Ga'].items()}
                gb={k:float(v/scales[1]) for k,v in exact['Gb'].items()}
                found=[];failures=Counter()
                for seed in seeds:
                    result,status=newton(ga,gb,seed);counters['newton_attempts']+=1
                    if result is None:failures[status]+=1;continue
                    if any(max(abs(result['a']-old['a']),abs(result['b']-old['b']))<1e-7 for old in found):
                        counters['duplicate_convergences']+=1;continue
                    found.append(result)
                    a,b=result['a'],result['b']
                    values={name:value(poly,a,b) for name,poly in floating.items()}
                    failures_at_root=[]
                    if not(0<a<1 and 0<b<1):failures_at_root.append('angular_box')
                    if values['t']<=0:failures_at_root.append('t_positive')
                    if context[2] and context[2]*(values['t']-1)<=0:failures_at_root.append('t_order')
                    if values['A']<=0:failures_at_root.append('A_positive')
                    if values['B']<=0:failures_at_root.append('B_positive')
                    for name,v in values.items():
                        if name.startswith(('1_','2_','scale_')) and v < -1e-9:failures_at_root.append(name)
                    J,K,e,L=data['circuit'];phase=J+K*values['t'];y=values['y'];t=values['t']
                    for kind,cell,base,direction in data['soft']:
                        if kind=='cube':
                            I,j,k=cell
                            if (1-2*I)*(j+k*t-phase)<-1e-9:failures_at_root.append('soft_exposure_cube_'+''.join(map(str,cell)))
                        else:
                            n,mark=cell;lo=y+mark*b;hi=lo+a
                            if ((n==0 and phase>lo+1e-9) or (n==1 and not lo-1e-9<=phase<=hi+1e-9)
                                or (n==2 and phase<hi-1e-9)):
                                failures_at_root.append('soft_exposure_line_'+''.join(map(str,cell)))
                    jac=[[value({k:float(v) for k,v in derivative(exact[name],axis).items()},a,b)
                          for axis in (0,1)] for name in ('Ga','Gb')]
                    hscale=values['B']/values['A']**2 if values['A'] else None
                    row={'index':index,'sign':sign,'context':context,'profile':sample['profile'],
                         'CP_class':sample['CP_class'],'seed':seed,**result,'values':values,
                         'numerical_necessary_failures':failures_at_root,
                         'gradient_jacobian':jac,'hessian_B_squared_over_A':
                            [[hscale*v for v in jr] for jr in jac] if hscale is not None else None,
                         'exact_stationarity_established':False,'global_saddle_established':False}
                    roots.append(row);counters['distinct_floating_roots']+=1
                    counters['roots_with_no_numerical_necessary_failure']+=not failures_at_root
                case_rows.append({'index':index,'sign':sign,'context':context,'profile':sample['profile'],
                                  'distinct_floating_roots':len(found),'failed_iterations':dict(failures)})
            print(json.dumps({'event':'case_complete','index':index,'sign':sign,'roots':len(roots)}),flush=True)
    return {'status':'BOUNDED_FLOATING_NEWTON_DISCOVERY_NOT_A_PROOF','parameters':
            {'source_profile_parameters':source['parameters'],'seeds':seeds,'iterations_per_seed':60,
             'convergence_tolerance_scaled':1e-12,'root_deduplication_tolerance':1e-7},
            'counters':dict(counters),'roots':roots,'cases':case_rows,'elapsed_seconds':time.monotonic()-started,
            'scope':'Only Newton discovery on the preserved CP profiles. Neither convergence nor an apparent sign failure is an exact root certificate. No completeness or uniform absence inferred.'}


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,default=HERE/'newton_pilot.json')
    args=parser.parse_args();signal.alarm(540);out=run()
    args.output.write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({'status':out['status'],'counters':out['counters'],'elapsed_seconds':out['elapsed_seconds']}),flush=True)


if __name__=='__main__':main()
