"""All balanced binary calendars at T=4/5, modulo label permutations.

One process has a 590-second alarm. Numerical optimization proposes
certificates, never proves the continuous optimum. Nonbalanced calendars
are covered separately by a uniform-dual bound, if beaten by a witness.
"""

import argparse
from collections import deque
import hashlib
import itertools
import json
import math
from pathlib import Path
import signal
import time


def calendars(n,T):
    q=n//2
    partitions=tuple(mask for mask in range(1<<n) if mask.bit_count()==q)
    index={mask:i for i,mask in enumerate(partitions)}
    generators=[]
    for j in range(n-1):
        values=[]
        for mask in partitions:
            swapped=mask
            if ((mask>>j)^(mask>>(j+1)))&1:
                swapped ^= (1<<j)|(1<<(j+1))
            values.append(index[swapped])
        generators.append(tuple(values))
    visited=set()
    for calendar in itertools.combinations_with_replacement(range(len(partitions)),T):
        if calendar in visited:
            continue
        queue=deque([calendar])
        visited.add(calendar)
        orbit_size=1
        while queue:
            current=queue.popleft()
            for generator in generators:
                transformed=tuple(sorted(generator[i] for i in current))
                if transformed not in visited:
                    visited.add(transformed)
                    queue.append(transformed)
                    orbit_size+=1
        yield tuple(partitions[i] for i in calendar),orbit_size
    assert len(visited)==math.comb(len(partitions)+T-1,T)


def tensor_from_calendar(calendar,n):
    a=[0]*(1<<len(calendar))
    for label in range(n):
        cell=0
        for mask in calendar:
            cell=2*cell+int(not (mask>>label)&1)
        a[cell]+=1
    return tuple(a)


def component_optimum(edges,T,max_iterations=5000):
    vertices=[sorted({cell[t] for cell,count in edges}) for t in range(T)]
    x=[{bit:len(vertices[t])**(-1/T) for bit in vertices[t]} for t in range(T)]
    for iteration in range(max_iterations):
        previous=[dict(row) for row in x]
        for t in range(T):
            values={bit:0.0 for bit in vertices[t]}
            for cell,count in edges:
                values[cell[t]]+=count*math.prod(x[k][cell[k]] for k in range(T) if k!=t)
            roots={bit:value**(1/(T-1)) for bit,value in values.items()}
            norm=sum(value**T for value in roots.values())**(1/T)
            x[t]={bit:value/norm for bit,value in roots.items()}
        if max(abs(x[t][bit]-previous[t][bit]) for t in range(T) for bit in vertices[t])<3e-15:
            break
    raw=[math.prod(x[t][cell[t]] for t in range(T)) for cell,count in edges]
    total=sum(value*count for value,(cell,count) in zip(raw,edges))
    weights=[value/total for value in raw]
    marginals=[{bit:sum(count*w for w,(cell,count) in zip(weights,edges) if cell[t]==bit)
                for bit in vertices[t]} for t in range(T)]
    probabilities=[[w/marginals[t][cell[t]] for t in range(T)]
                   for w,(cell,count) in zip(weights,edges)]
    lower=min(math.prod(row) for row in probabilities)
    ell=sum(count*w*sum(-math.log(p) for p in row)
            for w,row,(cell,count) in zip(weights,probabilities,edges))
    return {'edges':[list(cell)+[count] for cell,count in edges],
            'dual_per_label_float':weights,'probabilities_float':probabilities,
            'success_lower_float':lower,'success_upper_float':math.exp(-ell),
            'iterations':iteration+1,'iteration_limit':max_iterations}


def evaluate(a,T):
    cells=tuple(itertools.product(range(2),repeat=T))
    pending=[(cell,count) for cell,count in zip(cells,a) if count]
    components=[]
    while pending:
        edges=[pending.pop()]
        vertices={(t,cell[t]) for cell,count in edges for t in range(T)}
        changed=True
        while changed:
            changed=False
            for i in reversed(range(len(pending))):
                cell,count=pending[i]
                if any((t,cell[t]) in vertices for t in range(T)):
                    edges.append(pending.pop(i))
                    vertices.update((t,cell[t]) for t in range(T))
                    changed=True
        components.append(component_optimum(edges,T))
    return {'tensor':list(a),'components':components,
            'success_lower_float':min(row['success_lower_float'] for row in components),
            'success_upper_float':min(row['success_upper_float'] for row in components),
            'hamming_support':sorted({i.bit_count() for i,count in enumerate(a) if count})}


def run(n,T):
    q=n//2
    target_low=(T*(q+1))//n
    target_high=(T*(q+1)+n-1)//n
    allowed={target_low,target_high}
    results=[]
    for calendar,orbit_size in calendars(n,T):
        row=evaluate(tensor_from_calendar(calendar,n),T)
        row.update({'calendar_masks':list(calendar),'orbit_size':orbit_size,
                    'adjacent_layer_support':set(row['hamming_support'])<=allowed})
        results.append(row)
    results.sort(key=lambda row:row['success_lower_float'],reverse=True)
    restricted=[row for row in results if row['adjacent_layer_support']]
    other=[row for row in results if not row['adjacent_layer_support']]
    balanced_product=q**q*(q+1)**(q+1)
    unbalanced_product=(q-1)**(q-1)*(q+2)**(q+2)
    unbalanced_dual_denominator=balanced_product**(T-1)*unbalanced_product
    return {'n':n,'m':2,'T':T,'target_hamming_layers':sorted(allowed),
            'raw_tensor_count':math.comb(n+(1<<T)-1,n),
            'balanced_partition_multisets':math.comb(math.comb(n,q)+T-1,T),
            'balanced_symmetry_types':len(results),
            'sum_orbit_sizes':sum(row['orbit_size'] for row in results),
            'adjacent_layer_types':len(restricted),
            'nonbalanced_uniform_dual_denominator':unbalanced_dual_denominator,
            'nonbalanced_success_upper_float':math.exp(-math.log(unbalanced_dual_denominator)/n),
            'best':results[0],'best_restricted':restricted[0] if restricted else {},
            'best_other_layers':other[0] if other else {},'all_types':results}


def timeout(signum,frame):
    raise TimeoutError('590-second process budget reached')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('n',type=int,choices=(5,7))
    parser.add_argument('T',type=int,choices=(4,5))
    args=parser.parse_args()
    signal.signal(signal.SIGALRM,timeout)
    signal.alarm(590)
    start=time.monotonic()
    data={'scope':'Exhaustive balanced calendar orbits with floating optimization; nonbalanced uniform-dual bound recorded separately.',
          'command':f'python3 experiments/round13_search/explore.py {args.n} {args.T}',
          'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    try:
        data.update({'status':'completed','result':run(args.n,args.T)})
    except TimeoutError as error:
        data.update({'status':'timeout','error':str(error),'n':args.n,'T':args.T})
    finally:
        signal.alarm(0)
        data['elapsed_seconds']=time.monotonic()-start
        Path(__file__).with_name(f'exploration_n{args.n}_T{args.T}.json').write_text(
            json.dumps(data,indent=2,sort_keys=True)+'\n')
    if data['status']!='completed':
        print(json.dumps(data,indent=2))
        raise SystemExit(1)
    result=data['result']
    summary={key:result[key] for key in ('n','T','raw_tensor_count','balanced_partition_multisets',
                                        'balanced_symmetry_types','adjacent_layer_types',
                                        'target_hamming_layers','nonbalanced_success_upper_float')}
    summary['elapsed_seconds']=data['elapsed_seconds']
    summary['leading_types']=[{key:row[key] for key in ('calendar_masks','tensor','hamming_support',
                                                       'success_lower_float','success_upper_float')}
                              for row in result['all_types'][:6]]
    summary['best_restricted_success']=result['best_restricted'].get('success_lower_float')
    summary['best_other_layers_success']=result['best_other_layers'].get('success_lower_float')
    print(json.dumps(summary,indent=2))
