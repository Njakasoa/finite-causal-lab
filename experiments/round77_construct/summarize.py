"""Read-only inputs; write only the requested execution/histogram summary."""
from collections import Counter
from pathlib import Path
import argparse,hashlib,json
from .common import HERE,GROUPS

def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()

def run():
    groups=[];all_witnesses=Counter();calls=[]
    for group in GROUPS:
        certificate_path=HERE/f'certificate_{group}.json';verification_path=HERE/f'verification_{group}.json'
        if not certificate_path.exists() or not verification_path.exists():continue
        certificate=json.loads(certificate_path.read_text());verification=json.loads(verification_path.read_text())
        assert verification['status']=='PASS_EXACT_UNIFORM_W_LT_X_MASS_GRADIENT_REPLAY'
        for key in ('cells','coefficient_slots','positive_coefficients','excluded_zero_faces'):
            assert certificate[key]==verification[key]
        cases=[]
        for case in certificate['cases']:
            witnesses=Counter((row['source'],bool(row['c']!='0' or row['d']!='0')) for row in case['cells'])
            all_witnesses.update(witnesses)
            cases.append({'index':case['index'],'sign':case['sign'],'cells':len(case['cells']),
                          'witness_histogram':[[name,combined,count] for (name,combined),count in sorted(witnesses.items())]})
        groups.append({'group':group,**{key:certificate[key] for key in ('cells','coefficient_slots','positive_coefficients','excluded_zero_faces')},
                       'certificate_sha256':sha(certificate_path),'verification_sha256':sha(verification_path),'cases':cases})
    paths=[('continuous_pilot','continuous_pilot.json'),
           ('pilot_separator_48_-1','pilot_separator_48_-1.json'),
           ('pilot_separator_109_-1','pilot_separator_109_-1.json'),
           ('pilot_separator_162_-1','pilot_separator_162_-1.json')]
    for group in GROUPS:
        paths.extend([(f'discovery_{group}',f'discovery_{group}.json'),
                      (f'curate_{group}',f'certificate_{group}.json'),(f'check_{group}',f'verification_{group}.json')])
    paths.append(('check_continuous_roots','continuous_roots_verification.json'))
    for name,filename in paths:
        path=HERE/filename
        if path.exists():
            data=json.loads(path.read_text());calls.append({'name':name,'path':filename,'elapsed_seconds':data['elapsed_seconds']})
    return {'status':'ROUND77_LOCAL_EXECUTION_AND_WITNESS_SUMMARY','groups':groups,
            'totals':{key:sum(group[key] for group in groups) for key in ('cells','coefficient_slots','positive_coefficients','excluded_zero_faces')},
            'witness_histogram':[[name,combined,count] for (name,combined),count in sorted(all_witnesses.items())],
            'scientific_calls':calls,'scientific_call_count':len(calls),
            'scientific_elapsed_sum_seconds':sum(row['elapsed_seconds'] for row in calls),
            'scientific_max_call_seconds':max((row['elapsed_seconds'] for row in calls),default=0),
            'all_calls_sequential':True,'per_call_alarm_seconds':540,
            'launch_failure':{'command':'python -B -m experiments.round77_construct.continuous_pilot --profiles 5 --output experiments/round77_construct/continuous_pilot.json',
                              'return_code':127,'reason':'python absent; python3 used subsequently',
                              'stderr':'continuous_pilot.stderr'},
            'scope':'Execution accounting and exact witness counting only. No independent scientific validation or global theorem.'}

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--output',type=Path,required=True);a=ap.parse_args()
    out=run();a.output.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({key:out[key] for key in ('totals','scientific_call_count','scientific_elapsed_sum_seconds','scientific_max_call_seconds')}))
if __name__=='__main__':main()
