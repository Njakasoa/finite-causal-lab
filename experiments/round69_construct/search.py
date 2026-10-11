"""Bounded exact CP search for stationary pure-line cards114/115, hard10,t>1.

One process, stdlib, alarm540s. No floating solver. All resultant roots in
[1/2,1) are isolated by Sturm, including exceptional zero t slopes.
No bounded absence is a uniform exclusion.
"""
import argparse
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from math import gcd, lcm
from pathlib import Path
import hashlib
import json
import signal
import time

from experiments.round51.exact_rejection import add, scale, mul, der, val, divrem, interval, trim
from experiments.round52_arithmetic.realization import realize
from experiments.round68.model import reconstruct
from experiments.round68.inequalities import sources
from experiments.round62_pure_cube.universal_polynomial import Poly

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def primitive(poly):
    poly = trim(list(map(F, poly)))
    denominator = lcm(*(x.denominator for x in poly))
    ints = [int(x * denominator) for x in poly]
    divisor = gcd(*ints)
    return trim([F(x // divisor) for x in ints]) if divisor else [F(0)]


def pgcd(left, right):
    left, right = trim(left), trim(right)
    while any(right):
        left, right = right, primitive(divrem(left, right)[1])
    return scale(left, 1 / left[-1]) if any(left) else [F(0)]


@lru_cache(None)
def sturm(poly):
    answer = [list(poly), primitive(der(poly))]
    if not any(answer[-1]):
        return tuple(tuple(p) for p in answer[:1])
    while True:
        remainder = primitive(scale(divrem(answer[-2], answer[-1])[1], -1))
        if not any(remainder):
            break
        answer.append(remainder)
    return tuple(tuple(p) for p in answer)


def variation(sequence, point):
    signs = [1 if value > 0 else -1 for poly in sequence if (value := val(poly, point))]
    return sum(left != right for left, right in zip(signs, signs[1:]))


def count(poly, low, high):
    seq = sturm(tuple(poly))
    return variation(seq, low) - variation(seq, high)


def isolated_roots(poly):
    """Return all distinct roots in[1/2,1); exact dyadics kept separately."""
    poly = primitive(poly)
    if len(poly) <= 1:
        return []
    poly = primitive(divrem(poly, pgcd(poly, der(poly)))[0])
    exact = []
    for endpoint in (F(1, 2), F(1)):
        if val(poly, endpoint) == 0:
            if endpoint < 1:
                exact.append(endpoint)
            poly = primitive(divrem(poly, [-endpoint, F(1)])[0])
    while len(poly) > 1:
        pending = [(F(1, 2), F(1))]
        found, dyadic = [], None
        while pending:
            low, high = pending.pop()
            number = count(poly, low, high)
            if not number:
                continue
            mid = (low + high) / 2
            if val(poly, mid) == 0:
                dyadic = mid
                break
            if number == 1 and high - low <= F(1, 128):
                found.append(Root(poly, low, high))
            else:
                pending.extend(((low, mid), (mid, high)))
        if dyadic is None:
            return [Root([-x, F(1)], x, x) for x in exact] + sorted(found, key=lambda r: r.low)
        exact.append(dyadic)
        poly = primitive(divrem(poly, [-dyadic, F(1)])[0])
    return [Root([-x, F(1)], x, x) for x in exact]


class Root:
    def __init__(self, polynomial, low, high):
        self.polynomial, self.low, self.high = primitive(polynomial), low, high

    def refine(self):
        if self.low == self.high:
            return
        mid = (self.low + self.high) / 2
        if val(self.polynomial, mid) == 0:
            self.low = self.high = mid
        elif count(self.polynomial, self.low, mid):
            self.high = mid
        else:
            self.low = mid

    def sign(self, poly):
        poly = trim(poly)
        if not any(poly):
            return 0
        if self.low == self.high:
            value = val(poly, self.low)
            return (value > 0) - (value < 0)
        common = pgcd(self.polynomial, poly)
        if len(common) > 1 and count(common, self.low, self.high):
            return 0
        for _ in range(1000):
            low, high = interval(poly, self.low, self.high)
            if low > 0:
                return 1
            if high < 0:
                return -1
            self.refine()
        raise ArithmeticError('Unresolved algebraic sign after1000bisections')

    def record(self):
        return {'polynomial': list(map(str, self.polynomial)), 'isolating_interval': [str(self.low), str(self.high)]}


def fixed(poly, point):
    answer = {}
    powers = [[x ** k for k in range(5)] for x in point]
    for key, value in poly.terms.items():
        coefficient = value
        for i in range(4):
            coefficient *= powers[i][key[i]] if key[i] < 5 else point[i] ** key[i]
        pair = key[4:]
        answer[pair] = answer.get(pair, F(0)) + coefficient
    return {key: value for key, value in answer.items() if value}


def split(poly):
    assert all(t_degree <= 1 for _, t_degree in poly)
    degree = max((a_degree for a_degree, _ in poly), default=0)
    return tuple(trim([poly.get((a, t), F(0)) for a in range(degree + 1)]) for t in (0, 1))


def replace_t(poly, numerator, denominator):
    degree = max((key[1] for key in poly), default=0)
    answer = [F(0)]
    npowers, dpowers = [[F(1)]], [[F(1)]]
    for _ in range(degree):
        npowers.append(mul(npowers[-1], numerator))
        dpowers.append(mul(dpowers[-1], denominator))
    for (a, t), coefficient in poly.items():
        answer = add(answer, [F(0)] * a + scale(mul(npowers[t], dpowers[degree - t]), coefficient))
    return trim(answer)


def margin_feasible(model, point):
    for layer in (1, 2):
        rows = [row for row in model['mass_numerators'] if row['layer'] == layer]
        values = [(row['base'].evaluate(point + (F(0), F(0))), row['coefficient']) for row in rows]
        if any(value < 0 for value, d in values if not d):
            return False
        low = max((-value / d for value, d in values if d > 0), default=None)
        high = min((-value / d for value, d in values if d < 0), default=None)
        if low is None or high is None or low > high:
            return False
    return True


def raw_row(layer, kind, cell):
    if kind == 'cube':
        i, j, k = cell
        return (i, 1, j, k, 0) if layer == 1 else (j, 1, i, 0, k)
    n, mark = cell
    return (n, 0, 0, 0, mark) if layer == 1 else (0, 2, n, mark, 0)


def column(layer, kind, cell):
    if kind == 'cube':
        i, j, k = cell
        return (1, 0, i, j, 0, k) if layer == 1 else (1, 0, j, k, 0, i)
    n, mark = cell
    return (0, 1, n, 0, mark, 0) if layer == 1 else (0, 1, 0, 0, mark, n)


def active_dual_slacks(model, layer):
    cells = [(row['kind'], row['cell']) for row in model['mass_numerators'] if row['layer'] == layer]
    V = model['V']
    def cost(cell):
        value = sum((a * b for a, b in zip(raw_row(layer, *cell), V)), Poly(0))
        return value * value
    for ids in combinations(range(len(cells)), 6):
        table = [[F(x) for x in column(layer, *cells[i])] + [cost(cells[i])] for i in ids]
        valid = True
        for j in range(6):
            pivot = next((i for i in range(j, 6) if table[i][j]), None)
            if pivot is None:
                valid = False
                break
            table[j], table[pivot] = table[pivot], table[j]
            d = table[j][j]
            table[j] = [x * (1 / d) for x in table[j]]
            for i in range(6):
                if i != j:
                    d = table[i][j]
                    table[i] = [x - d * y for x, y in zip(table[i], table[j])]
        if valid:
            dual = [row[-1] for row in table]
            break
    else:
        raise ArithmeticError('No rank-six active dual basis')
    allcells = [('cube', cell) for cell in product((0, 1), repeat=3)] + [('line', cell) for cell in product(range(3), range(2))]
    out = []
    for cell in allcells:
        slack = cost(cell) - sum((a * b for a, b in zip(column(layer, *cell), dual)), Poly(0))
        if cell in cells:
            assert not slack.terms
        out.append((f'dual{layer}:{cell}', slack))
    return out


def main():
    signal.alarm(540)
    started = time.monotonic()
    parser = argparse.ArgumentParser()
    parser.add_argument('--max-size', type=int, default=12)
    parser.add_argument('--max-seconds', type=int, default=480)
    parser.add_argument('--output', type=Path, default=HERE / 'search12.json')
    args = parser.parse_args()
    assert not args.output.exists(), 'Preserve a previous search; choose a new output.'
    contexts = [(114, -1), (114, 1), (115, -1), (115, 1)]
    models = {(index, sign): reconstruct(index, sign, 1, 0, 1) for index, sign in contexts}
    necessary = {}
    for key in contexts:
        names, polys = sources(*key, 1, 0, 1, exact_co=True, a_low_co=True)
        necessary[key] = list(zip(names, polys[2:]))
    counters, candidates, rejections, degeneracies, complete_profiles = Counter(), [], [], [], []
    out = {'status': 'RUNNING_BOUNDED_EXACT_SEARCH', 'parameters': {'size_range': [3, args.max_size], 'context': [1, 0, 1], 'a_interval': ['1/2', '1'], 'a_upper_excluded': True, 't_strict_lower': '1', 'weak_t_upper': '1+a-a^2', 'max_seconds': args.max_seconds}, 'candidates': candidates, 'degeneracies': degeneracies, 'rejections': rejections}
    stopped = False
    def save():
        out.update(counters=dict(counters), completed_profile_cases=complete_profiles, elapsed_seconds=time.monotonic()-started, stopped_at_time_budget=stopped)
        args.output.write_text(json.dumps(out, indent=2, default=str) + '\n')
    for l, r in product(range(3, args.max_size + 1), repeat=2):
        if not (2*l > r and 2*r > l):
            continue
        for a0, b0, sign in product(range(1, l), range(1, r), (-1, 1)):
            populations = (l-a0, a0, r-b0, b0, l-a0+sign, a0-sign, r-b0-sign, b0+sign)
            if min(populations) <= 0:
                continue
            counters['positive_integer_profiles'] += 1
            realization = realize(l, r, a0, b0, sign)
            if realization is None:
                continue
            counters['CP_profiles'] += 1
            profile = [l, r, a0, b0, sign]
            point = (F(a0,l), F(b0,r), F(1,l), F(1,r))
            for index in (114, 115):
                if time.monotonic()-started > args.max_seconds:
                    stopped = True
                    break
                model = models[index, sign]
                counters['CP_profile_cases'] += 1
                if not margin_feasible(model, point):
                    counters[f'marginally_empty_{index}_{sign}'] += 1
                    complete_profiles.append({'profile': profile, 'index': index, 'status': 'marginally_empty'})
                    continue
                counters['marginally_feasible_cases'] += 1
                angular = split(fixed(model['angular'], point)); radial = split(fixed(model['radial'], point))
                resultant = primitive(add(mul(angular[0], radial[1]), scale(mul(angular[1], radial[0]), -1)))
                if not any(resultant):
                    counters['identically_zero_resultants'] += 1
                    degeneracies.append({'profile': profile, 'index': index, 'realization': realization, 'reason': 'identically_zero_resultant', 'angular': angular, 'radial': radial})
                    complete_profiles.append({'profile': profile, 'index': index, 'status': 'degenerate_unresolved'})
                    continue
                roots = isolated_roots(resultant)
                counters['isolated_roots'] += len(roots)
                for root in roots:
                    if root.sign(angular[1]):
                        numerator, denominator = scale(angular[0], -1), angular[1]
                    elif root.sign(radial[1]):
                        numerator, denominator = scale(radial[0], -1), radial[1]
                    elif root.sign(angular[0]) or root.sign(radial[0]):
                        counters['inconsistent_zero_slopes'] += 1
                        continue
                    else:
                        counters['free_t_roots'] += 1
                        degeneracies.append({'profile': profile, 'index': index, 'root': root.record(), 'reason': 'both_equations_vanish_for_any_t'})
                        continue
                    if root.sign(denominator) < 0:
                        numerator, denominator = scale(numerator, -1), scale(denominator, -1)
                    assert root.sign(denominator) > 0
                    assert root.sign(add(mul(angular[0], denominator), mul(angular[1], numerator))) == 0
                    assert root.sign(add(mul(radial[0], denominator), mul(radial[1], numerator))) == 0
                    predicates = [('t>1', add(numerator, scale(denominator, -1)), True),
                        ('weak_exposure', add(mul([F(1), F(1), F(-1)], denominator), scale(numerator, -1)), False)]
                    predicates += [(name, replace_t(fixed(poly, point), numerator, denominator), name == 'R') for name, poly in necessary[index, sign]]
                    passed, failed = [], None
                    for name, poly, strict in predicates:
                        direction = root.sign(poly)
                        passed.append((name, direction))
                        if direction < 0 or (strict and direction == 0):
                            failed = {'constraint': name, 'sign': direction, 'cleared_polynomial': list(map(str, poly))}
                            counters['reject:' + name] += 1
                            break
                    record = {'profile': profile, 'index': index, 'context': [1, 0, 1], 'CP_realization': realization, 'root': root.record(), 'resultant': list(map(str, resultant)), 't_numerator': list(map(str, numerator)), 't_denominator': list(map(str, denominator)), 'checked_signs': passed}
                    if failed:
                        record.update(status='EXACT_STATIONARY_ROOT_REJECTED', rejection=failed)
                        rejections.append(record)
                        continue
                    counters['necessary_stationary_candidates'] += 1
                    dual_failures = []
                    for layer in (1, 2):
                        for name, poly in active_dual_slacks(model, layer):
                            cleared = replace_t(fixed(poly, point), numerator, denominator)
                            direction = root.sign(cleared)
                            if direction < 0:
                                dual_failures.append({'cell': name, 'cleared_polynomial': list(map(str, cleared)), 'sign': direction})
                    record['root'] = root.record()
                    record.update(status='EXACT_CP_STATIONARY_CANDIDATE' if not dual_failures else 'EXACT_CP_STATIONARY_ROOT_DUAL_REJECTED', dual_failures=dual_failures, global_optimality_established=False)
                    candidates.append(record)
                    counters['full_layer_duals_passed' if not dual_failures else 'full_layer_duals_rejected'] += 1
                complete_profiles.append({'profile': profile, 'index': index, 'status': 'all_resultant_roots_classified', 'resultant_degree': len(resultant)-1, 'roots': len(roots)})
            if stopped:
                break
        save()
        if stopped:
            break
    out['status'] = 'BOUNDED_EXACT_CP_STATIONARY_SEARCH_COMPLETE' if not stopped else 'BOUNDED_EXACT_CP_STATIONARY_SEARCH_PARTIAL'
    out['scope'] = 'Only enumerated CP integer profiles and hard10,t>1; bounded absence is not uniform exclusion. Full layer dual feasibility still does not alone certify global saddle.'
    dependencies = ['experiments/round68/model.py','experiments/round68/inequalities.py','experiments/round68_review/full_stationarity.py','experiments/round52_arithmetic/realization.py','experiments/round51/exact_rejection.py']
    out['dependencies_sha256'] = {name: hashlib.sha256((ROOT/name).read_bytes()).hexdigest() for name in dependencies}
    save()
    print(json.dumps({key: out[key] for key in ('status','parameters','counters','elapsed_seconds','stopped_at_time_budget')},default=str),flush=True)


if __name__ == '__main__':
    main()
