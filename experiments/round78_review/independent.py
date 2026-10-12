"""Independent exact review of all IC78 margins, finite CP lists and pencils.

Inputs are JSON certificates. No constructor or historical executable is
imported; the only local dependency is round78_review.exact.
"""
import argparse
from collections import Counter, defaultdict
from copy import deepcopy
from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha256
from itertools import combinations, product
import json
from math import ceil, gcd, lcm
from pathlib import Path
import signal
import time

from .exact import (add, counts, derivative, determinant, divide, dot, encode,
                    evaluate, gram, interpolate, interval, kernel, mul,
                    populations, rank, reduced_column, root_count, rref,
                    scale, solve, transpose, trim)

ROOT = Path(__file__).resolve().parents[2]
DEFAULT = ROOT/'experiments/round78_independent/finite_stationarity.json'


def cells_key(cells):
    return tuple(sorted((kind, tuple(ix)) for kind, ix in cells))


def canonical_order(order):
    return tuple(tuple(sorted(tuple(e) for e in block)) for block in order)


def weak_orders(eh, lh, t, ab):
    events = [(kind, j, k) for kind in ('c', 'l') for j, k in product((0, 1), repeat=2)]
    relative_t, relative_ab = F(t+2, 2), F(ab+2, 2)
    values = {e: e[1]+relative_t*e[2] if e[0] == 'c' else relative_ab*e[1]+e[2] for e in events}
    groups = [tuple(e for e in events if e[0] == kind and values[e] == value)
              for kind in ('c', 'l') for value in sorted({values[e] for e in events if e[0] == kind})]
    position = {e: i for i, group in enumerate(groups) for e in group}
    edges = {(position[x], position[y]) for x in events for y in events
             if x[0] == y[0] and values[x] < values[y]}
    for j, e, mark in product((0, 1), repeat=3):
        cube, line = position['c', j, lh], position['l', e, mark]
        # Integer plus a remainder strictly between -1 and 0 or 0 and 1.
        line_above = eh-j > 0 if e == mark == 0 else eh-j >= 0
        edges.add((cube, line) if line_above else (line, cube))
    def extend(remaining, prefix):
        if not remaining:
            yield tuple(prefix)
            return
        minimal = [i for i in sorted(remaining) if not any(y == i and x in remaining for x, y in edges)]
        for size in range(1, len(minimal)+1):
            for chosen in combinations(minimal, size):
                group = tuple(sorted(e for i in chosen for e in groups[i]))
                yield from extend(remaining-set(chosen), prefix+[group])
    return set(extend(set(range(len(groups))), []))


def inventory():
    source = json.loads((ROOT/'experiments/round51/soft_orders.json').read_text())
    all_contexts = defaultdict(set)
    total_phases = 0
    order_count = 0
    for row in source['orders']:
        context = tuple(row[k] for k in ('epsilon_h', 'L_h', 't_order', 'ab_order'))
        expected = weak_orders(*context)
        actual = {canonical_order(order) for order in row['weak_orders']}
        assert expected == actual and len(actual) == len(row['weak_orders']), context
        order_count += len(actual)
        for order in actual:
            position = {event: 2*i for i, block in enumerate(order) for event in block}
            for threshold in range(-1, 2*len(order)):
                for triangle in (((0, 0), (1, 0), (0, 1)), ((1, 0), (0, 1), (1, 1))):
                    cells = []
                    for j, k in triangle:
                        if threshold <= position['c', j, k]:
                            cells.append(('cube', (0, j, k)))
                        if threshold >= position['c', j, k]:
                            cells.append(('cube', (1, j, k)))
                    for mark in (0, 1):
                        a, b = position['l', 0, mark], position['l', 1, mark]
                        if threshold <= a:
                            cells.append(('line', (0, mark)))
                        if a <= threshold <= b:
                            cells.append(('line', (1, mark)))
                        if threshold >= b:
                            cells.append(('line', (2, mark)))
                    all_contexts[cells_key(cells)].add(context)
                    total_phases += 1
    assert len(source['orders']) == 36 and order_count == 260 and total_phases == 7800
    assert set(all_contexts) == {cells_key(row['cells']) for row in source['supports']}
    assert len(all_contexts) == 222
    independent = {}
    excluded = []
    for index, row in enumerate(source['supports']):
        cells = cells_key(row['cells'])
        matrix = transpose([reduced_column(2, cell) for cell in cells])
        dimension = rank(matrix)
        assert dimension == row['rank']
        if dimension != len(cells):
            continue
        assert dimension in (5, 6)
        mass_map, compatibility = mass_maps(2, cells)
        assert len(compatibility) == 6-dimension
        rhs = [(2, 0, 0, 0, 0), (1, 0, 0, 0, 0), (0, 2, 0, 0, 0),
               (0, 0, 0, 0, 2), (0, 0, 0, 1, 0), (0, 0, 4, 0, 0)]
        forms = [tuple(dot(c, col) for col in transpose(rhs)) for c in compatibility]
        forbidden = any((all(x == 0 for j, x in enumerate(form) if j != 2) and form[2] != 0)
                        or (form[0] == -form[2] != 0 and all(form[j] == 0 for j in (1, 3, 4)))
                        for form in forms)
        if forbidden:
            excluded.append(index)
            continue
        physical = sorted(context for context in all_contexts[cells]
                          if context[0] == context[1] or context[2] != 0)
        contexts = sorted({(eh, lh, 0 if eh == lh else order) for eh, lh, order, ab in physical})
        independent[index] = dict(cells=cells, rank=dimension, contexts=contexts,
                                  angular_contexts=physical)
    assert excluded == [0, 14, 15, 29] and len(independent) == 154
    assert sum(2*len(row['contexts']) for row in independent.values()) == 664
    return independent, dict(threshold_domains=36, weak_orders=260, phase_instances=7800,
                             catalogue_supports=222, independent_remaining=154,
                             historical_margin_exclusions=excluded,
                             exact_obligations=664,
                             angular_diagonals_included=True, hard_second_pair_at_t1_excluded=True)


@lru_cache(None)
def mass_maps(layer, cells):
    matrix = transpose([reduced_column(layer, cell) for cell in cells])
    identity = [[F(i == j) for j in range(6)] for i in range(6)]
    rows, pivots = rref([list(row)+unit for row, unit in zip(matrix, identity)], len(cells))
    mapping = [[F(0)]*6 for _ in cells]
    for row, pivot in zip(rows, pivots):
        mapping[pivot] = row[len(cells):]
    compatibility = [row[len(cells):] for row in rows[len(pivots):]]
    assert all(dot(c, column) == 0 for c in compatibility for column in transpose(matrix))
    return mapping, compatibility


def targets(layer, sign):
    # Full categorical margins are reconstructed before selecting six rows.
    al = ((1, -1, 0, 0, 0, 0), (0, 1, 0, 0, 0, 0))
    ah = ((1, 0, -1, 0, 0, 0), (0, 0, 1, 0, 0, 0))
    sl = ((1, -1, 0, sign, 0, 0), (0, 1, 0, -sign, 0, 0))
    sh = ((1, 0, -1, 0, -sign, 0), (0, 0, 1, 0, sign, 0))
    blocks = (al, ah, sl, sh)
    multipliers = (4, 2, 2, 1) if layer == 1 else (2, 4, 1, 2)
    full = [tuple(F(c)*factor for c in form) for block, factor in zip(blocks, multipliers) for form in block]
    def summed(i, j):
        return tuple(x+y for x, y in zip(full[i], full[j]))
    if layer == 1:
        selected = [summed(2, 3), summed(6, 7), full[1], full[3], full[7], full[5]]
    else:
        selected = [summed(0, 1), summed(4, 5), full[1], full[7], full[5], full[3]]
    return tuple(selected), tuple(full)


def hard_cells(context):
    eh, lh, order = context
    singleton = 2*eh if eh == lh else 1 if order < 0 else 2*lh
    return (('cube', (1, 0, 0)), ('cube', (0, 1, 0)),
            ('cube', (0, 0, 1)), ('cube', (0, 1, 1)),
            ('line', (eh, lh)), ('line', (eh+1, lh)), ('line', (singleton, 1-lh)))


@lru_cache(None)
def affine_masses(layer, cells, sign):
    mapping, compatibility = mass_maps(layer, cells)
    target, full = targets(layer, sign)
    forms = [tuple(dot(row, col) for col in transpose(target)) for row in mapping]
    equalities = [tuple(dot(row, col) for col in transpose(target)) for row in compatibility]
    if layer == 1:
        directions = kernel(transpose([reduced_column(layer, cell) for cell in cells]))
        assert len(directions) == 1
        direction = [x/directions[0][3] for x in directions[0]]
        assert direction == [1, -1, -1, 1, 1, -1, 0]
        anchor = forms[3]
        forms = [tuple(x-d*y+(d if j == 5 else 0) for j, (x, y) in enumerate(zip(form, anchor)))
                 for form, d in zip(forms, direction)]
        assert forms[3] == (0, 0, 0, 0, 0, 1)
    else:
        assert rank(transpose([reduced_column(layer, cell) for cell in cells])) == len(cells)
    # Eight original population equations hold modulo the exact compatibility.
    errors = []
    for i in range(8):
        observed = [sum(counts(layer, cell)[i]*form[j] for cell, form in zip(cells, forms)) for j in range(6)]
        errors.append(tuple(x-y for x, y in zip(observed, full[i])))
    assert rank([*equalities, *errors]) == rank(equalities)
    return tuple(forms), tuple(equalities)


@lru_cache(None)
def source_rows(cells, context, sign):
    rows = [('p', (0, 0, 0, 1, 0, 0), True), ('q', (0, 0, 0, 0, 1, 0), True),
            ('c', (0, 0, 0, -1, 2, 0), True), ('h', (0, 0, 0, 2, -1, 0), True),
            ('AL1', (0, 1, 0, 0, 0, 0), True), ('AL0', (1, -1, 0, 0, 0, 0), True),
            ('AH1', (0, 0, 1, 0, 0, 0), True), ('AH0', (1, 0, -1, 0, 0, 0), True),
            ('SL1', (0, 1, 0, -sign, 0, 0), True), ('SL0', (1, -1, 0, sign, 0, 0), True),
            ('SH1', (0, 0, 1, 0, sign, 0), True), ('SH0', (1, 0, -1, 0, -sign, 0), True)]
    soft, compatibility = affine_masses(2, cells, sign)
    rows.extend(('soft_mass_'+str(i), form, False) for i, form in enumerate(soft))
    for i, form in enumerate(compatibility):
        rows.append(('compatibility_plus_'+str(i), form, False))
        rows.append(('compatibility_minus_'+str(i), tuple(-x for x in form), False))
    hard, compatibility = affine_masses(1, hard_cells(context), sign)
    assert not compatibility
    rows.extend(('hard_mass_'+str(i), form, False) for i, form in enumerate(hard))
    return tuple((name, tuple(map(F, form)), strict) for name, form, strict in rows)


def check_multiplier(certificate, rows, bound=False):
    weights = tuple(map(F, certificate['weights']))
    assert len(weights) == len(rows) and min(weights) >= 0
    total = tuple(sum(weight*form[j] for weight, (_, form, _) in zip(weights, rows)) for j in range(6))
    assert total == tuple(map(F, certificate['total_row']))
    active = [dict(name=name, row=tuple(form), weight=weight,
                   **({} if bound else dict(strict=strict)))
              for weight, (name, form, strict) in zip(weights, rows) if weight]
    assert encode(active) == certificate['active']
    if bound:
        k = F(certificate['K'])
        assert k > 0 and total == (-1, 0, 0, k, k, 0)
        assert F(certificate['strict_upper_bound_l_and_r']) == 3*k
        assert certificate['max_l_and_r'] == ceil(3*k)-1
    else:
        strict = sum(weight for weight, (_, _, strict) in zip(weights, rows) if strict)
        assert strict == F(certificate['strict_weight']) > 0
        assert total[0] <= 0 and all(x == 0 for x in total[1:])


def congruences(profile):
    l, r, a, b, sign = profile
    c = 2*l-r
    residues = []
    for coefficient, modulus, rhs in ((2*c, 3*l, 2*r+3*a-sign), (c, 3*r, r+3*b+sign)):
        divisor = gcd(coefficient, modulus)
        if rhs % divisor:
            return None
        period = modulus//divisor
        residue = (rhs//divisor)*pow(coefficient//divisor, -1, period) % period if period > 1 else 0
        residues.append((residue, period))
    (a0, m), (b0, n) = residues
    common = gcd(m, n)
    if (b0-a0) % common:
        return None
    quotient = ((b0-a0)//common)*pow(m//common, -1, n//common) % (n//common) if n//common > 1 else 0
    period = lcm(m, n)
    residue = (a0+m*quotient) % period
    assert (2*c*residue-2*r-3*a+sign) % (3*l) == 0
    assert (c*residue-r-3*b-sign) % (3*r) == 0
    return residue, period


def at_profile(form, profile, theta=0):
    l, r, a, b, s = profile
    return dot(form, (F(1), F(a, l), F(b, r), F(1, l), F(1, r), F(theta)))


def mass_interval(cells, context, profile):
    sign = profile[-1]
    soft_forms, compatibility = affine_masses(2, cells, sign)
    if any(at_profile(form, profile) for form in compatibility):
        return 'soft_compatibility_failed', None
    soft = [at_profile(form, profile) for form in soft_forms]
    if min(soft) < 0:
        return 'soft_nonnegativity_failed', None
    hard_forms, _ = affine_masses(1, hard_cells(context), sign)
    base = [at_profile(form, profile) for form in hard_forms]
    direction = [form[5] for form in hard_forms]
    if any(b < 0 and d == 0 for b, d in zip(base, direction)):
        return 'hard_nonnegativity_failed', None
    lo = max(-b/d for b, d in zip(base, direction) if d > 0)
    hi = min(-b/d for b, d in zip(base, direction) if d < 0)
    if lo > hi:
        return 'hard_nonnegativity_failed', None
    return None, (soft, base, direction, (lo, hi))


def enumerate_bound(record):
    cells, context, sign = cells_key(record['cells']), tuple(record['context']), record['sign']
    maximum = record['bound']['max_l_and_r']
    counts_out = Counter()
    feasible = []
    for l, r in product(range(3, maximum+1), repeat=2):
        if 2*l <= r or 2*r <= l:
            continue
        for a, b in product(range(1, l), range(1, r)):
            profile = (l, r, a, b, sign)
            if min(populations(profile)) <= 0:
                continue
            counts_out['positive_integer_profiles'] += 1
            failure, data = mass_interval(cells, context, profile)
            if failure:
                counts_out[failure] += 1
                continue
            cp = congruences(profile)
            if cp is None:
                counts_out['CP_failed'] += 1
                continue
            counts_out['CP_margin_feasible'] += 1
            feasible.append((profile, cp, data[0], data[3]))
    expected = record['enumeration']
    assert dict(counts_out) == expected['counts']
    assert len(feasible) == len(expected['CP_margin_feasible'])
    for (profile, cp, soft, limits), old in zip(feasible, expected['CP_margin_feasible']):
        assert list(profile) == old['profile']
        assert cp == (old['CP']['residue'], old['CP']['period'])
        seed = old['CP']['seed']
        assert seed % cp[1] == cp[0]
        l, r, a, b, s = profile
        total = (2*l-r)*seed-r
        low, high = F(2*total, 3*l), F(total, 3*r)
        dl, dh = low.numerator//low.denominator, high.numerator//high.denominator
        assert low-dl == F(3*a-s, 3*l) and high-dh == F(3*b+s, 3*r)
        assert 0 <= dl and dl+1 <= seed and 0 <= dh and dh+1 <= seed+1
        assert l*dl+a+r*dh+b == total
        assert l*dl+a-s+r*dh+b+s == total
        assert list(map(str, soft)) == old['soft_masses']
        assert list(map(str, limits)) == old['hard_interval']
        assert old['endpoint_or_singleton_retained'] is True
    return feasible, counts_out


def reconstruct_pencil(cells, context, profile):
    failure, masses = mass_interval(cells, context, profile)
    assert failure is None
    soft, base, direction, limits = masses
    l, r = profile[:2]
    hc = hard_cells(context)
    rows = [(1, cell, F(2*l-r, 3)*mass) for cell, mass in zip(hc, base)]
    rows.extend((2, cell, F(2*r-l, 3)*mass) for cell, mass in zip(cells, soft))
    matrix, rhs = gram(profile, rows)
    delta, _ = gram(profile, [(1, cell, F(2*l-r, 3)*d) for cell, d in zip(hc, direction)])
    factor = 9*F(1, l)*F(1, r)*(F(1, l)+F(1, r))
    matrix = [[factor*x for x in row] for row in matrix]
    delta = [[factor*x for x in row] for row in delta]
    rhs = [factor*x for x in rhs]
    assert rank(delta) == 4
    # Hard circuit, using all seven declared columns even if a mass is zero.
    raw_rows = [tuple(sum(count*value for count, value in zip(counts(1, cell), col))
                      for col in transpose(((0, 0, 0, 0, 0), (1, 0, 0, 0, 0),
                                            (0, 1, 0, 0, 0), (0, 1, 1, 0, 0),
                                            (0, 0, 0, 0, 0), (0, 0, 0, 1, 0),
                                            (0, 0, 0, 0, 0), (0, 0, 0, 0, 1)))) for cell in hc]
    circuit = [[sum(d*row[i]*row[j] for d, row in zip(direction, raw_rows)) for j in range(5)] for i in range(5)]
    assert all(delta[i][j] == -factor*F(2*l-r, 3)*circuit[i][j] for i, j in product(range(5), repeat=2))
    return matrix, delta, rhs, masses


def at_parameter(matrix, delta, t):
    return [[x+t*y for x, y in zip(row, direction)] for row, direction in zip(matrix, delta)]


def check_stationarity(record, old):
    cells, context = cells_key(record['cells']), tuple(record['context'])
    profile = tuple(old['profile'])
    matrix, delta, rhs, masses = reconstruct_pencil(cells, context, profile)
    soft, base, direction, (lo, hi) = masses
    assert [str(lo), str(hi)] == old['interval']
    endpoints = sorted({lo, hi})
    assert len(endpoints) == len(old['endpoints']) == len(old['endpoint_PD_minor_lists'])
    minor_lists = []
    for theta, endpoint in zip(endpoints, old['endpoints']):
        evaluated = at_parameter(matrix, delta, theta)
        minors = [determinant([row[:j] for row in evaluated[:j]]) for j in range(1, 6)]
        assert min(minors) > 0
        minor_lists.append(list(map(str, minors)))
        v = solve(evaluated, rhs)
        assert list(map(str, v)) == endpoint['potential']
        circuit = dot(v, [dot(row, v) for row in delta])
        assert circuit == F(endpoint['hard_circuit']) != 0
        assert endpoint['status'] == 'EXCLUDED_DECLARED_HARD_CIRCUIT'
        assert endpoint['declared_zero_mass_cells_remain_tight'] is True
        assert list(map(str, (b+theta*d for b, d in zip(base, direction)))) == endpoint['hard_masses']
        assert list(map(str, soft)) == endpoint['soft_masses']
    assert minor_lists == old['endpoint_PD_minor_lists']
    if lo == hi:
        assert old['status'] == 'EXCLUDED_SINGLETON'
        return 'EXCLUDED_SINGLETON', len(endpoints)
    det_values, num_values = [], [[] for _ in range(5)]
    for t in range(6):
        evaluated = at_parameter(matrix, delta, t)
        det_values.append(determinant(evaluated))
        for j in range(5):
            modified = [[rhs[i] if k == j else evaluated[i][k] for k in range(5)] for i in range(5)]
            num_values[j].append(determinant(modified))
    det = interpolate(det_values)
    nums = [interpolate(values) for values in num_values]
    assert len(det) <= 5 and all(len(num) <= 5 for num in nums)
    assert list(map(str, det)) == old['determinant']
    assert [list(map(str, num)) for num in nums] == old['potential_numerators']
    for i in range(5):
        left = (F(0),)
        for j in range(5):
            left = add(left, mul((matrix[i][j], delta[i][j]), nums[j]))
        assert left == scale(det, rhs[i])
    critical = (F(0),)
    for i, j in product(range(5), repeat=2):
        critical = add(critical, scale(mul(nums[i], nums[j]), -delta[i][j]))
    energy = (F(0),)
    for x, num in zip(rhs, nums):
        energy = add(energy, scale(num, x))
    assert critical == add(mul(derivative(energy), det), scale(mul(energy, derivative(det)), -1))
    assert len(critical) <= 7
    assert list(map(str, critical)) == old['critical_polynomial']
    reduced = critical
    roots_at_endpoints = []
    for endpoint in (lo, hi):
        if evaluate(reduced, endpoint) == 0:
            roots_at_endpoints.append(str(endpoint))
            while len(reduced) > 1 and evaluate(reduced, endpoint) == 0:
                reduced, rem = divide(reduced, (-endpoint, F(1)))
                assert not any(rem)
    assert roots_at_endpoints == old['root']['endpoint_polynomial_roots']
    interior_count = root_count(reduced, lo, hi) if len(reduced) > 1 else 0
    assert interior_count in (0, 1)
    if interior_count == 0:
        assert old['root']['status'] == 'NO_INTERIOR_ROOT' and old['status'] == 'EXCLUDED_NO_INTERIOR_ROOT'
        return old['status'], len(endpoints)
    isolated = old['root']
    il, ih = map(F, isolated['interval'])
    assert lo < il <= ih < hi
    assert list(map(str, reduced)) == isolated['isolating_polynomial']
    assert (evaluate(reduced, il) == 0) if il == ih else root_count(reduced, il, ih) == 1
    # Every actual rejection in this dataset is a necessary strict branch sign.
    classification = old['classification']
    assert classification['status'] == 'EXACT_NECESSARY_CONDITION_FAILED'
    for check in classification['checks']:
        name = check['name']
        valid = {'x>0': (1, 0, 0, 0, 0), 'z>0': (0, 0, 1, 0, 0),
                 'u>0': (0, 0, 0, 1, 0), 'w>0': (0, 0, 0, 0, 1),
                 'x-z>0': (1, 0, -1, 0, 0), 'x-u>0': (1, 0, 0, -1, 0)}
        assert name in valid and tuple(check['row']) == valid[name] and check['strict'] is True
        numerator = (F(0),)
        for coefficient, num in zip(valid[name], nums):
            numerator = add(numerator, scale(num, coefficient))
        assert list(map(str, numerator)) == check['numerator']
        lower, upper = interval(numerator, il, ih)
        assert lower > 0 or upper < 0
        sign = 1 if lower > 0 else -1
        assert sign == check['sign']
    assert classification['checks'][-1]['sign'] < 0
    assert classification['failed_condition'] == classification['checks'][-1]['name']
    assert classification['failed_condition'] in ('x-z>0', 'w>0')
    assert old['status'] == 'EXCLUDED_INTERIOR_NECESSARY_SIGN'
    return old['status'], len(endpoints)


def verify(path):
    data = json.loads(path.read_text())
    catalogue, coverage = inventory()
    expected_keys = {(index, context, sign) for index, row in catalogue.items()
                     for context in row['contexts'] for sign in (-1, 1)}
    actual_keys = {(row['source_index'], tuple(row['context']), row['sign']) for row in data['records']}
    assert actual_keys == expected_keys and len(data['records']) == 664
    stats = Counter()
    profile_stats = Counter()
    branch_stats = Counter()
    labels = defaultdict(list)
    bounds = []
    endpoints = 0
    checked_profiles = []
    for row in data['records']:
        index, cells, context, sign = row['source_index'], cells_key(row['cells']), tuple(row['context']), row['sign']
        assert cells == catalogue[index]['cells'] and row['rank'] == catalogue[index]['rank']
        source = source_rows(cells, context, sign)
        status = row['status']
        if status == 'EXCLUDED_BY_MARGIN_FARKAS':
            check_multiplier(row['certificate'], source)
            stats['Farkas'] += 1
        elif status == 'NO_FINITE_MARGIN_BOUND':
            assert 'bound' not in row and 'certificate' not in row
            stats['open'] += 1
        else:
            check_multiplier(row['bound'], source, bound=True)
            bounds.append(dict(source_index=index, context=context, sign=sign,
                               K=F(row['bound']['K']), maximum=row['bound']['max_l_and_r']))
            feasible, counts_out = enumerate_bound(row)
            stats['finite_bounds'] += 1
            if status == 'EXCLUDED_BY_FINITE_CP_REDUCTION':
                assert not feasible
                stats['finite_CP_empty'] += 1
            else:
                assert status == 'EXCLUDED_BY_FINITE_STATIONARITY'
                assert len(row['stationarity_checks']) == len(feasible)
                stats['finite_stationarity_records'] += 1
                for (profile, _, _, _), old in zip(feasible, row['stationarity_checks']):
                    assert list(profile) == old['profile'] and old['cells'] == row['cells'] and old['context'] == row['context']
                    outcome, count = check_stationarity(row, old)
                    profile_stats[outcome] += 1
                    endpoints += count
                    if outcome == 'EXCLUDED_INTERIOR_NECESSARY_SIGN':
                        branch_stats[old['classification']['failed_condition']] += 1
                    checked_profiles.append(dict(source_index=index, context=context, profile=profile,
                                                 interval=old['interval'], status=outcome))
        labels[index].append(status)
    closed = [index for index in sorted(labels) if all(status.startswith('EXCLUDED_') for status in labels[index])]
    margin_closed = [index for index in sorted(labels)
                     if all(status in ('EXCLUDED_BY_MARGIN_FARKAS', 'EXCLUDED_BY_FINITE_CP_REDUCTION') for status in labels[index])]
    assert closed == [16, 17, 18, 19, 33, 34, 39, 40, 45, 46, 69, 70, 71, 73, 83, 149, 150, 151]
    assert margin_closed == [16, 17, 34, 39, 40, 45, 46, 69, 70]
    assert stats == {'Farkas': 163, 'open': 450, 'finite_bounds': 51,
                     'finite_CP_empty': 26, 'finite_stationarity_records': 25}
    assert endpoints == 275
    assert profile_stats == {'EXCLUDED_NO_INTERIOR_ROOT': 61, 'EXCLUDED_INTERIOR_NECESSARY_SIGN': 55,
                             'EXCLUDED_SINGLETON': 43}
    assert branch_stats == {'x-z>0': 50, 'w>0': 5}
    assert closed == data['summary']['fully_excluded_supports']
    rank_counts = Counter(catalogue[index]['rank'] for index in closed)
    assert rank_counts == {6: 11, 5: 7}
    # Short 16/17 proof is checked at the actual categorical moment columns.
    for index in (16, 17):
        cells = catalogue[index]['cells']
        for kind, ix in cells:
            if kind == 'cube':
                i, j, k = ix
                assert i == 0 and j+k >= 1
            else:
                n, mark = ix
                assert n <= 1-mark
    return dict(status='PASS_INDEPENDENT_IC78_FULL_RECONSTRUCTION', coverage=coverage,
                record_counts=stats, closed_by_margins_and_CP=margin_closed,
                closed_total=closed, closed_rank_counts=rank_counts,
                remaining_independent_supports=154-len(closed),
                finite_population_bounds=bounds, checked_profile_pencils=159,
                checked_rational_endpoints=275, profile_rejections=profile_stats,
                interior_branch_failures=branch_stats, profiles=checked_profiles,
                all_original_eight_category_margins_reconstructed=True,
                all_hard_zero_mass_columns_retained_for_circuit=True,
                no_discovery_solver_imported=True, no_arbitrary_population_or_Q_bound=True,
                no_global_degree_or_alignment_claim=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--certificate', type=Path, default=DEFAULT)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    signal.alarm(540)
    started = time.monotonic()
    result = verify(args.certificate)
    sources = (Path(__file__).resolve(), Path(__file__).with_name('exact.py'), args.certificate,
               ROOT/'experiments/round51/soft_orders.json')
    result['source_sha256'] = {str(path.relative_to(ROOT)): sha256(path.read_bytes()).hexdigest() for path in sources}
    result['elapsed_seconds'] = time.monotonic()-started
    output = args.output/'independent_verification.json' if not args.output.suffix else args.output
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(encode(result), indent=2, sort_keys=True)+'\n')
    print(json.dumps({k: encode(result[k]) for k in ('status', 'record_counts', 'checked_profile_pencils',
                                                    'checked_rational_endpoints', 'elapsed_seconds')}))


if __name__ == '__main__':
    main()
