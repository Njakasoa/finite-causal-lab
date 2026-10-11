"""Bounded IG profile diagnostic; exact critical roots, not global optimality."""
from fractions import Fraction as F
from pathlib import Path
import json, signal, sys, time
ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT/'experiments/round39_central'), str(ROOT/'experiments/round42')]
from stationarity import parameters, reduction, reconstruction_polynomials, evaluate
from polynomial_roots import isolate, root_sign
from ig_profile_class import reconstruct

def encode(x):
    if isinstance(x, F): return str(x)
    if isinstance(x, dict): return {str(k): encode(v) for k,v in x.items()}
    if isinstance(x, (list,tuple)): return [encode(v) for v in x]
    return x

def main():
    signal.alarm(530); started = time.monotonic()
    domains = [d for d in json.loads((ROOT/'experiments/round39/line_domains.json').read_text())['domains'] if d['event']=='p10' and d['ordering']=='A<B']
    selected = { (d['s'],d['triangle']): [] for d in domains }
    considered = 0
    for l in range(3,25):
        for r in range(l//2+1,2*l):
            for s in (-1,1):
                for a in range(1,l):
                    for b in range(1,r):
                        profile=(l,r,a,b,s)
                        if min(l-a,a,r-b,b,l-a+s,a-s,r-b-s,b+s)<=0: continue
                        point=(F(1),F(a,l),F(b,r),F(1,l),F(1,r))
                        matching=[d for d in domains if d['s']==s and len(selected[(s,d['triangle'])])<4 and all(sum(F(v)*x for v,x in zip(row,point))>=0 for _,row in d['inequalities'])]
                        if not matching: continue
                        considered+=1; crt=reconstruct(*profile)
                        if crt['status']!='REALIZED_FRACTION_CLASS': continue
                        for d in matching: selected[(s,d['triangle'])].append((profile,crt))
        if all(len(v)==4 for v in selected.values()): break
    records=[]
    output=Path(__file__).with_suffix('.json')
    for (s,triangle), profiles in selected.items():
        for profile, crt in profiles:
            doc=reduction(parameters(*profile),'1000','A<B',triangle,6)
            assert not doc['soft']['kernel'] and all(v>=0 for v in doc['soft']['weights'])
            rec=reconstruction_polynomials(doc)
            roots=[]
            for box in isolate(doc['critical'],bits=32):
                checks={}
                for name,poly in doc['checks'].items(): checks[name],box=root_sign(poly,doc['critical'],box)
                mass_signs=[]
                for mass in rec['masses']:
                    assert mass['xi_coefficient']==[0]
                    sign,box=root_sign(mass['constant'],doc['critical'],box)
                    mass_signs.append(sign)
                residual_signs=[]
                for poly in rec['residual_numerators']:
                    sign,box=root_sign(poly,doc['critical'],box); residual_signs.append(sign)
                strict={'D_positive','X_positive','U_positive','X_minus_U_positive','nu_minus_lambda'}
                necessary=all(v>0 if k in strict else v>=0 for k,v in checks.items()) and min(mass_signs)>=0 and not any(residual_signs)
                roots.append(dict(box=box,check_signs=checks,mass_signs=mass_signs,residual_signs=residual_signs,passes_necessary_checks=necessary))
            records.append(dict(profile=profile,triangle=triangle,IG_class=crt,critical=doc['critical'],D=doc['D'],NX=doc['NX'],NU=doc['NU'],roots=roots))
            report=dict(scope='Up to four lexicographically first realized profiles per domain, l<=24; exact Sturm signs. No universal exclusion or global optimality.',candidate_profiles_considered=considered,records=records,elapsed_seconds=time.monotonic()-started)
            output.write_text(json.dumps(encode(report),sort_keys=True,indent=2)+'\n')
            print(json.dumps(encode(dict(profile=profile,triangle=triangle,roots=roots))),flush=True)

if __name__=='__main__': main()
