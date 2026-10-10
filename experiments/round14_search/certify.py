"""Exact four-round binary exclusions for n=9,11.

The verifier does not import the enumerator or numerical optimizer. It
counts balanced tensors by a coefficient dynamic program and checks
disjoint S4 orbits with that total cardinality. All inequalities use
integers and Fractions. Build alone reads floating discovery proposals.
"""

import argparse
from fractions import Fraction as F
from functools import lru_cache, reduce
import hashlib
import itertools
import json
import math
from pathlib import Path
import signal
import time


FOLDER=Path(__file__).resolve().parent
ROOT=FOLDER.parents[1]
PARAMETERS=(9,11)
THRESHOLDS={9:'47521/20000000',11:'107413/100000000'}
RETAINED={9:2,11:3}
SCOPE='Exact reduction to retained balanced tensor orbits; equality of their optima is proved separately.'


def require(condition,message):
    if not condition:
        raise ValueError(message)


def fields(value,names):
    require(type(value) is dict and set(value)==set(names),'incorrect fields')


def exact_json(value):
    require(type(value) in (dict,list,str,int),'inexact or unsupported JSON type')
    if type(value) is dict:
        require(all(type(key) is str for key in value),'nonstring key')
        for item in value.values():exact_json(item)
    elif type(value) is list:
        for item in value:exact_json(item)


def tensor(value,n):
    require(type(value) is list and len(value)==16,'incorrect tensor length')
    require(all(type(a) is int and a>=0 for a in value) and sum(value)==n,'incorrect tensor entries')
    require(all(sum(a for cell,a in enumerate(value) if (cell>>t)&1)==n//2+1
                for t in range(4)),'unbalanced tensor')
    return tuple(value)


@lru_cache(maxsize=None)
def half_coefficients(total):
    # Coefficients of product_(e in {0,1}^3) (1-z x^e)^(-1),
    # truncated in the z degree. This does not list compositions.
    coefficients={(0,0,0,0):1}
    for bits in itertools.product((0,1),repeat=3):
        updated={}
        for (used,a,b,c),coefficient in coefficients.items():
            for multiplicity in range(total-used+1):
                key=(used+multiplicity,a+bits[0]*multiplicity,
                     b+bits[1]*multiplicity,c+bits[2]*multiplicity)
                updated[key]=updated.get(key,0)+coefficient
        coefficients=updated
    return {key[1:]:value for key,value in coefficients.items() if key[0]==total}


def balanced_count(n):
    first=half_coefficients(n//2)
    second=half_coefficients(n//2+1)
    return sum(value*second.get(tuple(n//2+1-v for v in margins),0)
               for margins,value in first.items())


def orbit(a):
    result=set()
    for permutation in itertools.permutations(range(4)):
        transformed=[0]*16
        for cell,count in enumerate(a):
            word=[(cell>>(3-t))&1 for t in range(4)]
            new_cell=0
            for t in permutation:new_cell=2*new_cell+word[t]
            transformed[new_cell]=count
        result.add(tuple(transformed))
    return result


def weight_data(a,weights):
    require(type(weights) is list and len(weights)==16,'incorrect weight length')
    require(all(type(w) is int and w>=0 for w in weights),'invalid integer weights')
    require(all(count or not w for count,w in zip(a,weights)),'weight on absent cell')
    W=sum(count*w for count,w in zip(a,weights))
    require(W>0,'all weights vanish')
    blocks=[]
    for t in range(4):
        one=sum(count*w for cell,(count,w) in enumerate(zip(a,weights)) if (cell>>t)&1)
        blocks.append((W-one,one))
    products=[]
    probabilities=[]
    for cell,w in enumerate(weights):
        if not w:
            products.append(None)
            continue
        row=[F(w,blocks[t][(cell>>t)&1]) for t in range(4)]
        products.append(math.prod(row))
        probabilities.append([cell,[str(p) for p in row]])
    return W,blocks,products,probabilities


def dual_excludes(a,weights,threshold):
    W,blocks,products,probabilities=weight_data(a,weights)
    numerator=math.prod(pow(w,4*count*w) for count,w in zip(a,weights) if w)
    denominator=math.prod(pow(s,s) for row in blocks for s in row if s)
    return numerator*pow(threshold.denominator,W)<denominator*pow(threshold.numerator,W)


def verify(document):
    exact_json(document)
    fields(document,('scope','instances'))
    require(document['scope']==SCOPE,'scope changed')
    require(type(document['instances']) is list and len(document['instances'])==2,'incorrect instances')
    output=[]
    for case,n in zip(document['instances'],PARAMETERS):
        fields(case,('n','m','T','threshold','retained','exclusions'))
        require((case['n'],case['m'],case['T'])==(n,2,4),'incorrect parameters')
        require(case['threshold']==THRESHOLDS[n],'incorrect threshold')
        threshold=F(case['threshold'])
        require(0<threshold<1,'invalid threshold')
        q=n//2
        B=q**q*(q+1)**(q+1)
        U=(q-1)**(q-1)*(q+2)**(q+2)
        denominator=B**3*U
        require(threshold**n*denominator>1,'threshold does not exclude unbalanced calendars')
        require(type(case['retained']) is list and len(case['retained'])==RETAINED[n],'incorrect retained list')
        require(type(case['exclusions']) is list,'incorrect exclusion list')
        seen=set()
        successes=[]
        for row in case['retained']:
            fields(row,('tensor','weights','probabilities','success'))
            a=tensor(row['tensor'],n)
            W,blocks,products,probabilities=weight_data(a,row['weights'])
            require(all(not count or w>0 for count,w in zip(a,row['weights'])),'primal misses a label')
            require(probabilities==row['probabilities'],'incorrect primal probabilities')
            success=min(p for p in products if p is not None)
            require(str(success)==row['success'] and success>threshold,'incorrect primal success')
            require(all(not count or cell.bit_count() in (2,3) for cell,count in enumerate(a)),
                    'retained type outside adjacent layers')
            current=orbit(a)
            require(a==min(current),'noncanonical representative')
            require(not (current & seen),'duplicate tensor orbit')
            seen.update(current)
            successes.append(str(success))
        for row in case['exclusions']:
            fields(row,('tensor','weights'))
            a=tensor(row['tensor'],n)
            require(dual_excludes(a,row['weights'],threshold),'dual exclusion fails')
            current=orbit(a)
            require(a==min(current),'noncanonical representative')
            require(not (current & seen),'duplicate tensor orbit')
            seen.update(current)
        expected=balanced_count(n)
        require(len(seen)==expected,'incomplete balanced-tensor coverage')
        output.append({'n':n,'m':2,'T':4,'covered_balanced_tensors':len(seen),
                       'verified_types':len(case['retained'])+len(case['exclusions']),
                       'excluded_types':len(case['exclusions']),'retained_types':len(case['retained']),
                       'covered_tensors':math.comb(n+15,15),
                       'nonbalanced_dual_denominator':denominator,
                       'success_lower_bounds':successes,'other_calendars_below':str(threshold)})
    return output


def integer_weights(row,scale,all_components=False):
    components=row['components'] if all_components else [min(row['components'],key=lambda c:c['success_upper_float'])]
    weights=[0]*16
    for component in components:
        for edge,w in zip(component['edges'],component['dual_per_label_float']):
            cell=0
            for bit in edge[:-1]:cell=2*cell+bit
            weights[cell]=max(1,round(scale*w))
    divisor=reduce(math.gcd,weights)
    return [w//divisor for w in weights]


def build(output_dir=None):
    start=time.monotonic()
    destination=FOLDER if output_dir is None else Path(output_dir)
    document={'scope':SCOPE,'instances':[]}
    diagnostics=[]
    for n in PARAMETERS:
        archive=json.loads((FOLDER/f'exploration_n{n}.json').read_text())
        require(archive['status']=='completed','incomplete discovery')
        rows=archive['result']['all_types']
        threshold=F(THRESHOLDS[n])
        case={'n':n,'m':2,'T':4,'threshold':str(threshold),'retained':[],'exclusions':[]}
        for row in rows[:RETAINED[n]]:
            weights=integer_weights(row,10000000000,True)
            W,blocks,products,probabilities=weight_data(row['tensor'],weights)
            success=min(p for p in products if p is not None)
            require(success>threshold,'rounded primal insufficient')
            case['retained'].append({'tensor':row['tensor'],'weights':weights,
                                     'probabilities':probabilities,'success':str(success)})
        attempts=[]
        for row in rows[RETAINED[n]:]:
            for scale in (100,300,1000,3000,10000,30000,100000):
                weights=integer_weights(row,scale)
                passed=dual_excludes(row['tensor'],weights,threshold)
                attempts.append({'tensor':row['tensor'],'scale':scale,'passed':int(passed)})
                if passed:
                    case['exclusions'].append({'tensor':row['tensor'],'weights':weights})
                    break
            else:
                raise ValueError(f'no rational exclusion n={n}, tensor={row["tensor"]}')
        document['instances'].append(case)
        diagnostics.append({'n':n,'attempts':attempts})
        print(f'n={n}: {len(case["exclusions"])} exclusions built',flush=True)
    verified=verify(document)
    destination.mkdir(parents=True,exist_ok=True)
    for name,data in (('certificate.json',document),('build_diagnostics.json',diagnostics)):
        (destination/name).write_text(json.dumps(data,indent=2,sort_keys=True)+'\n')
    dependencies=[Path(__file__),FOLDER/'explore.py',ROOT/'experiments/round13_search/explore.py']
    dependencies += [FOLDER/f'exploration_n{n}.json' for n in PARAMETERS]
    hashes={str(path.relative_to(ROOT)):hashlib.sha256(path.read_bytes()).hexdigest() for path in dependencies}
    hashes['certificate.json']=hashlib.sha256((destination/'certificate.json').read_bytes()).hexdigest()
    manifest={'command':'python3 experiments/round14_search/certify.py --build',
              'elapsed_seconds':time.monotonic()-start,'sha256':hashes,'verified':verified,
              'failed_weight_roundings':sum(1-row['passed'] for case in diagnostics for row in case['attempts'])}
    (destination/'manifest.json').write_text(json.dumps(manifest,indent=2,sort_keys=True)+'\n')
    print(json.dumps(verified,indent=2))
    return destination/'certificate.json'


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
        if args.certificate is not None:parser.error('certificate input cannot be combined with --build')
        try:
            build(args.output_dir)
        except (ValueError,TimeoutError) as error:
            target=FOLDER if args.output_dir is None else args.output_dir
            target.mkdir(parents=True,exist_ok=True)
            (target/'build_failure.json').write_text(json.dumps({'error':str(error)},indent=2)+'\n')
            raise
    else:
        if args.output_dir is not None:parser.error('--output-dir requires --build')
        path=args.certificate if args.certificate is not None else FOLDER/'certificate.json'
        print(json.dumps(verify(json.loads(path.read_text())),indent=2))
