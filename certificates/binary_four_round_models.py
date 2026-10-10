"""Independent rational checks of the complete binary four-round family.

This validates finite models and Rayleigh bounds conditional on theorem FG;
it imports no generator and does not claim a compiled universal proof.
"""

import argparse
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
import json
from math import prod
from pathlib import Path


SCHEMA = 'binary-four-round-models-v1'
SCOPE = ('Exact rational finite-state witnesses, admissible scalar-root brackets '
         'and Rayleigh success upper bounds. Universal optimality relies on the '
         'analytical global binary four-round theorem and the candidate norm '
         'identity; these finite instances do not prove those results or provide '
         'a compiled formalization. Complete transcript laws and adaptive-policy '
         'trees are not enumerated.')
CONTRACT = {
    'action_before_observation': True,
    'all_preparations_and_policies': True,
    'external_clock': True,
    'hidden_persistent_seed': False,
    'shared_encoder_and_kernels': True,
    'counted_memory': 'states before and after every emission',
    'actions': 'integers modulo labels',
    'output_rule': '(proposal+action)%labels',
    'target_rule': '(preparation+action)%labels',
    'initial_state_rule': 'rows[preparation][0]',
    'next_state_rule': 'rows[proposal][time+1]; current state at final time',
}
CASE_FIELDS = ('labels', 'states', 'horizon', 'arithmetic', 'rows', 'weight_classes',
               'root_interval', 'root_values', 'root_N_values', 'y', 'x', 'r', 's',
               'weights', 'block_masses', 'encoder_states', 'kernels', 'successes',
               'minimum_success', 'rayleigh_numerator', 'rayleigh_denominator_square',
               'upper_bound_success', 'success_gap')


def require(condition, message):
    if not condition:
        raise ValueError(message)


def fields(value, names):
    require(type(value) is dict and set(value) == set(names), 'incorrect fields')


def vector(value, length):
    require(type(value) is list and len(value) == length, 'incorrect vector length')
    return value


def rational(value):
    require(type(value) is str, 'rational must be a string')
    try:
        result = F(value)
    except (ValueError, ZeroDivisionError) as error:
        raise ValueError('invalid rational') from error
    require(str(result) == value, 'noncanonical rational')
    return result


def exact_json(value):
    require(type(value) in (dict, list, str, int), 'inexact or unsupported JSON type')
    if type(value) is dict:
        require(all(type(key) is str for key in value), 'nonstring key')
        for item in value.values():
            exact_json(item)
    elif type(value) is list:
        for item in value:
            exact_json(item)


def verify_case(case, bits):
    exact_json(case)
    fields(case, CASE_FIELDS)
    fields(case['arithmetic'], ('q', 'h', 'u', 'v'))
    q, h, u, v = (case['arithmetic'][key] for key in ('q', 'h', 'u', 'v'))
    require(all(type(x) is int for x in (q, h, u, v)), 'noninteger arithmetic')
    require(q >= 1 and h == q-1 and min(u, v) >= 0 and u+v == h, 'invalid family parameters')
    n = 2*q+1
    require((case['labels'], case['states'], case['horizon']) == (n, 2, 4), 'incorrect model size')
    rows = vector(case['rows'], n)
    for row in rows:
        vector(row, 4)
        require(all(type(bit) is int and bit in (0, 1) for bit in row), 'state outside memory')
    expected = {(1, 1, 0, 0): 1, (1, 0, 1, 0): u, (0, 1, 0, 1): u,
                (1, 0, 0, 1): v, (0, 1, 1, 0): v,
                (1, 0, 1, 1): 1, (0, 1, 1, 1): 1}
    require(Counter(map(tuple, rows)) == Counter({cell: count for cell, count in expected.items() if count}),
            'calendar is not in the optimal family')
    classes = ['special' if row == [1, 1, 0, 0] else 'triple' if sum(row) == 3 else 'cross'
               for row in rows]
    require(case['weight_classes'] == classes, 'incorrect weight classes')

    def n_value(y):
        return h*(1-y**4)+2*y

    def root_value(y):
        if h == 0:
            return 16-y**4*(2+y**4)
        # Reconstruct from the equality of weighted products, using the
        # substituted rational x instead of the builder's N(y)^4 expression.
        x = (h+2*y)/y**4-h
        return (x**4*(h+y)-(h+2*y+y**5)/y**8)*y**16

    lo, hi = map(rational, vector(case['root_interval'], 2))
    require(1 < lo <= hi and hi-lo <= F(1, 2**bits), 'invalid root interval')
    n_values = [n_value(lo), n_value(hi)]
    require(min(n_values) > 0, 'extraneous root branch with nonpositive weight')
    require(list(map(rational, vector(case['root_N_values'], 2))) == n_values, 'incorrect admissibility values')
    values = [root_value(lo), root_value(hi)]
    require(list(map(rational, vector(case['root_values'], 2))) == values, 'incorrect root values')
    require(values[0] >= 0 >= values[1], 'root signs do not bracket a solution')
    require(lo < hi or values[0] == 0, 'singleton interval is not a root')
    y = rational(case['y'])
    require(y == (lo+hi)/2, 'incorrect root approximation')
    x = n_value(y)/y**4
    require(x > 0 and rational(case['x']) == x, 'incorrect special weight')
    r, s = x*y, y
    require(rational(case['r']) == r and rational(case['s']) == s, 'incorrect Rayleigh ratios')
    weights = [x if kind == 'special' else y if kind == 'triple' else F(1) for kind in classes]
    require(list(map(rational, vector(case['weights'], n))) == weights, 'incorrect emission weights')
    blocks = [[[i for i in range(n) if rows[i][t] == bit] for bit in (0, 1)] for t in range(4)]
    require(all(list(map(len, partition)) == [q, q+1] for partition in blocks), 'unbalanced margin')
    masses = [[sum((weights[i] for i in block), F(0)) for block in partition] for partition in blocks]
    supplied = [list(map(rational, vector(row, 2))) for row in vector(case['block_masses'], 4)]
    require(supplied == masses, 'incorrect block masses')
    require(case['encoder_states'] == [row[0] for row in rows], 'incorrect common encoder')
    kernels = vector(case['kernels'], 4)
    probabilities = [[F(0)]*4 for _ in range(n)]
    for t, partition in enumerate(blocks):
        vector(kernels[t], 2)
        for bit, block in enumerate(partition):
            outcomes = vector(kernels[t][bit], len(block))
            seen = set()
            total = F(0)
            for entry in outcomes:
                vector(entry, 3)
                label, destination, raw_probability = entry
                require(type(label) is int and label in block and label not in seen,
                        'invalid or repeated emitted label')
                seen.add(label)
                expected_destination = rows[label][t+1] if t < 3 else bit
                require(type(destination) is int and destination == expected_destination,
                        'incorrect transition after emission')
                probability = rational(raw_probability)
                require(probability == weights[label]/masses[t][bit], 'incorrect emission probability')
                probabilities[label][t] = probability
                total += probability
            require(total == 1, 'unnormalized kernel')
    successes = [prod(row) for row in probabilities]
    require(list(map(rational, vector(case['successes'], n))) == successes, 'incorrect word successes')
    minimum = min(successes)
    require(rational(case['minimum_success']) == minimum, 'incorrect minimum success')
    ratios = (r, r, s, s)
    numerator = sum(prod(ratios[t] for t in range(4) if row[t]) for row in rows)
    require(rational(case['rayleigh_numerator']) == numerator, 'incorrect Rayleigh numerator')
    denominator_fourth = prod(1+ratio**4 for ratio in ratios)
    denominator_square = rational(case['rayleigh_denominator_square'])
    require(denominator_square > 0 and denominator_square**2 == denominator_fourth,
            'incorrect Rayleigh denominator')
    upper = denominator_fourth/numerator**4
    require(rational(case['upper_bound_success']) == upper, 'incorrect upper bound')
    require(0 < minimum <= upper <= 1, 'invalid success bounds')
    gap = upper-minimum
    require(rational(case['success_gap']) == gap, 'incorrect success gap')
    return {'q': q, 'u': u, 'v': v, 'labels': n, 'constant_words_checked': n,
            'minimum_success': str(minimum), 'upper_bound_success': str(upper),
            'success_gap': str(gap), 'relative_gap': str(gap/upper)}


def verify(document):
    fields(document, ('schema', 'bits', 'scope', 'contract', 'cases'))
    require(document['schema'] == SCHEMA and document['scope'] == SCOPE, 'incorrect scope')
    fields(document['contract'], CONTRACT)
    require(all(type(document['contract'][key]) is type(value) and document['contract'][key] == value
                for key, value in CONTRACT.items()), 'changed operational or memory contract')
    bits = document['bits']
    require(type(bits) is int and 96 <= bits <= 4096, 'invalid root precision')
    cases = document['cases']
    require(type(cases) is list and len(cases) > 0, 'missing cases')
    results = [verify_case(case, bits) for case in cases]
    keys = [(row['q'], row['u']) for row in results]
    require(len(set(keys)) == len(keys), 'duplicate model')
    return {'schema': SCHEMA, 'scope': SCOPE, 'verified_models': len(results),
            'kernels_checked': 8*len(results),
            'constant_words_checked': sum(row['labels'] for row in results),
            'max_success_gap': str(max(F(row['success_gap']) for row in results)),
            'max_relative_gap': str(max(F(row['relative_gap']) for row in results)), 'cases': results}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('certificate', type=Path)
    args = parser.parse_args()
    result = verify(json.loads(args.certificate.read_text()))
    result['certificate_sha256'] = sha256(args.certificate.read_bytes()).hexdigest()
    print(json.dumps(result, indent=2, sort_keys=True))
