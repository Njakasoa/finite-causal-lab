"""Exact calendar exclusions, separate from the floating spectral optimizer.

Build mode uses its weights only as suggestions. Verify mode recomputes the
full tensor coverage, both constructions and every integer-power inequality.
This is not a certificate of the winning calendar's exact success value.
"""

from fractions import Fraction as F
import argparse
import hashlib
import itertools
import json
from pathlib import Path


CELLS = tuple(itertools.product(range(2), repeat=3))
THRESHOLDS = {5: '59/1000', 7: '9/400'}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check_json_types(value, path=()):
    # Preserve the archive's existing null sentinels for absent primal cells.
    # Their positions are checked again against the reconstructed probabilities.
    if value is None:
        require(len(path) == 5 and path[0] == 'instances'
                and type(path[1]) is int and 0 <= path[1] < 2
                and path[2:4] == ('winner', 'probabilities')
                and type(path[4]) is int and 0 <= path[4] < 8,
                'null outside an absent-cell sentinel')
        return
    require(type(value) in (dict, list, str, int), 'inexact or unsupported JSON type')
    if type(value) is dict:
        require(all(type(key) is str for key in value), 'nonstring JSON key')
        for key, item in value.items():
            check_json_types(item, path+(key,))
    elif type(value) is list:
        for index, item in enumerate(value):
            check_json_types(item, path+(index,))


def fields(value, expected, message):
    require(type(value) is dict and set(value) == set(expected), message)


def tensor(value, n):
    require(type(value) is list and len(value) == 8
            and all(type(entry) is int and entry >= 0 for entry in value)
            and sum(value) == n, 'invalid integer tensor')
    return tuple(value)


def all_types(n):
    # Stars and bars, independent of explore.py's recursive compositions.
    result = set()
    for separators in itertools.combinations(range(n+7), 7):
        endpoints = (-1,) + separators + (n+7,)
        a = tuple(endpoints[j+1]-endpoints[j]-1 for j in range(8))
        orbit = []
        for order in itertools.permutations(range(3)):
            for flips in itertools.product(range(2), repeat=3):
                transformed = [0]*8
                for cell, count in zip(CELLS, a):
                    target = tuple(cell[order[t]] ^ flips[t] for t in range(3))
                    transformed[4*target[0]+2*target[1]+target[2]] = count
                orbit.append(tuple(transformed))
        result.add(min(orbit))
    return result


def data_for_weights(a, weights):
    require(type(weights) is list and len(weights) == 8
            and all(type(k) is int and k >= 0 for k in weights),
            'invalid integer dual weights')
    require(all(k == 0 for count, k in zip(a, weights) if not count), 'weight on absent label')
    total = sum(count*k for count,k in zip(a,weights))
    require(total > 0, 'empty dual support')
    masses = [[sum(count*k for count,k,cell in zip(a,weights,CELLS) if cell[t] == b)
               for b in range(2)] for t in range(3)]
    products = []
    probabilities = []
    for count,k,cell in zip(a,weights,CELLS):
        if count and k:
            row = [F(k,masses[t][cell[t]]) for t in range(3)]
            probabilities.append([str(p) for p in row])
            products.append(row[0]*row[1]*row[2])
        else:
            probabilities.append(None)
            products.append(None)
    return total, probabilities, products


def verify(document):
    check_json_types(document)
    fields(document, ('scope', 'instances'), 'incorrect document fields')
    require(document['scope'] == 'Exact winning calendar types and strict rejection of repeated T=2 optima; no exact success value.',
            'incorrect scope')
    output = []
    require(type(document['instances']) is list and len(document['instances']) == 2,
            'wrong instances')
    for case, expected_n in zip(document['instances'], (5,7)):
        fields(case, ('n', 'threshold', 'winner', 'exclusions', 'repeated_two_round_type'),
               'incorrect instance fields')
        n = case['n']
        require(type(n) is int and n == expected_n, 'wrong instance parameter')
        require(type(case['threshold']) is str and case['threshold'] == THRESHOLDS[n],
                'wrong threshold')
        threshold = F(case['threshold'])
        require(0 < threshold < 1, 'threshold outside (0,1)')
        types = all_types(n)
        fields(case['winner'], ('tensor', 'weights', 'probabilities', 'success'),
               'incorrect winner fields')
        winner = tensor(case['winner']['tensor'], n)
        require(winner in types, 'winner absent')
        total, probabilities, products = data_for_weights(winner,case['winner']['weights'])
        require(all(k > 0 for count,k in zip(winner,case['winner']['weights']) if count),
                'primal witness misses preparation')
        require(probabilities == case['winner']['probabilities'], 'primal probabilities changed')
        success = min(p for p in products if p is not None)
        require(str(success) == case['winner']['success'], 'wrong primal success')
        require(success > threshold, 'primal witness below threshold')
        excluded = set()
        require(type(case['exclusions']) is list, 'invalid exclusion list')
        for row in case['exclusions']:
            fields(row, ('tensor', 'weights'), 'incorrect exclusion fields')
            a = tensor(row['tensor'], n)
            require(a in types and a != winner and a not in excluded, 'incorrect exclusion coverage')
            excluded.add(a)
            total, probabilities, products = data_for_weights(a,row['weights'])
            # Entropy dual: every feasible common success s satisfies
            # s**total <= product_i R_i(w)**integer_weight_i.
            power = F(1)
            for count,k,product in zip(a,row['weights'],products):
                if count and k:
                    power *= product**(count*k)
            require(power < threshold**total, 'dual power fails to exclude type')
        require(excluded == types-{winner}, 'incomplete calendar exclusion')
        repeated = tensor(case['repeated_two_round_type'], n)
        # Known T=2 optimum incidence is [[1,q],[q,0]], unique up to
        # independent row/column permutations and transposition for these q.
        q = n//2
        repeated_raw = (1,0,q,0,0,q,0,0)
        repeated_orbit = set()
        for order in itertools.permutations(range(3)):
            for flips in itertools.product(range(2), repeat=3):
                transformed = [0]*8
                for cell,count in zip(CELLS,repeated_raw):
                    target = tuple(cell[order[t]] ^ flips[t] for t in range(3))
                    transformed[4*target[0]+2*target[1]+target[2]] = count
                repeated_orbit.add(tuple(transformed))
        require(repeated == min(repeated_orbit) and repeated in excluded, 'repetition not excluded')
        balanced = all(abs(sum(count for cell,count in zip(CELLS,winner) if cell[t] == 0)
                           -sum(count for cell,count in zip(CELLS,winner) if cell[t] == 1)) <= 1
                       for t in range(3))
        require(balanced, 'winner unbalanced')
        output.append({'n':n,'verified_types':len(types),'excluded_types':len(excluded),
                       'winning_type':list(winner),'success_lower_bound':str(success),
                       'all_other_types_strictly_below':str(threshold),
                       'all_optimal_normal_form_partitions_balanced':True})
    return output


def suggested_weights(row, scale):
    component = min(row['components'],key=lambda c:c['success_upper_float'])
    weights = [0]*8
    for edge,value in zip(component['edges'],component['dual_per_label_float']):
        weights[4*edge[0]+2*edge[1]+edge[2]] = max(1,round(scale*value))
    return weights


def build(output_dir=None):
    folder = Path(__file__).resolve().parent
    destination = folder if output_dir is None else Path(output_dir)
    source = json.loads((folder/'exploration.json').read_text())
    document = {'scope':'Exact winning calendar types and strict rejection of repeated T=2 optima; no exact success value.',
                'instances':[]}
    for instance in source['instances']:
        best = instance['best']
        weights = suggested_weights(best,10000)
        total,probabilities,products = data_for_weights(best['tensor'],weights)
        instance_result = {'n':instance['n'],'threshold':THRESHOLDS[instance['n']],
                           'winner':{'tensor':best['tensor'],'weights':weights,
                                     'probabilities':probabilities,
                                     'success':str(min(p for p in products if p is not None))},
                           'exclusions':[]}
        repeat = instance['repeat_two_round_optimum']['tensor']
        def canonical(a):
            values=[]
            for order in itertools.permutations(range(3)):
                for flips in itertools.product(range(2),repeat=3):
                    transformed=[0]*8
                    for cell,count in zip(CELLS,a):
                        target=tuple(cell[order[t]]^flips[t] for t in range(3))
                        transformed[4*target[0]+2*target[1]+target[2]]=count
                    values.append(transformed)
            return min(values)
        instance_result['repeated_two_round_type']=canonical(repeat)
        for row in instance['all_types']:
            if row['tensor'] != best['tensor']:
                instance_result['exclusions'].append({'tensor':row['tensor'],
                                                      'weights':suggested_weights(row,1000)})
        document['instances'].append(instance_result)
    result=verify(document)
    destination.mkdir(parents=True, exist_ok=True)
    path=destination/'certificate.json'
    path.write_text(json.dumps(document,indent=2,sort_keys=True)+'\n')
    print(json.dumps(result,indent=2))
    manifest={'command':'python3 experiments/round11_counterexamples/certify.py --build',
              'files':{p.name:hashlib.sha256(p.read_bytes()).hexdigest()
                       for p in (Path(__file__),folder/'explore.py',folder/'exploration.json',path)},
              'verified':result}
    (destination/'manifest.json').write_text(json.dumps(manifest,indent=2,sort_keys=True)+'\n')
    return path


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('certificate', nargs='?', type=Path)
    parser.add_argument('--build', action='store_true')
    parser.add_argument('--output-dir', type=Path)
    args = parser.parse_args()
    if args.build:
        if args.certificate is not None:
            parser.error('a certificate input cannot be combined with --build')
        build(args.output_dir)
    else:
        if args.output_dir is not None:
            parser.error('--output-dir requires --build')
        path=args.certificate if args.certificate is not None else Path(__file__).with_name('certificate.json')
        print(json.dumps(verify(json.loads(path.read_text())),indent=2))
