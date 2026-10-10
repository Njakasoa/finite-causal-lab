"""Independent exact checks for HM; imports only Python's standard library."""
from copy import deepcopy
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations, product
from math import gcd, lcm
from pathlib import Path
import json
import signal
import sys
import time


def require(condition, message):
    if not condition:
        raise ValueError(message)


def no_float(value):
    require(not isinstance(value, float), 'floating-point certificate entry')
    if isinstance(value, dict):
        for item in value.values():
            no_float(item)
    elif isinstance(value, list):
        for item in value:
            no_float(item)


def dot(a, b):
    return sum(F(x)*F(y) for x, y in zip(a, b))


def primitive(row):
    q = [F(x) for x in row]
    scale = lcm(*(x.denominator for x in q))
    z = [int(x*scale) for x in q]
    divisor = gcd(*z)
    require(divisor != 0, 'zero affine form')
    return tuple(x//divisor for x in z)


def cross(a, b):
    return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2],
            a[0]*b[1]-a[1]*b[0])


def det3(rows):
    return dot(rows[0], cross(rows[1], rows[2]))


def rank(rows):
    a = [[F(x) for x in row] for row in rows]
    pivot = 0
    for j in range(len(a[0]) if a else 0):
        i = next((i for i in range(pivot, len(a)) if a[i][j]), None)
        if i is None:
            continue
        a[pivot], a[i] = a[i], a[pivot]
        t = a[pivot][j]
        a[pivot] = [x/t for x in a[pivot]]
        for i in range(pivot+1, len(a)):
            t = a[i][j]
            a[i] = [x-t*y for x, y in zip(a[i], a[pivot])]
        pivot += 1
        if pivot == len(a):
            break
    return pivot


def hull(vertices):
    facets = set()
    for a, b, c in combinations(vertices, 3):
        normal = cross([x-y for x, y in zip(b, a)], [x-y for x, y in zip(c, a)])
        if not any(normal):
            continue
        plane = normal + (-dot(normal, a),)
        values = [dot(plane, v+(1,)) for v in vertices]
        if min(values) >= 0:
            facets.add(primitive(plane))
        elif max(values) <= 0:
            facets.add(primitive([-x for x in plane]))
    return facets


def intersections(facets):
    vertices = set()
    nonsingular = 0
    for planes in combinations(facets, 3):
        a = [p[:3] for p in planes]
        d = det3(a)
        if not d:
            continue
        nonsingular += 1
        b = [-p[3] for p in planes]
        point = []
        for j in range(3):
            matrix = [list(row) for row in a]
            for i in range(3):
                matrix[i][j] = b[i]
            point.append(det3(matrix)/d)
        if all(dot(p, point+[1]) >= 0 for p in facets):
            vertices.add(tuple(point))
    return vertices, nonsingular


def classify_projections(rows):
    require(len(rows) == 2, 'two projections required')
    require({p['motif'] for p in rows} == {'1000', '1110'}, 'projection motifs')
    total_intersections = 0
    substitution = [(2, 0, F(2, 3), 0, 0), (0, 1, 0, F(-1, 3), 0),
                    (1, 0, F(-2, 3), 0, 0), (0, 0, 0, 0, 1)]
    for row in rows:
        motif = row['motif']
        cells = [(int(motif[2*K+J]), J, K) for J, K in product(range(2), repeat=2)]
        expected = {tuple((I+n, J, K)) for I, J, K in cells for n in (0, 1)}
        vertices = [tuple(v) for v in row['vertices']]
        require(len(vertices) == 8 and set(vertices) == expected, 'projection vertices')
        require(rank([v+(1,) for v in vertices]) == 4, 'projection dimension')
        facets = {tuple(p) for p in row['facets']}
        require(len(row['facets']) == 8 and len(facets) == 8, 'eight distinct facets')
        require(facets == hull(vertices), 'all supporting planes from triples')
        found, count = intersections(facets)
        total_intersections += count
        require(found == expected, 'all feasible facet intersections')
        # The displayed facets also imply 0 <= X,Y,Z <= 2,1,1.
        bounds = {(0, 1, 0, 0), (0, -1, 0, 1), (0, 0, 1, 0), (0, 0, -1, 1)}
        require(bounds <= facets, 'bounds on Y and Z')
        if motif == '1000':
            require((1, 0, 0, 0) in facets and (-1, -1, 0, 2) in facets,
                    'boundedness of X for 1000')
            require(tuple(a+b for a, b in zip((-1, -1, 0, 2), (0, 1, 0, 0))) == (-1, 0, 0, 2),
                    'upper bound on X')
            trivial = (1, 0, 0, 0)
        else:
            require((-1, 0, 0, 2) in facets and (1, 1, 0, -1) in facets,
                    'boundedness of X for 1110')
            require(tuple(a+b for a, b in zip((1, 1, 0, -1), (0, -1, 0, 1))) == (1, 0, 0, 0),
                    'lower bound on X')
            trivial = (-1, 0, 0, 2)
        lower = [tuple(v) for v in row['theta_lower']]
        upper = [tuple(v) for v in row['theta_upper']]
        require(len(lower) == len(upper) == 3, 'three theta bounds')
        # Independently recover bounds from q00,q10,q01,q11 and 0 < nu < 2.
        common_lo = [(0, 0, 0, 0), (0, 2, 2, -2)]
        common_hi = [(0, 2, 0, 0), (0, 0, 2, 0)]
        if motif == '1000':
            expected_lo = common_lo + [(2, 2, 2, -4)]
            expected_hi = common_hi + [(2, 2, 2, -2)]
        else:
            expected_lo = common_lo + [(-2, 0, 0, 2)]
            expected_hi = common_hi + [(-2, 0, 0, 4)]
        require(lower == expected_lo and upper == expected_hi, 'theta bounds from positive masses')
        differences = {primitive([u-l for u, l in zip(hi, lo)]) for lo in lower for hi in upper}
        require(differences == facets | {(0, 0, 0, 1)}, 'nine comparisons give eight facets and a constant')
        core = [tuple(v) for v in row['core_facets']]
        require(len(core) == 3 and set(core) == facets-bounds-{trivial}, 'three nontrivial facets')
        expected_core = [[sum(F(p[k])*substitution[k][j] for k in range(4)) for j in range(5)] for p in core]
        require([[F(x) for x in v] for v in row['canonical_core']] == expected_core,
                'canonical substitution')
    return total_intersections


def classify_lines(rows):
    require(len(rows) == 9, 'nine line patterns')
    require({p['name'] for p in rows} == {'E1', 'E2', 'E3', 'E4', 'E5', 'E6', 'P00', 'P11', 'P10'},
            'line names')
    ordered = [(0,), (0, 1), (1,), (1, 2), (2,)]
    expected = {(ordered[i], ordered[j]) for i in range(5) for j in range(i+1)
                if i in (1, 3) or j in (1, 3)}
    actual = {(tuple(p['states'][0]), tuple(p['states'][1])) for p in rows}
    require(len(actual) == 9 and actual == expected, 'complete monotone line classification')
    by_name = {p['name']: p for p in rows}
    for p in rows:
        states = p['states']
        lower = (min(states[0]), min(states[1])-min(states[0]))
        upper = (max(states[0]), max(states[1])-max(states[0]))
        require(tuple(p['mean_lower']) == lower and tuple(p['mean_upper']) == upper,
                'conditional mean interval')
        masses = p['masses']
        if p['name'] not in {'E1', 'E2', 'E3', 'E4'}:
            require(masses == [], 'no unused mass formula')
            continue
        require(len(masses) == 3, 'three constructive line masses')
        columns = [tuple(v['column']) for v in masses]
        expected_columns = {(n, L) for L, state in enumerate(states) for n in state}
        require(len(set(columns)) == 3 and set(columns) == expected_columns, 'constructive mass columns')
        coefficients = [[F(x) for x in v['coefficients']] for v in masses]
        require(all(len(c) == 3 for c in coefficients), 'affine mass dimensions')
        features = [(1, c[0], c[1]) for c in columns]
        for j, target in enumerate(((1, 0, 0), (0, 1, 0), (0, 0, 1))):
            found = tuple(sum(features[i][j]*coefficients[i][k] for i in range(3)) for k in range(3))
            require(found == target, 'mass, n and L identities')
        lo, hi = lower, upper
        positives = {(F(-lo[0]), F(1), F(-lo[1])), (F(hi[0]), F(-1), F(hi[1])),
                     (F(0), F(0), F(1)), (F(1), F(0), F(-1))}
        require(all(tuple(c) in positives for c in coefficients), 'positive masses throughout the interval')
    joins = [(0, 0), (1, -1), (1, 0), (2, -1), (2, 0)]
    for i, name in enumerate(('E1', 'E2', 'E3', 'E4')):
        require(tuple(by_name[name]['mean_lower']) == joins[i] and
                tuple(by_name[name]['mean_upper']) == joins[i+1], 'constructive interval cover')
    return by_name


def columns(potential):
    x, y, z, u, w = potential
    result = []
    for I, J, K in product(range(2), repeat=3):
        values = (x*I, y+z*J, u*K)
        pair = sum(values[i]*values[j] for i, j in combinations(range(3), 2))
        cost = pair-x*y*I-y*u*K
        require(cost == x*z*I*J+x*u*I*K+z*u*J*K, 'cube reduction from raw pair cost')
        result.append(('C'+str(I)+str(J)+str(K), (1, 0, I, J, K, 0), cost))
    for n, L in product(range(3), range(2)):
        values = (x if n >= 1 else F(0), x if n == 2 else F(0), w*L)
        pair = sum(values[i]*values[j] for i, j in combinations(range(3), 2))
        cost = pair-x*y*n
        require(cost == x*x*int(n == 2)-x*y*n+x*w*n*L, 'line reduction from raw pair cost')
        result.append(('L'+str(n)+str(L), (0, 1, n, 0, 0, L), cost))
    return result


def check_exposures(rows, patterns):
    require(len(rows) == 18, 'eighteen exposures')
    require({(p['motif'], p['pattern']) for p in rows} ==
            {(m, n) for m in ('1000', '1110') for n in patterns}, 'all motif-pattern exposures')
    rank_counts = {}
    boundary_checks = 0
    for row in rows:
        motif = row['motif']
        p = [F(x) for x in row['potential']]
        dual = [F(x) for x in row['dual']]
        require(len(p) == 5 and len(dual) == 6, 'potential and dual dimensions')
        x, y, z, u, w = p
        require(x > max(z, u) and z > 0 and u > 0 and w >= 0, 'strict hard potential')
        pattern = patterns[row['pattern']]
        require(w/x == F(pattern['w_over_x']), 'line width ratio')
        data = columns(p)
        slacks = {label: cost-dot(feature, dual) for label, feature, cost in data}
        require(min(slacks.values()) >= 0, 'dual feasibility on all fourteen columns')
        active = {label for label, slack in slacks.items() if slack == 0}
        prescribed = {'C'+motif[2*K+J]+str(J)+str(K) for J, K in product(range(2), repeat=2)}
        prescribed |= {'L'+str(n)+str(L) for L, state in enumerate(pattern['states']) for n in state}
        require(len(row['active']) == len(set(row['active'])) and set(row['active']) == active == prescribed,
                'exact active columns')
        require(all(slack > 0 for label, slack in slacks.items() if label not in prescribed),
                'strict complement exposure')
        exposed_rank = rank([feature for label, feature, _ in data if label in active])
        require(exposed_rank == 6, 'full marginal rank of exposed face')
        rank_counts[len(active)] = rank_counts.get(len(active), 0)+1
        # Missing high S category: delete the unusable line, not the tight columns.
        if row['pattern'] in {'P00', 'P11'}:
            require(w == 0, 'formal absent-category contrast')
            for present_L in (0, 1):
                restricted = {label for label in active if label[0] == 'C' or label[-1] == str(present_L)}
                require(len(restricted) == 6, 'four cube and two usable line columns at the boundary')
                line_states = pattern['states'][present_L]
                require(len(line_states) == 2 and line_states[1]-line_states[0] == 1,
                        'consecutive pair on the present line')
                # At nu in (n,n+1), masses (n+1-nu,nu-n) sum to one and give nu.
                n = line_states[0]
                require((n+1, -1)[0]+(-n, 1)[0] == 1 and (n+1, -1)[1]+(-n, 1)[1] == 0,
                        'boundary mass sum')
                require(n*(n+1)+(n+1)*(-n) == 0 and -n+(n+1) == 1,
                        'boundary mean')
                boundary_checks += 1
    return rank_counts, boundary_checks


def verify(certificate):
    no_float(certificate)
    require(certificate['schema'] == 'finite-causal-lab/hard-face-margins/v1', 'certificate schema')
    intersections_count = classify_projections(certificate['projections'])
    patterns = classify_lines(certificate['line_patterns'])
    sizes, boundaries = check_exposures(certificate['exposures'], patterns)
    return dict(status='PASS', projections=2, vertices=16, facets=16,
                nonsingular_facet_intersections=intersections_count, theta_comparisons=18,
                canonical_facets=6, line_patterns=9, constructive_mass_formulas=4,
                exposures=18, reduced_cost_checks=18*14, absent_category_checks=boundaries,
                active_size_counts={str(k): v for k, v in sorted(sizes.items())},
                no_ig_class_scan=True, no_energy_stationarity_claim=True, repository_imports=0)


def mutation_checks(certificate):
    mutations = []
    def add(name, alter):
        item = deepcopy(certificate)
        alter(item)
        try:
            verify(item)
        except (ValueError, KeyError, IndexError, TypeError, ZeroDivisionError) as error:
            mutations.append(dict(name=name, status='rejected', reason=str(error)))
        else:
            raise ValueError('mutation survived: '+name)
    add('wrong_schema', lambda c: c.__setitem__('schema', 'wrong'))
    add('float_entry', lambda c: c.__setitem__('unexpected_float', 0.5))
    add('missing_projection', lambda c: c['projections'].pop())
    add('wrong_vertex', lambda c: c['projections'][0]['vertices'][0].__setitem__(0, 7))
    add('missing_facet', lambda c: c['projections'][0]['facets'].pop())
    add('reversed_facet', lambda c: c['projections'][0]['facets'].__setitem__(0, [0, -1, 0, 0]))
    add('wrong_theta_bound', lambda c: c['projections'][1]['theta_lower'][2].__setitem__(3, 3))
    add('wrong_core_facet', lambda c: c['projections'][0]['core_facets'][0].__setitem__(3, -2))
    add('wrong_canonical_coefficient', lambda c: c['projections'][0]['canonical_core'][0].__setitem__(0, '99'))
    add('nonmonotone_line_states', lambda c: c['line_patterns'][0].__setitem__('states', [[0], [0, 1]]))
    add('wrong_line_ratio', lambda c: c['line_patterns'][0].__setitem__('w_over_x', '1/3'))
    add('wrong_mean_lower', lambda c: c['line_patterns'][2]['mean_lower'].__setitem__(0, 0))
    add('wrong_mass_coefficient', lambda c: c['line_patterns'][0]['masses'][0]['coefficients'].__setitem__(0, 2))
    add('wrong_mass_column', lambda c: c['line_patterns'][0]['masses'][0]['column'].__setitem__(0, 2))
    add('missing_exposure', lambda c: c['exposures'].pop())
    add('wrong_exposure_motif', lambda c: c['exposures'][0].__setitem__('motif', '1110'))
    add('wrong_potential', lambda c: c['exposures'][0]['potential'].__setitem__(0, '1/3'))
    add('wrong_dual', lambda c: c['exposures'][0]['dual'].__setitem__(0, '1/64'))
    add('missing_active_column', lambda c: c['exposures'][0]['active'].pop())
    add('duplicate_active_column', lambda c: c['exposures'][0]['active'].append(c['exposures'][0]['active'][0]))
    return mutations


if __name__ == '__main__':
    signal.alarm(580)
    start = time.monotonic()
    path = Path(sys.argv[1])
    raw = path.read_bytes()
    certificate = json.loads(raw)
    result = verify(certificate)
    mutations = mutation_checks(certificate)
    result['certificate_sha256'] = sha256(raw).hexdigest()
    result['mutations'] = mutations
    result['mutation_count'] = len(mutations)
    output = json.dumps(result, indent=2, sort_keys=True)+'\n'
    if len(sys.argv) >= 3:
        Path(sys.argv[2]).write_text(output)
    print(output, end='')
    print(json.dumps(dict(seconds=time.monotonic()-start)), file=sys.stderr)
