"""HO checker: reconstruct full squared costs and fit independent LP duals."""
from copy import deepcopy
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations, permutations, product
from math import comb
from pathlib import Path
import json
import signal
import sys
import time


def require(condition, message):
    if not condition:
        raise ValueError(message)


def add(*items):
    result = {}
    for item in items:
        for exponent, value in item.items():
            result[exponent] = result.get(exponent, F(0))+value
    return {key: value for key, value in result.items() if value}


def scale(poly, coefficient):
    return {key: value*coefficient for key, value in poly.items() if value*coefficient}


def multiply(left, right):
    result = {}
    for exponents, value in left.items():
        for other, coefficient in right.items():
            target = tuple(a+b for a, b in zip(exponents, other))
            result[target] = result.get(target, F(0))+value*coefficient
    return {key: value for key, value in result.items() if value}


def monomial(exponents, coefficient=1):
    return {tuple(exponents): F(coefficient)} if coefficient else {}


def decoded(rows):
    keys = [tuple(row[:3]) for row in rows]
    require(keys == sorted(set(keys)), 'canonical polynomial order')
    require(all(len(row) == 4 and all(isinstance(i, int) and i >= 0 for i in row[:3]) for row in rows),
            'polynomial exponents')
    values = [F(row[3]) for row in rows]
    require(all(values), 'zero polynomial coefficient')
    return dict(zip(keys, values))


def counts(layer, kind, word):
    # Assign categories to the actual three modes, then count. This avoids
    # using the constructor's incidence formula.
    if kind == 'cube':
        I, J, K = word
        states = [I, 2+J, 4+K] if layer == 1 else [I, 2+J, 6+K]
    else:
        n, L = word
        states = [1]*n+[0]*(2-n)+[6+L] if layer == 1 else [3]*n+[2]*(2-n)+[4+L]
    return [states.count(category) for category in range(8)]


def eliminate(matrix, right=None):
    matrix = [list(map(F, row)) for row in matrix]
    rhs = deepcopy(right) if right is not None else [{} for _ in matrix]
    row, pivots = 0, []
    for column in range(len(matrix[0])):
        pivot = next((i for i in range(row, len(matrix)) if matrix[i][column]), None)
        if pivot is None:
            continue
        matrix[row], matrix[pivot] = matrix[pivot], matrix[row]
        rhs[row], rhs[pivot] = rhs[pivot], rhs[row]
        factor = matrix[row][column]
        matrix[row] = [value/factor for value in matrix[row]]
        rhs[row] = scale(rhs[row], 1/factor)
        for i in range(len(matrix)):
            if i == row:
                continue
            factor = matrix[i][column]
            if factor:
                matrix[i] = [a-factor*b for a, b in zip(matrix[i], matrix[row])]
                rhs[i] = add(rhs[i], scale(rhs[row], -factor))
        pivots.append(column)
        row += 1
        if row == len(matrix):
            break
    for coefficients, value in zip(matrix[row:], rhs[row:]):
        require(any(coefficients) or not value, 'inconsistent polynomial dual equations')
    solution = [{} for _ in matrix[0]]
    for i, column in enumerate(pivots):
        solution[column] = rhs[i]
    return len(pivots), solution


def raw_potentials():
    zero, one = {}, monomial((0, 0, 0))
    a, b, t = (monomial(key) for key in ((1, 0, 0), (0, 1, 0), (0, 0, 1)))
    y = scale(multiply(a, b), -1)
    return [zero, one, y, add(y, a), zero, b, zero, t]


def positive_on_domain(poly):
    if not poly:
        return False
    # For each power of unbounded t>0, certify its coefficient in a,b by
    # tensor Bernstein on [0,1]^2. All basis polynomials are positive inside.
    for t_degree in set(key[2] for key in poly):
        coefficients = {(i, j): value for (i, j, k), value in poly.items() if k == t_degree}
        da = max(i for i, _ in coefficients)
        db = max(j for _, j in coefficients)
        bernstein = [sum(coefficients.get((p, q), F(0))*F(comb(i, p), comb(da, p))
                         *F(comb(j, q), comb(db, q))
                         for p in range(i+1) for q in range(j+1))
                     for i in range(da+1) for j in range(db+1)]
        if any(value < 0 for value in bernstein) or not any(value > 0 for value in bernstein):
            return False
    return True


def check_duals(document):
    potentials = raw_potentials()
    names = ['hard1000', 'soft_d_zero', 'soft_d_positive']
    require([entry['case'] for entry in document['dual_slacks']] == names, 'dual cases')
    equality_counts, inequalities = [], 0
    for entry, name in zip(document['dual_slacks'], names):
        layer = 1 if name == 'hard1000' else 2
        descriptors = [('cube', list(word)) for word in product((0, 1), repeat=3)]
        descriptors += [('line', list(word)) for word in product(range(3), (0, 1))]
        columns = [counts(layer, kind, word) for kind, word in descriptors]
        costs = []
        for column in columns:
            total = add(*(scale(potential, number) for potential, number in zip(potentials, column)))
            costs.append(multiply(total, total))
        if name == 'hard1000':
            active = {('cube', word) for word in ((1, 0, 0), (0, 1, 0), (0, 0, 1), (0, 1, 1))}
            active |= {('line', word) for word in ((0, 0), (1, 0), (0, 1))}
        elif name == 'soft_d_zero':
            active = {('cube', word) for word in ((0, 0, 0), (1, 0, 0), (0, 0, 1))}
            active |= {('line', word) for word in ((0, 0), (1, 0), (0, 1))}
        else:
            active = {('cube', word) for word in ((0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1))}
            active |= {('line', word) for word in ((1, 0), (0, 1))}
        indices = [i for i, (kind, word) in enumerate(descriptors) if (kind, tuple(word)) in active]
        rank, dual = eliminate([columns[i] for i in indices], [costs[i] for i in indices])
        require(rank == 6, 'active dual rank')
        require(len(entry['rows']) == 14, 'dual row count')
        equalities = 0
        for column, cost, (kind, word), archived in zip(columns, costs, descriptors, entry['rows']):
            require(archived['kind'] == kind and archived['indices'] == word, 'dual descriptor')
            slack = add(cost, scale(add(*(scale(potential, number) for potential, number in zip(dual, column))), -1))
            require(slack == scale(decoded(archived['slack']), 2), 'full squared cost vs reduced slack')
            if slack:
                require(positive_on_domain(slack), 'strict full dual slack')
            else:
                equalities += 1
            require((not slack) == ((kind, tuple(word)) in active), 'exact active support')
        equality_counts.append(equalities)
        inequalities += 14
    return dict(full_dual_inequalities=inequalities, equality_columns=equality_counts,
                strictly_positive_slacks=inequalities-sum(equality_counts))


def check_affine_margins(columns):
    # Formal coordinates (1,alpha,rho,alphaS,rhoS,tau,tau_prime).
    def form(c=0, **values):
        names = ('alpha', 'rho', 'alpha_s', 'rho_s', 'tau', 'tau_prime')
        return [F(c)]+[F(values.get(name, 0)) for name in names]
    weights = [
        [form(tau=1), form(2, alpha_s=-2, tau=-1), form(2, rho=-2, tau=-1),
         form(-2, rho=2, alpha_s=2, tau=1), form(1, alpha=-4, rho_s=-1, tau=1),
         form(alpha=4, tau=-1), form(rho_s=1)],
        [form(2, alpha=-2, rho_s=-2, tau_prime=-1), form(alpha=2), form(tau_prime=1),
         form(rho_s=2), form(1, rho=-4, alpha_s=-1, tau_prime=1),
         form(rho=4, tau_prime=-1), form(alpha_s=1)]]
    expected = [
        [form(4, alpha=-4), form(alpha=4), form(2, rho=-2), form(rho=2),
         form(2, alpha_s=-2), form(alpha_s=2), form(1, rho_s=-1), form(rho_s=1)],
        [form(2, alpha=-2), form(alpha=2), form(4, rho=-4), form(rho=4),
         form(1, alpha_s=-1), form(alpha_s=1), form(2, rho_s=-2), form(rho_s=2)]]
    for layer, (table, mass, target) in enumerate(zip(columns, weights, expected)):
        for category in range(8):
            require([sum(column[category]*weight[j] for column, weight in zip(table, mass)) for j in range(7)]
                    == target[category], 'affine margin')
    return dict(affine_margin_identities=16, affine_coefficients=112), weights


def check_incidence(document):
    words = [((1, 0, 0), (0, 1, 0), (0, 0, 1), (0, 1, 1)),
             ((0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1))]
    expected = [[counts(layer, 'cube', word) for word in words[layer-1]]
                +[counts(layer, 'line', word) for word in ((0, 0), (1, 0), (0, 1))]
                for layer in (1, 2)]
    require(document['columns'] == expected, 'incidence columns')
    statistics, affine_weights = check_affine_margins(expected)
    raw = [(0, 0, 0, 0, 0), (1, 0, 0, 0, 0), (0, 1, 0, 0, 0),
           (0, 1, 1, 0, 0), (0, 0, 0, 0, 0), (0, 0, 0, 1, 0),
           (0, 0, 0, 0, 0), (0, 0, 0, 0, 1)]
    ranks, moment_ranks = [], []
    for layer, columns in enumerate(expected):
        rank, _ = eliminate([[column[i] for column in columns] for i in range(8)])
        require(rank == 6, 'incidence rank six')
        direction_index = 5 if layer == 0 else 6
        kernel = [weight[direction_index] for weight in affine_weights[layer]]
        require(list(map(F, document['kernels'][layer])) == kernel, 'primitive parameter direction')
        moment = [[F(0)]*5 for _ in range(5)]
        for column, coefficient in zip(columns, kernel):
            row = [sum(column[i]*raw[i][j] for i in range(8)) for j in range(5)]
            for i, j in product(range(5), repeat=2):
                moment[i][j] += coefficient*row[i]*row[j]
        require(moment == [list(map(F, row)) for row in document['raw_moments'][layer]], 'raw moment')
        expected_moment = [[F(0)]*5 for _ in range(5)]
        if layer == 0:
            for i, j in ((0, 1), (1, 0), (2, 3), (3, 2)):
                expected_moment[i][j] = 1
        else:
            expected_moment[1][2] = expected_moment[2][1] = -1
        require(moment == expected_moment, 'universal variation quadratic')
        moment_rank, _ = eliminate(moment)
        require(moment_rank == (4 if layer == 0 else 2), 'variation rank')
        ranks.append(rank)
        moment_ranks.append(moment_rank)
    graph = {node: set() for node in range(12)}
    for column in expected[0]:
        A_categories = [i for i in range(4) for _ in range(column[i])]
        S_category = next(i-4 for i in range(4, 8) if column[i])
        for first, second in set(permutations(A_categories)):
            vertices = (first, 4+second, 8+S_category)
            for a, b in combinations(vertices, 2):
                graph[a].add(b)
                graph[b].add(a)
    visited, pending = set(), [0]
    while pending:
        node = pending.pop()
        if node not in visited:
            visited.add(node)
            pending.extend(graph[node]-visited)
    require(len(visited) == 12, 'layer-one category graph connected')
    statistics.update(incidence_ranks=ranks, variation_ranks=moment_ranks,
                      connected_mode_category_nodes=len(visited), quadratic_moment_coefficients=50)
    return statistics


def uni_add(a, b, sign=1):
    out = [F(0)]*max(len(a), len(b))
    for i, value in enumerate(a): out[i] += value
    for i, value in enumerate(b): out[i] += sign*value
    while len(out) > 1 and not out[-1]: out.pop()
    return out


def uni_mul(a, b):
    out = [F(0)]*(len(a)+len(b)-1)
    for i, value in enumerate(a):
        for j, other in enumerate(b): out[i+j] += value*other
    while len(out) > 1 and not out[-1]: out.pop()
    return out


def order(poly):
    return next((i for i, value in enumerate(poly) if value), None)


def ratio_limit(numerator, denominator):
    p, q = order(numerator), order(denominator)
    require(q is not None, 'nonzero rational denominator')
    if p is None or p > q:
        return '0'
    if p < q:
        return '+infinity' if numerator[p]/denominator[q] > 0 else '-infinity'
    return str(numerator[p]/denominator[q])


def uni_diff(poly):
    return [i*poly[i] for i in range(1, len(poly))] or [F(0)]


def check_singular_controls(document):
    controls = document['singular_controls']
    require(len(controls) == 3, 'singular control count')
    for control in controls:
        C, D = control['matrix_constant'], control['matrix_linear']
        require(len(C) == len(D) == 2 and all(len(row) == 2 for row in C+D), 'control shape')
        require(C[0][1] == C[1][0] and D[0][1] == D[1][0], 'symmetric control')
        matrix = [[[F(C[i][j]), F(D[i][j])] for j in range(2)] for i in range(2)]
        det = uni_add(uni_mul(matrix[0][0], matrix[1][1]), uni_mul(matrix[0][1], matrix[1][0]), -1)
        # Positive definiteness for 0<t<=1/2: leading principal minors
        # in t and their shifted Bernstein coefficients after t=v/2.
        for minor in (matrix[0][0], det):
            degree = len(minor)-1
            coefficients = [sum(minor[j]*F(1, 2)**j*F(comb(i, j), comb(degree, j))
                                for j in range(i+1)) for i in range(degree+1)]
            require(all(value >= 0 for value in coefficients) and any(value > 0 for value in coefficients),
                    'abstract control positive definite')
        b = list(map(F, control['linear']))
        adj_b = [uni_add([b[0]*x for x in matrix[1][1]], [b[1]*x for x in matrix[0][1]], -1),
                 uni_add([b[1]*x for x in matrix[0][0]], [b[0]*x for x in matrix[1][0]], -1)]
        numerator = uni_add([b[0]*x for x in adj_b[0]], [b[1]*x for x in adj_b[1]])
        N, E = list(map(F, control['energy_numerator'])), list(map(F, control['energy_denominator']))
        require(uni_mul(numerator, E) == uni_mul(det, N), 'abstract exact inverse energy')
        require(ratio_limit(numerator, det) == control['energy_limit'], 'singular energy limit')
        derivative_numerator = uni_add(uni_mul(uni_diff(numerator), det), uni_mul(numerator, uni_diff(det)), -1)
        require(ratio_limit(derivative_numerator, uni_mul(det, det)) == control['derivative_limit'],
                'singular derivative limit')
        if 'potential_limit' in control:
            require([ratio_limit(value, det) for value in adj_b] == control['potential_limit'], 'potential limit')
        if 'minimum_norm_boundary_solution' in control:
            boundary = list(map(F, control['minimum_norm_boundary_solution']))
            require([sum(C[i][j]*boundary[j] for j in range(2)) for i in range(2)] == b, 'boundary solution')
            require(boundary[1] == 0 and C[1] == [0, 0], 'minimum norm boundary solution')
            require(control['potential_limit'] != control['minimum_norm_boundary_solution'], 'kernel correction visible')
    return dict(abstract_singular_controls=3, singular_boundary_kernel_correction=1,
                new_IG_instances_computed=0)


def no_floats(value):
    if isinstance(value, dict): return all(no_floats(item) for item in value.values())
    if isinstance(value, list): return all(no_floats(item) for item in value)
    return not isinstance(value, float)


def verify(document):
    require(no_floats(document), 'floating number')
    require(document['schema'] == 'finite-causal-lab/outer-hard-universal/v1', 'schema')
    require(document['normalized_variables'] == ['a=z/x', 'b=u/x', 't=w/x'], 'variables')
    require(document['domains'] == ['0<a<1', '0<b<1', 't>0'], 'domain')
    require(document['scope'] == 'Only strict hard1000, mu1<=1, nu>0,w>0 with feasible P2.', 'scope')
    result = {}
    for statistics in (check_incidence(document), check_duals(document), check_singular_controls(document)):
        result.update(statistics)
    return result


def mutations(original):
    tests = []
    def mutation(name, path, value):
        changed = deepcopy(original)
        target = changed
        for key in path[:-1]: target = target[key]
        target[path[-1]] = value
        tests.append((name, changed))
    for layer, row, category in ((0, 0, 0), (0, 6, 7), (1, 1, 1), (1, 5, 3)):
        mutation(f'incidence_{layer}_{row}', ['columns', layer, row, category], original['columns'][layer][row][category]+1)
    for layer in range(2):
        mutation(f'kernel_{layer}', ['kernels', layer, 0], original['kernels'][layer][0]+1)
        mutation(f'moment_{layer}', ['raw_moments', layer, 1, 2], '7')
    for case, row in ((0, 0), (0, 7), (1, 2), (1, 13), (2, 3), (2, 12)):
        value = deepcopy(original['dual_slacks'][case]['rows'][row]['slack'])
        if value: value[0][3] = str(F(value[0][3])+1)
        else: value = [[0, 0, 0, '1']]
        mutation(f'slack_{case}_{row}', ['dual_slacks', case, 'rows', row, 'slack'], value)
    for case in range(3):
        mutation(f'boundary_{case}', ['singular_controls', case, 'energy_limit'], '999')
    mutation('wrong_domain', ['domains', 0], 'a>1')
    mutation('wrong_scope', ['scope'], 'all IG profiles')
    mutation('floating', ['raw_moments', 0, 0, 0], 0.0)
    labels = []
    for name, changed in tests:
        try:
            verify(changed)
        except (ValueError, IndexError, KeyError, TypeError, ZeroDivisionError):
            labels.append(name)
        else:
            raise ValueError('mutation accepted: '+name)
    require(len(labels) == 20, 'mutation total')
    return labels


if __name__ == '__main__':
    signal.alarm(580)
    start = time.monotonic()
    source = Path(sys.argv[1])
    document = json.loads(source.read_text())
    statistics = verify(document)
    labels = mutations(document)
    result = dict(status='PASS', schema='finite-causal-lab/outer-hard-verification/v1',
                  certificate_sha256=sha256(source.read_bytes()).hexdigest(), statistics=statistics,
                  mutation_count=len(labels), mutation_labels=labels,
                  limits=['no new IG energy instance', 'only the specified HO branch',
                          'singular controls are abstract pencils'])
    if len(sys.argv) > 2:
        Path(sys.argv[2]).write_text(json.dumps(result, indent=2, sort_keys=True)+'\n')
    print(json.dumps(result, sort_keys=True))
    print(json.dumps(dict(seconds=time.monotonic()-start)), file=sys.stderr)
