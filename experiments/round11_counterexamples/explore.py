"""Finite T=3 binary-calendar exploration; floats are NOT certificates.

Enumerates every integer 2x2x2 incidence tensor of mass n, then quotients
by all 48 relabelings of its three parts and their two states.  The
optimizer is bounded coordinate ascent for the nonnegative spectral
polynomial.  It records primal and entropy-dual success bounds (floating).
"""

import hashlib
import itertools
import json
import math
from pathlib import Path
import time


CELLS = tuple(itertools.product(range(2), repeat=3))
MAPS = tuple(tuple(CELLS.index(tuple(cell[p[t]] ^ flip[t] for t in range(3)))
                   for cell in CELLS)
             for p in itertools.permutations(range(3))
             for flip in itertools.product(range(2), repeat=3))


def compositions(total, length):
    if length == 1:
        yield (total,)
        return
    for first in range(total + 1):
        for tail in compositions(total - first, length - 1):
            yield (first,) + tail


def canonical(a):
    return min(tuple(a[j] for j in index) for index in MAPS)


def partitions(a):
    return [tuple(sum(a[i] for i, cell in enumerate(CELLS) if cell[t] == b)
                  for b in range(2)) for t in range(3)]


def optimize_component(edges, max_iterations=3000):
    vertices = [sorted({cell[t] for cell, count in edges}) for t in range(3)]
    x = [{b: len(vertices[t])**(-1/3) for b in vertices[t]} for t in range(3)]
    for iteration in range(max_iterations):
        old = [dict(v) for v in x]
        for t in range(3):
            values = {b: 0.0 for b in vertices[t]}
            for cell, count in edges:
                values[cell[t]] += count * math.prod(x[k][cell[k]] for k in range(3) if k != t)
            roots = {b: math.sqrt(value) for b, value in values.items()}
            norm = sum(value**3 for value in roots.values())**(1/3)
            x[t] = {b: value/norm for b, value in roots.items()}
        if max(abs(x[t][b]-old[t][b]) for t in range(3) for b in vertices[t]) < 2e-14:
            break
    raw = [math.prod(x[t][cell[t]] for t in range(3)) for cell, count in edges]
    total = sum(value*count for value, (cell, count) in zip(raw, edges))
    per_label = [value/total for value in raw]
    marginals = [{b: sum(count*w for w, (cell, count) in zip(per_label, edges) if cell[t] == b)
                  for b in vertices[t]} for t in range(3)]
    probabilities = [[w/marginals[t][cell[t]] for t in range(3)]
                     for w, (cell, count) in zip(per_label, edges)]
    lower = min(math.prod(row) for row in probabilities)
    entropy = sum(count*w*sum(-math.log(prob) for prob in row)
                  for w, row, (cell, count) in zip(per_label, probabilities, edges))
    return {'success_lower_float': lower, 'success_upper_float': math.exp(-entropy),
            'iterations': iteration+1, 'edges': [list(cell)+[count] for cell, count in edges],
            'probabilities_float': probabilities, 'dual_per_label_float': per_label}


def evaluate(a):
    pending = [(cell, count) for cell, count in zip(CELLS, a) if count]
    components = []
    while pending:
        component = [pending.pop()]
        vertices = {(t, cell[t]) for cell, count in component for t in range(3)}
        changed = True
        while changed:
            changed = False
            for i in reversed(range(len(pending))):
                cell, count = pending[i]
                if any((t, cell[t]) in vertices for t in range(3)):
                    component.append(pending.pop(i))
                    vertices.update((t, cell[t]) for t in range(3))
                    changed = True
        components.append(optimize_component(component))
    return {'tensor': list(a), 'margins': partitions(a),
            'success_lower_float': min(c['success_lower_float'] for c in components),
            'success_upper_float': min(c['success_upper_float'] for c in components),
            'components': components}


def run(n):
    tensors = set()
    count = 0
    for a in compositions(n, 8):
        tensors.add(canonical(a))
        count += 1
    results = [evaluate(a) for a in sorted(tensors)]
    results.sort(key=lambda row: row['success_lower_float'], reverse=True)
    balanced = [row for row in results if all(abs(a-b) <= 1 for a,b in row['margins'])]
    unbalanced = [row for row in results if row not in balanced]
    q = n//2
    repeated = [0]*8
    for (a,b), multiplicity in [((0,0),1),((0,1),q),((1,0),q)]:
        repeated[CELLS.index((a,b,a))] = multiplicity
    return {'n': n, 'raw_tensors': count, 'symmetry_types': len(results),
            'balanced_types': len(balanced), 'best': results[0],
            'best_balanced': balanced[0], 'best_unbalanced': unbalanced[0],
            'repeat_two_round_optimum': evaluate(tuple(repeated)), 'all_types': results}


if __name__ == '__main__':
    start = time.monotonic()
    data = {'scope': 'Exhaustive combinatorial enumeration; floating optimization only. No exact optimality claim.',
            'command': 'python3 experiments/round11_counterexamples/explore.py',
            'source_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            'instances': [run(n) for n in (5,7)], 'elapsed_seconds': time.monotonic()-start}
    path = Path(__file__).with_name('exploration.json')
    path.write_text(json.dumps(data, indent=2, sort_keys=True)+'\n')
    for instance in data['instances']:
        print({key: instance[key] for key in ('n','raw_tensors','symmetry_types','balanced_types')})
        for key in ('best','best_unbalanced','repeat_two_round_optimum'):
            row=instance[key]
            print(key, row['tensor'], row['success_lower_float'], row['success_upper_float'])
