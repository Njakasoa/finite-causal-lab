"""Bounded extension of the binary T=3 search, without altering round 11.

All calendar tensors are enumerated; optimization values remain floating
suggestions.  One n per invocation, with a 590-second process deadline.
"""

import argparse
import hashlib
import json
from pathlib import Path
import signal
import sys
import time


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from experiments.round11_counterexamples.explore import CELLS, canonical, run


def proposed_tensor(n):
    q = n//2
    base, remainder = divmod(q-1, 3)
    counts = [base+(i < remainder) for i in range(3)]
    a = [0]*8
    for index, count in zip((1,2,4), counts):
        a[index] = count
        a[7-index] = count+1
    return canonical(tuple(a))


def timeout(signum, frame):
    raise TimeoutError('590-second process budget reached')


if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('n', type=int, choices=(9,11,13))
    args=parser.parse_args()
    start=time.monotonic()
    signal.signal(signal.SIGALRM, timeout)
    signal.alarm(590)
    sources=(Path(__file__), ROOT/'experiments/round11_counterexamples/explore.py')
    data={'n':args.n,'m':2,'T':3,
          'scope':'Exhaustive calendar tensors; floating optimization only, no numerical value asserted exact.',
          'command':f'python3 experiments/round12_search/explore.py {args.n}',
          'source_sha256':{str(path.relative_to(ROOT)):hashlib.sha256(path.read_bytes()).hexdigest()
                           for path in sources}}
    try:
        result=run(args.n)
        proposed=proposed_tensor(args.n)
        rank=next(i for i,row in enumerate(result['all_types']) if tuple(row['tensor']) == proposed)
        data.update({'status':'completed','result':result,
                     'proposed_tensor':list(proposed),'proposed_float_rank':rank+1})
    except TimeoutError as error:
        data.update({'status':'timeout','error':str(error)})
    finally:
        signal.alarm(0)
        data['elapsed_seconds']=time.monotonic()-start
        path=Path(__file__).with_name(f'exploration_n{args.n}.json')
        path.write_text(json.dumps(data,indent=2,sort_keys=True)+'\n')
    if data['status'] != 'completed':
        print(json.dumps(data,indent=2))
        raise SystemExit(1)
    print(json.dumps({'n':args.n,'elapsed_seconds':data['elapsed_seconds'],
                      'raw_tensors':result['raw_tensors'],'symmetry_types':result['symmetry_types'],
                      'balanced_types':result['balanced_types'],
                      'proposed_tensor':list(proposed),'proposed_float_rank':rank+1,
                      'leading_types':[{key:row[key] for key in ('tensor','success_lower_float','success_upper_float')}
                                       for row in result['all_types'][:6]]},indent=2))
