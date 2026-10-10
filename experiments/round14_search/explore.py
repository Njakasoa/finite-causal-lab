"""Complete balanced binary four-round tensors, modulo S4.

Enumeration is exact; the optimizer imported from round13 is floating
discovery only. Each process has a 590-second alarm.
"""

import argparse
from collections import defaultdict
import hashlib
import itertools
import json
import math
from pathlib import Path
import signal
import sys
import time


FOLDER=Path(__file__).resolve().parent
ROOT=FOLDER.parents[1]
sys.path.insert(0,str(ROOT))
from experiments.round13_search.explore import evaluate


def compositions(total,length):
    if length==1:
        yield (total,)
        return
    for first in range(total+1):
        for tail in compositions(total-first,length-1):
            yield (first,)+tail


def margins(half):
    return tuple(sum(half[j] for j in range(8) if j&(1<<bit)) for bit in range(3))


def balanced_tensors(n):
    q=n//2
    upper=defaultdict(list)
    for a in compositions(q+1,8):
        upper[margins(a)].append(a)
    for a in compositions(q,8):
        target=tuple(q+1-value for value in margins(a))
        for b in upper[target]:
            yield a+b


def permutation_maps():
    maps=[]
    for permutation in itertools.permutations(range(4)):
        maps.append(tuple(sum(((cell>>permutation[i])&1)<<i for i in range(4))
                          for cell in range(16)))
    return maps


def tensor_orbit(a,maps):
    return {tuple(a[mapping[j]] for j in range(16)) for mapping in maps}


def all_types(n):
    seen=set()
    maps=permutation_maps()
    enumerated=0
    for a in balanced_tensors(n):
        enumerated+=1
        if a in seen:
            continue
        orbit=tensor_orbit(a,maps)
        assert not (orbit & seen)
        seen.update(orbit)
        yield min(orbit),len(orbit)
    assert enumerated==len(seen)


def structure(a):
    missing=[a[15^(1<<(3-i))] for i in range(4)]
    edges=[[i,j,a[(1<<(3-i))|(1<<(3-j))]] for i in range(4) for j in range(i+1,4)]
    return {'layer3_missing_vertex_multiplicities':missing,'layer2_edges':edges,
            'layer_masses':[sum(count for cell,count in enumerate(a) if cell.bit_count()==k)
                            for k in range(5)]}


def run(n):
    rows=[]
    for a,orbit_size in all_types(n):
        row=evaluate(a,4)
        row.update({'orbit_size':orbit_size,'adjacent_layer_support':set(row['hamming_support'])<={2,3}})
        row.update(structure(a))
        rows.append(row)
    rows.sort(key=lambda row:row['success_lower_float'],reverse=True)
    q=n//2
    B=q**q*(q+1)**(q+1)
    U=(q-1)**(q-1)*(q+2)**(q+2)
    denominator=B**3*U
    restricted=[row for row in rows if row['adjacent_layer_support']]
    other=[row for row in rows if not row['adjacent_layer_support']]
    return {'n':n,'m':2,'T':4,'balanced_tensors':sum(row['orbit_size'] for row in rows),
            'balanced_symmetry_types':len(rows),'raw_tensor_count':math.comb(n+15,15),
            'adjacent_layer_types':len(restricted),'nonbalanced_uniform_dual_denominator':denominator,
            'nonbalanced_success_upper_float':math.exp(-math.log(denominator)/n),
            'best':rows[0],'best_restricted':restricted[0],'best_other_layers':other[0],
            'all_types':rows}


def timeout(signum,frame):
    raise TimeoutError('590-second process budget reached')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('n',type=int,choices=(9,11))
    args=parser.parse_args()
    signal.signal(signal.SIGALRM,timeout)
    signal.alarm(590)
    start=time.monotonic()
    dependencies=[Path(__file__),ROOT/'experiments/round13_search/explore.py']
    data={'scope':'Complete balanced binary four-round tensor orbits; numerical optimization is discovery only.',
          'command':f'python3 experiments/round14_search/explore.py {args.n}',
          'source_sha256':{str(path.relative_to(ROOT)):hashlib.sha256(path.read_bytes()).hexdigest()
                           for path in dependencies}}
    try:
        data.update({'status':'completed','result':run(args.n)})
    except TimeoutError as error:
        data.update({'status':'timeout','n':args.n,'error':str(error)})
    finally:
        signal.alarm(0)
        data['elapsed_seconds']=time.monotonic()-start
        FOLDER.mkdir(parents=True,exist_ok=True)
        (FOLDER/f'exploration_n{args.n}.json').write_text(json.dumps(data,indent=2,sort_keys=True)+'\n')
    if data['status']!='completed':
        print(json.dumps(data,indent=2))
        raise SystemExit(1)
    result=data['result']
    summary={key:result[key] for key in ('n','m','T','balanced_tensors','balanced_symmetry_types',
                                       'raw_tensor_count','adjacent_layer_types','nonbalanced_success_upper_float')}
    summary['elapsed_seconds']=data['elapsed_seconds']
    summary['leading_types']=[{key:row[key] for key in ('tensor','success_lower_float','success_upper_float',
                                                       'hamming_support','layer3_missing_vertex_multiplicities','layer2_edges')}
                              for row in result['all_types'][:8]]
    summary['best_other_layers_success']=result['best_other_layers']['success_lower_float']
    print(json.dumps(summary,indent=2))
