"""Bounded rational exposure-and-margin witnesses; no stationary optimum claim."""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import argparse,json,signal,time
from .inventory import rebuild,exposure_samples
from .model import margin_family,projected_rows,integer_profile_satisfies,masses,rhs,population_counts,column

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--output',type=Path,default=HERE/'points.json')
    ap.add_argument('--population-bound',type=int,default=12)
    args=ap.parse_args();signal.alarm(540);started=time.monotonic()
    rows=rebuild();by_index={r['index']:r for r in rows};samples=exposure_samples(rows)
    profiles={s:[] for s in (-1,1)}
    for l in range(3,args.population_bound+1):
        for r in range(3,args.population_bound+1):
            if not(2*l>r and 2*r>l):continue
            for a0 in range(1,l):
                for b0 in range(1,r):
                    for s in (-1,1):
                        if min(population_counts(l,r,a0,b0,s))>=1:
                            profiles[s].append((l,r,a0,b0))
    for s in profiles:profiles[s].sort(key=lambda p:(sum(p[:2]),p))
    cache={};results=[]
    for sample in samples:
        if sample['witness'] is None:continue
        index=sample['index'];context=tuple(sample['context']);row=by_index[index]
        cr=next(c for c in row['contexts'] if tuple(c['context'])==context)
        for s in (-1,1):
            key=(index,context[:3],s)
            if key not in cache:
                hf=margin_family(1,cr['hard_cells']);sf=margin_family(2,row['cells'])
                constraints=projected_rows(1,hf,s)+projected_rows(2,sf,s)
                found=None
                for l,r,a0,b0 in profiles[s]:
                    if not integer_profile_satisfies(constraints,l,r,a0,b0):continue
                    alpha,rho,p,q=F(a0,l),F(b0,r),F(1,l),F(1,r)
                    hm=masses(hf,rhs(1,alpha,rho,p,q,s));sm=masses(sf,rhs(2,alpha,rho,p,q,s))
                    assert hm is not None and sm is not None
                    for layer,cells,solution in ((1,cr['hard_cells'],hm),(2,row['cells'],sm)):
                        target=rhs(layer,alpha,rho,p,q,s)
                        for i in range(6):
                            assert sum(column(layer,kind,ix)[i]*v for (kind,ix),v in zip(cells,solution['masses']))==target[i]
                    found={'profile':(l,r,a0,b0,s),'eight_populations':population_counts(l,r,a0,b0,s),
                           'hard':hm,'soft':sm,'projected_margin_rows':constraints}
                    break
                cache[key]=found
            witness=cache[key]
            exposure=sample['witness']
            X=F(1,2)/max(F(1),exposure['t'])
            outside=(exposure['y']!=0 and exposure['y']!=1+exposure['t']-exposure['a']-exposure['b'])
            results.append({'index':index,'sign':s,'context':context,'marginal_witness':witness,
                            'exposure_witness':exposure,'X_respecting_individual_CO_bounds':X,
                            'outside_H0_union_H1':outside,'stationarity_claimed':False,'CP_realization_checked':False})
    deps=['experiments/round72_review/model.py','experiments/round72_review/inventory.py',
          'experiments/round72_review/point_check.py','experiments/round51/soft_orders.json']
    out={'status':'PASS_BOUNDED_EXACT_EXPOSURE_AND_MARGIN_WITNESSES',
         'population_bound':args.population_bound,'profiles_tested_per_sign':{str(s):len(v) for s,v in profiles.items()},
         'raw_signed_contexts':len(results),'with_margin_witness':sum(r['marginal_witness'] is not None for r in results),
         'cards_with_both_signs_margin_witness':sorted(i for i in by_index if all(any(r['index']==i and r['sign']==s and r['marginal_witness'] is not None for r in results) for s in (-1,1))),
         'outside_alignment_cards_with_margin_witness':sorted({r['index'] for r in results if r['outside_H0_union_H1'] and r['marginal_witness'] is not None}),
         'uniform_exclusion_established':False,'stationary_optimum_found':False,'CP_realization_checked':False,
         'rows':results,'dependencies_sha256':{p:sha256((ROOT/p).read_bytes()).hexdigest() for p in deps},
         'elapsed_seconds':time.monotonic()-started}
    args.output.write_text(json.dumps(out,indent=2,default=str,ensure_ascii=False)+'\n')
    print(json.dumps({k:v for k,v in out.items() if k not in ('rows','dependencies_sha256')},ensure_ascii=False))


if __name__=='__main__':main()
