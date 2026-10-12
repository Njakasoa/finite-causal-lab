"""Bounded floating Newton discovery in a continuous profile relaxation.

Profiles are rational strict points of the exact projected margin polytope.
No integrality or CP congruence is imposed.  Convergence and sign tests are
only numerical discovery; no absence or physical counterexample is inferred.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import argparse,json,signal,time
from experiments.round74_construct.model import reconstruct,projected_rows
from experiments.round65_separator.domain import build
from experiments.round72_construct.pilot import collapsed
from experiments.round72_construct.newton_pilot import newton,value
from .common import HERE,AUDIT,ANGLE_ORDER,obligations,sha

def mean(vertices):
    return tuple(sum((F(v[i]) for v in vertices),F(0))/len(vertices) for i in range(4))

def profiles(domain,limit):
    center=mean(domain['vertices']);out=[center]
    # Include each pulling simplex interior, moved halfway to the global centre.
    # This retains all strict population and class inequalities at every point.
    for simplex in domain['simplices']:
        local=mean([domain['vertices'][i] for i in simplex])
        candidate=tuple((x+y)/2 for x,y in zip(center,local))
        if candidate not in out:out.append(candidate)
        if len(out)>=limit:break
    for profile in out:
        alpha,rho,p,q=profile
        assert p>0 and q>0 and 2*p-q>0 and 2*q-p>0
    return out

def run(limit,only):
    started=time.monotonic();roots=[];cases=[];counts=Counter()
    for index,sign in obligations():
        if only and index not in only:continue
        data=reconstruct(index,sign);domain=build(projected_rows(data))
        seeds=tuple(product((.15,.4,.65,.85),repeat=2))
        if index in ANGLE_ORDER:seeds=tuple((a,b) for a,b in seeds if a<b)
        for number,profile in enumerate(profiles(domain,limit)):
            polynomials={name:collapsed(data[name],profile) for name in ('Ga','Gb','A','B','t','y','scale_X','scale_w')}
            polynomials.update({m['name']:collapsed(m['numerator'],profile) for m in data['masses']})
            floating={name:{k:float(v) for k,v in p.items()} for name,p in polynomials.items()}
            scales=[max((abs(v) for v in polynomials[name].values()),default=F(1)) for name in ('Ga','Gb')]
            gradients=[{k:float(v/s) for k,v in polynomials[name].items()} for name,s in zip(('Ga','Gb'),scales)]
            found=[];failures=Counter()
            for seed in seeds:
                result,status=newton(*gradients,seed);counts['attempts']+=1
                if result is None:failures[status]+=1;continue
                if any(max(abs(result['a']-r['a']),abs(result['b']-r['b']))<1e-7 for r in found):
                    counts['duplicate_convergences']+=1;continue
                found.append(result);a,b=result['a'],result['b']
                values={name:value(p,a,b) for name,p in floating.items()}
                rejected=[]
                if not 0<a<1 or not 0<b<1:rejected.append('angular_open_square')
                if index in ANGLE_ORDER and not a<b:rejected.append('complete_dual_angle_order')
                for name in ('A','B','t'):
                    if values[name]<=0:rejected.append(name+'_positive')
                if values['t']>=1:rejected.append('w<x')
                for name in floating:
                    if name.startswith(('1_','2_','scale_')) and values[name]<-1e-9:rejected.append(name)
                roots.append({'index':index,'sign':sign,'profile_number':number,'profile':list(map(str,profile)),
                              'seed':seed,**result,'values':values,'numerical_rejections':rejected,
                              'exact_root_established':False,'physical_counterexample_established':False})
                counts['distinct_roots']+=1;counts['roots_without_numerical_rejection']+=not rejected
            cases.append({'index':index,'sign':sign,'profile_number':number,'profile':list(map(str,profile)),
                          'roots':len(found),'failed_iterations':dict(failures)})
        print(json.dumps({'event':'case_complete','index':index,'sign':sign,'roots':counts['distinct_roots'],
                          'attempts':counts['attempts'],'elapsed':time.monotonic()-started}),flush=True)
    return {'status':'BOUNDED_CONTINUOUS_RELAXATION_FLOATING_DISCOVERY_NOT_PROOF',
            'parameters':{'profiles_per_case':limit,'profile_selection':'polytope centre and strict rational simplex interior means',
                          'seed_grid':[.15,.4,.65,.85],'iterations_per_seed':60,'scaled_tolerance':1e-12},
            'dual_audit_reference':{'path':str(AUDIT),'sha256':sha(AUDIT)},'counts':dict(counts),'roots':roots,'cases':cases,
            'elapsed_seconds':time.monotonic()-started,
            'scope':'Integrality and CP congruence relaxed; exact projected marginal constraints retained. Floating Newton is incomplete. No failure proves impossibility; no accepted root proves an integer CP counterexample.'}

def main():
    signal.alarm(540);ap=argparse.ArgumentParser();ap.add_argument('--profiles',type=int,default=5)
    ap.add_argument('--indices',type=int,nargs='*');ap.add_argument('--output',type=Path,required=True);a=ap.parse_args()
    out=run(a.profiles,a.indices);a.output.write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({k:v for k,v in out.items() if k not in ('roots','cases')}),flush=True)

if __name__=='__main__':main()
