"""Replay the finite diagnostics; these are not a universal exclusion."""
from copy import deepcopy
from fractions import Fraction as F
from pathlib import Path
from time import monotonic
import argparse,json,signal
import phase_tables,analyze_profiles,gap_falsification,check_model_identities

HERE=Path(__file__).resolve().parent


def stable(value):
    if isinstance(value,dict):
        return {k:stable(v) for k,v in value.items() if k not in ['elapsed_seconds','seconds']}
    if isinstance(value,(tuple,list)):return [stable(v) for v in value]
    if isinstance(value,F):return str(value)
    return value


def require_equal(actual,expected,name):
    if stable(actual)!=stable(expected):raise ValueError(name+' differs from complete exact reconstruction')


def verify():
    start=monotonic()
    phases=phase_tables.build();saved_phases=json.loads((HERE/'phase_tables.json').read_text())
    require_equal(phases,saved_phases['phases'],'phase catalogue')
    profiles=[analyze_profiles.analyze(profile) for profile in analyze_profiles.DEFAULT_PROFILES]
    saved_profiles=json.loads((HERE/'analyze_profiles.json').read_text())
    require_equal(profiles,saved_profiles['profiles'],'finite profile diagnostics')
    gap=gap_falsification.build();saved_gap=json.loads((HERE/'gap_falsification.json').read_text())
    require_equal(gap,saved_gap,'auxiliary conjecture counterexample')
    identities=check_model_identities.build()
    require_equal(identities,json.loads((HERE/'independent_piA_identities.json').read_text()),'generic independent models')
    variants=[]
    changed=deepcopy(saved_phases['phases']);changed[0]['particular'][0][0]=str(F(changed[0]['particular'][0][0])+1)
    variants.append(('affine coefficient',phases,changed))
    changed=deepcopy(saved_profiles['profiles']);changed[0]['rows'][0]['critical'][0]=str(F(changed[0]['rows'][0]['critical'][0])+1)
    variants.append(('critical coefficient',profiles,changed))
    changed=deepcopy(saved_gap);changed['U_minus_X']=str(F(changed['U_minus_X'])+1)
    variants.append(('auxiliary counterexample contrast',gap,changed))
    rejected=[]
    for name,actual,changed in variants:
        try:require_equal(actual,changed,name)
        except ValueError:rejected.append(name)
        else:raise ValueError('diagnostic mutation accepted: '+name)
    summary=saved_profiles['summary']
    return {'status':'PASS','scope':'finite diagnostics and generic identities; no universal exclusion by these profiles',
            'phase_count':len(phases),'rank5_count':sum(p['rank']==5 for p in phases),'rank6_count':sum(p['rank']==6 for p in phases),
            'profile_count':len(profiles),'feasible_phase_count':summary['feasible_phase_count'],
            'isolated_root_count':summary['isolated_root_count'],'primal_stationary_candidate_count':summary['primal_stationary_candidate_count'],
            'generic_model_identities':identities['generic_model_identities'],'mutations_rejected':len(rejected),
            'mutation_names':rejected,'elapsed_seconds':monotonic()-start}


def main():
    signal.alarm(570);parser=argparse.ArgumentParser();parser.add_argument('--report',type=Path);args=parser.parse_args();report=verify()
    if args.report:args.report.write_text(json.dumps(report,indent=2,sort_keys=True)+'\n')
    print(json.dumps(report,indent=2,sort_keys=True))


if __name__=='__main__':main()
