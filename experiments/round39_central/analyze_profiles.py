"""Exact finite diagnostic: all phase equations for explicitly selected profiles.

This is not a universal exclusion. A survivor is not automatically an IG/CP
algebraic certificate; complete dual feasibility and its actual CP class remain.
"""
from fractions import Fraction as F
from pathlib import Path
from time import monotonic
import argparse,json,signal
from stationarity import *
from polynomial_roots import isolate,root_sign,divide


DEFAULT_PROFILES=[(3,4,1,3,-1),(6,6,3,3,1),(6,6,3,3,-1),(10,9,1,7,-1),
                  (10,9,5,4,1),(9,10,5,5,-1),(15,25,2,23,1),
                  (15,25,7,16,1),(25,15,13,8,-1),(1000,1000,2,999,-1)]


def hard_possible(p,motif):
    a,rho,als,rhs,f,g=(p[k] for k in ('alpha','rho','alpha_s','rho_s','f','g'))
    if motif=='1110':a,rho,als,rhs,f,g=(1-x for x in (a,rho,als,rhs,f,g))
    return max(F(0),2*rho+2*als-2,3*(2*f+g)-4)<=min(2*rho,2*als,3*(2*f+g)-3)


def soft_possible(soft):
    if any(soft['consistency']):return False
    if not soft['kernel']:return min(soft['weights'])>=0
    lo,hi=None,None
    for value,k in zip(soft['weights'],soft['kernel'][0]):
        if k>0:lo=max(lo,-value/k) if lo is not None else -value/k
        elif k<0:hi=min(hi,-value/k) if hi is not None else -value/k
        elif value<0:return False
    return lo is None or hi is None or lo<=hi


def check_root(doc,box):
    signs={};failure=[];critical=doc['critical']
    checks=dict(doc['checks']);checks['K00_positive']=doc['K'][0][0]
    for name,p in checks.items():
        sign,box=root_sign(p,critical,box);signs[name]=sign
        strict=name in ['D_positive','X_positive','U_positive','X_minus_U_positive','K00_positive']
        if name=='nu_minus_lambda':
            if sign!=(1 if doc['ordering']=='A<B' else -1):failure.append('ordering')
        elif sign<0 or (strict and sign==0):failure.append(name)
    result={'box':box,'check_signs':signs,'failures':failure}
    if failure:return result
    rec=reconstruction_polynomials(doc)
    for value in rec['residual_numerators']:
        assert divide(value,critical)[1]==[0],'critical does not imply full stationarity'
    lower=[];upper=[];zero=[]
    for i,mass in enumerate(rec['masses']):
        a,b=mass['constant'],mass['xi_coefficient'];sign,box=root_sign(b,critical,box)
        if sign>0:lower.append((i,a,b))
        elif sign<0:upper.append((i,a,b))
        else:
            sign_a,box=root_sign(a,critical,box);zero.append((i,sign_a))
            if sign_a<0:failure.append('mass_'+str(i))
    pairs=[]
    for i,a,b in lower:
        for j,c,d in upper:
            # -a/b <= -c/d, b>0>d iff a*d-c*b <=0.
            comparison=add(mul(a,d),scale(mul(c,b),-1));sign,box=root_sign(comparison,critical,box)
            pairs.append((i,j,sign))
            if sign>0:failure.append('mass_interval_'+str(i)+'_'+str(j))
    result.update(box=box,mass_zero_slope_signs=zero,mass_bound_pair_signs=pairs,failures=failure)
    if not failure:result['status']='STATIONARY_PRIMAL_PHASE_CANDIDATE_NOT_GLOBAL_CERTIFICATE'
    return result


def analyze(profile):
    pars=parameters(*profile);triangle='low' if pars['alpha']+pars['rho_s']<=1 else 'high';rows=[]
    for motif in ['1000','1110']:
        if not hard_possible(pars,motif):continue
        for ordering in ['A<B','A>B']:
            for phase in range(0,13):
                doc=reduction(pars,motif,ordering,triangle,phase)
                if not soft_possible(doc['soft']):continue
                rec=reconstruction_polynomials(doc)
                for value in rec['residual_numerators']:
                    if doc['critical']!=[0]:assert divide(value,doc['critical'])[1]==[0]
                roots=isolate(doc['critical']) if doc['critical']!=[0] else None
                row={'motif':motif,'ordering':ordering,'triangle':triangle,'phase':phase,
                     'phase_name':doc['soft']['events'][phase//2] if phase%2==0 else 'open',
                     'degree_N':len(doc['N'])-1,'degree_D':len(doc['D'])-1,'critical':doc['critical'],
                     'roots':[check_root(doc,box) for box in roots] if roots is not None else None}
                rows.append(row)
    return {'parameters':profile,'fractions':[pars['f'],pars['g']],
            'means':[2*pars['f']+pars['g'],pars['f']+2*pars['g']],
            'cp_realization':'not checked here','rows':rows}


def main():
    signal.alarm(570);parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,default=Path(__file__).with_suffix('.json'));parser.add_argument('--profile',nargs=5,type=int,action='append');args=parser.parse_args();start=monotonic()
    rows=[analyze(tuple(profile)) for profile in args.profile or DEFAULT_PROFILES]
    summary={'profile_count':len(rows),'feasible_phase_count':sum(len(p['rows']) for p in rows),
             'isolated_root_count':sum(len(r['roots'] or []) for p in rows for r in p['rows']),
             'unresolved_identically_critical_count':sum(r['roots'] is None for p in rows for r in p['rows']),
             'primal_stationary_candidate_count':sum(not rt['failures'] for p in rows for r in p['rows'] for rt in r['roots'] or []),
             'elapsed_seconds':monotonic()-start}
    doc={'status':'EXACT_FINITE_DIAGNOSTIC_NOT_UNIVERSAL','summary':summary,'profiles':rows}
    args.output.write_text(json.dumps(doc,default=str,indent=2,sort_keys=True)+'\n');print(json.dumps(summary,indent=2))


if __name__=='__main__':main()
