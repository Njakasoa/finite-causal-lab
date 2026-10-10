"""Exact exclusion of all other binary T=3 calendars for n=9,11,13.

Floating discovery archives suggest integer dual weights only in build mode.
Verification uses solely integers and Fractions and re-enumerates every type.
"""

import argparse
from fractions import Fraction as F
from functools import reduce
import hashlib
import json
from math import gcd
from pathlib import Path
import signal
import sys
import time


ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT))
from experiments.round11_counterexamples.certify import all_types, data_for_weights, fields, require, tensor


PARAMETERS=(9,11,13)
THRESHOLDS={9:'10747/1000000',11:'14817/2500000',13:'2253/625000'}
SCOPE='Exact unique optimal calendar orbits for three finite cases; no closed optimal success value or general theorem.'
FOLDER=Path(__file__).resolve().parent


def exact_json(value):
    require(type(value) in (dict,list,str,int),'inexact or unsupported JSON type')
    if type(value) is dict:
        require(all(type(key) is str for key in value),'nonstring key')
        for item in value.values():
            exact_json(item)
    elif type(value) is list:
        for item in value:
            exact_json(item)


def positive_power(a,weights):
    total,probabilities,products=data_for_weights(a,weights)
    power=F(1)
    for count,k,product in zip(a,weights,products):
        if count and k:
            power *= product**(count*k)
    return total,power


def verify(document):
    exact_json(document)
    fields(document,('scope','instances'),'incorrect document fields')
    require(document['scope']==SCOPE,'scope changed')
    require(type(document['instances']) is list and len(document['instances'])==3,'incorrect instances')
    output=[]
    for case,n in zip(document['instances'],PARAMETERS):
        fields(case,('n','m','T','threshold','winner','exclusions'),'incorrect case fields')
        require((case['n'],case['m'],case['T'])==(n,2,3),'wrong parameters')
        require(case['threshold']==THRESHOLDS[n],'wrong threshold')
        threshold=F(case['threshold'])
        require(0<threshold<1,'threshold outside (0,1)')
        fields(case['winner'],('tensor','weights','probabilities','success'),'incorrect winner fields')
        winner=tensor(case['winner']['tensor'],n)
        types=all_types(n)
        require(winner in types,'winner absent')
        require(all(k>0 for count,k in zip(winner,case['winner']['weights']) if count),
                'primal witness misses a label')
        total,probabilities,products=data_for_weights(winner,case['winner']['weights'])
        require(case['winner']['probabilities']==[[i,p] for i,p in enumerate(probabilities) if p is not None],
                'incorrect primal probabilities')
        success=min(p for p in products if p is not None)
        require(str(success)==case['winner']['success'] and success>threshold,'incorrect primal success')
        require(type(case['exclusions']) is list,'invalid exclusion list')
        excluded=set()
        for row in case['exclusions']:
            fields(row,('tensor','weights'),'incorrect exclusion fields')
            a=tensor(row['tensor'],n)
            require(a in types and a!=winner and a not in excluded,'invalid exclusion type')
            total,power=positive_power(a,row['weights'])
            require(power<threshold**total,'dual power fails to exclude type')
            excluded.add(a)
        require(excluded==types-{winner},'incomplete exclusion coverage')
        output.append({'n':n,'verified_types':len(types),'excluded_types':len(excluded),
                       'winner':list(winner),'success_lower_bound':str(success),
                       'other_types_strictly_below':str(threshold)})
    return output


def integer_weights(row,scale):
    component=min(row['components'],key=lambda c:c['success_upper_float'])
    weights=[0]*8
    for edge,w in zip(component['edges'],component['dual_per_label_float']):
        weights[4*edge[0]+2*edge[1]+edge[2]]=max(1,round(scale*w))
    divisor=reduce(gcd,weights)
    return [k//divisor for k in weights]


def build(output_dir=None):
    destination=FOLDER if output_dir is None else Path(output_dir)
    start=time.monotonic()
    document={'scope':SCOPE,'instances':[]}
    diagnostics=[]
    for n in PARAMETERS:
        archive=json.loads((FOLDER/f'exploration_n{n}.json').read_text())
        require(archive['status']=='completed','discovery incomplete')
        result=archive['result']
        best=result['best']
        require(best['tensor']==archive['proposed_tensor'],'proposed family not first numerically')
        weights=integer_weights(best,1000000)
        total,probabilities,products=data_for_weights(best['tensor'],weights)
        success=min(p for p in products if p is not None)
        threshold=F(THRESHOLDS[n])
        require(success>threshold,'primal rounding too coarse')
        case={'n':n,'m':2,'T':3,'threshold':THRESHOLDS[n],
              'winner':{'tensor':best['tensor'],'weights':weights,
                        'probabilities':[[i,p] for i,p in enumerate(probabilities) if p is not None],
                        'success':str(success)},'exclusions':[]}
        attempts=[]
        for row in result['all_types']:
            if row['tensor']==best['tensor']:
                continue
            for scale in (1000,3000,10000,30000,100000):
                weights=integer_weights(row,scale)
                total,power=positive_power(row['tensor'],weights)
                passed=power<threshold**total
                attempts.append({'tensor':row['tensor'],'scale':scale,'passed':passed})
                if passed:
                    case['exclusions'].append({'tensor':row['tensor'],'weights':weights})
                    break
            else:
                raise ValueError(f'no strict rational exclusion for n={n}, tensor={row["tensor"]}')
        document['instances'].append(case)
        diagnostics.append({'n':n,'attempts':attempts})
        print(f'n={n}: constructed {len(case["exclusions"])} rational exclusions',flush=True)
    result=verify(document)
    destination.mkdir(parents=True,exist_ok=True)
    path=destination/'certificate.json'
    path.write_text(json.dumps(document,indent=2,sort_keys=True)+'\n')
    (destination/'build_diagnostics.json').write_text(json.dumps(diagnostics,indent=2,sort_keys=True)+'\n')
    dependencies=[Path(__file__),FOLDER/'explore.py',
                  ROOT/'experiments/round11_counterexamples/certify.py',
                  ROOT/'experiments/round11_counterexamples/explore.py']
    dependencies += [FOLDER/f'exploration_n{n}.json' for n in PARAMETERS]
    hashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in dependencies}
    hashes['certificate.json']=hashlib.sha256(path.read_bytes()).hexdigest()
    manifest={'command':'python3 experiments/round12_search/certify.py --build',
              'elapsed_seconds':time.monotonic()-start,'source_sha256':hashes,'verified':result,
              'failed_weight_roundings':sum(not attempt['passed'] for row in diagnostics for attempt in row['attempts'])}
    (destination/'manifest.json').write_text(json.dumps(manifest,indent=2,sort_keys=True)+'\n')
    print(json.dumps(result,indent=2))
    return path


def timeout(signum,frame):
    raise TimeoutError('590-second process budget reached')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('certificate',nargs='?',type=Path)
    parser.add_argument('--build',action='store_true')
    parser.add_argument('--output-dir',type=Path)
    args=parser.parse_args()
    signal.signal(signal.SIGALRM,timeout)
    signal.alarm(590)
    if args.build:
        if args.certificate is not None:
            parser.error('certificate input cannot be combined with --build')
        try:
            build(args.output_dir)
        except (TimeoutError,ValueError) as error:
            target=FOLDER if args.output_dir is None else args.output_dir
            target.mkdir(parents=True,exist_ok=True)
            (target/'build_failure.json').write_text(json.dumps({'error':str(error)},indent=2)+'\n')
            raise
    else:
        if args.output_dir is not None:
            parser.error('--output-dir requires --build')
        path=args.certificate if args.certificate is not None else FOLDER/'certificate.json'
        print(json.dumps(verify(json.loads(path.read_text())),indent=2))
    signal.alarm(0)
