"""Independent exact reconstruction of SP51, using only the standard library."""
from argparse import ArgumentParser
from copy import deepcopy
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from pathlib import Path
import json
import signal
import time

HERE = Path(__file__).resolve().parent


def require(condition, message):
    if not condition:
        raise ValueError(message)


def rank(rows):
    a = [list(map(F, row)) for row in rows]
    pivot = 0
    for col in range(len(a[0]) if a else 0):
        k = next((k for k in range(pivot, len(a)) if a[k][col]), None)
        if k is None:
            continue
        a[pivot], a[k] = a[k], a[pivot]
        d = a[pivot][col]
        a[pivot] = [x/d for x in a[pivot]]
        for k in range(pivot+1, len(a)):
            d = a[k][col]
            a[k] = [x-d*y for x, y in zip(a[k], a[pivot])]
        pivot += 1
        if pivot == len(a):
            break
    return pivot


def margin_cube(I, J, K):
    return [1, 0, J, K, 0, I]


def margin_line(n, L):
    return [0, 1, 0, 0, L, n]


def vertices(coeff):
    c, a, b, ab = coeff
    return [c+a*A+b*B+ab*A*B for A, B in product((0, 1), repeat=2)]


def check(document):
    require(document['schema'] == 'finite-causal/single-pair-support-reduction/v1', 'schema')
    expected_ranks = set(product(('1000', '1110'), (0, 1), (0, 1), (0, 1, 2)))
    actual_ranks = set()
    for row in document['rank_cases']:
        m, e, L, n = (row[k] for k in ('motif', 'epsilon_h', 'L_h', 'other_n'))
        require((m,e,L,n) not in actual_ranks, 'duplicate rank case')
        actual_ranks.add((m,e,L,n))
        columns = [margin_cube(int(m[2*K+J]), J, K) for J, K in product((0,1), repeat=2)]
        columns += [margin_line(e,L), margin_line(e+1,L), margin_line(n,1-L)]
        require(rank(columns) == row['rank'] == 6, 'hard support rank')
    require(actual_ranks == expected_ranks, 'rank completeness')
    expected_insertions = {(e,L,n,k) for e,L,n,k in product((0,1),(0,1),(0,1,2),(0,1,2)) if n != k}
    actual_insertions = set()
    for row in document['insertion_directions']:
        e,L,n,k = (row[key] for key in ('epsilon','L','old_n','new_n'))
        require((e,L,n,k) not in actual_insertions, 'duplicate insertion')
        actual_insertions.add((e,L,n,k))
        coefficients = row['coefficients']
        columns = [margin_line(e,L),margin_line(e+1,L),margin_line(n,1-L),margin_line(k,1-L)]
        require(coefficients[-2:] == [-1,1], 'insertion orientation')
        require(all(sum(v*c[j] for v,c in zip(coefficients,columns)) == 0 for j in range(6)), 'insertion margins')
    require(actual_insertions == expected_insertions, 'insertion completeness')
    expected = set(product(('1000','1110'), (0,1), (0,1), (0,1), (0,1), (0,1)))
    seen = set()
    index = {}
    signs = {True: 0, False: 0}
    coefficient_count = 0
    for row in document['collisions']:
        key = tuple(row[k] for k in ('motif','epsilon_h','L_h','J','epsilon','L'))
        require(key not in seen, 'duplicate collision')
        seen.add(key)
        motif,eh,lh,J,e,L = key
        K = row['K']
        require(K == 1-lh, 'ST orientation')
        T = list(map(F, row['t_coefficients']))
        # Independently substitute the event into the original hard equation.
        # Y = J+Kt-bL-ae, so Y-eh-lh*t+ab=0 for1000, and Y-eh-lh*t+a+b-ab=0 for1110.
        base = [F(J-eh),F(-e),F(-L),F(0)]
        hard = [0,0,0,1] if motif == '1000' else [0,1,1,-1]
        require(all(base[i]+(K-lh)*T[i]+hard[i] == 0 for i in range(4)), 'collision hard identity')
        lo,hi = map(F,row['t_open_interval'])
        require(hi-lo == 1, 'unit collision interval')
        lower = T.copy(); lower[0] -= lo
        upper = [-v for v in T]; upper[0] += hi
        for p in (lower,upper):
            coeffs = vertices(p)
            require(min(coeffs) >= 0 and max(coeffs) > 0, 'strict interior Bernstein sign')
            coefficient_count += len(coeffs)
        positive = lo >= 0
        require(positive == row['admissible_t_positive'], 'positive ratio classification')
        require(positive or hi <= 0, 'no unresolved ratio interval')
        signs[positive] += 1
        index[key] = row
    require(seen == expected and signs == {True:32, False:32}, 'collision coverage')
    # The complete formal complement must preserve t, and transform each collision independently.
    for key,row in index.items():
        m,eh,lh,J,e,L = key
        mirror = index[('1110' if m == '1000' else '1000',1-eh,1-lh,1-J,1-e,1-L)]
        require(row['t_coefficients'] == mirror['t_coefficients'], 'complement coefficients')
        require(row['admissible_t_positive'] == mirror['admissible_t_positive'], 'complement sign')
    double_seen = set()
    for row in document['double_collisions']:
        key = tuple(row[k] for k in ('motif','epsilon_h','L_h','J'))
        require(key not in double_seen, 'duplicate double collision')
        double_seen.add(key)
        m,eh,lh,J = key
        projections = []
        for e,L in ((1,0),(0,1)):
            source = index[m,eh,lh,J,e,L]
            require(source['admissible_t_positive'], 'positive double collision')
            c,a,b,ab = source['t_coefficients']
            projections.append([c,a+b,ab])
        require(projections[0] == projections[1] == row['t_on_a_equals_b'], 'double collision projection')
        require(row['K'] == 1-lh, 'double orientation')
    expected_doubles = {(m,eh,lh,J) for m,eh,lh,J in product(('1000','1110'),(0,1),(0,1),(0,1))
                        if all(index[m,eh,lh,J,e,L]['admissible_t_positive'] for e,L in ((1,0),(0,1)))}
    require(double_seen == expected_doubles and len(double_seen) == 8, 'double completeness')
    return dict(rank_cases=len(actual_ranks), insertion_directions=len(actual_insertions),
                collision_identities=len(seen), positive_collisions=signs[True], negative_collisions=signs[False],
                bernstein_coefficients=coefficient_count, double_collisions=len(double_seen), complement_identities=len(index))


if __name__ == '__main__':
    signal.alarm(540)
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=HERE/'verification.json',
                        help='write the verification report here without changing the certificate')
    args = parser.parse_args()
    start = time.monotonic()
    certificate = HERE/'certificate.json'
    data = json.loads(certificate.read_text())
    out = check(data)
    mutations = [
        ('missing rank case', lambda d: d['rank_cases'].pop()),
        ('wrong rank', lambda d: d['rank_cases'][0].__setitem__('rank',5)),
        ('missing insertion', lambda d: d['insertion_directions'].pop()),
        ('wrong insertion', lambda d: d['insertion_directions'][0]['coefficients'].__setitem__(0,99)),
        ('wrong mixed orientation', lambda d: d['collisions'][0].__setitem__('K',0)),
        ('wrong polynomial', lambda d: d['collisions'][0]['t_coefficients'].__setitem__(3,99)),
        ('wrong interval', lambda d: d['collisions'][0]['t_open_interval'].__setitem__(0,99)),
        ('wrong positivity', lambda d: d['collisions'][0].__setitem__('admissible_t_positive',not d['collisions'][0]['admissible_t_positive'])),
        ('missing double collision', lambda d: d['double_collisions'].pop()),
        ('wrong double projection', lambda d: d['double_collisions'][0]['t_on_a_equals_b'].__setitem__(0,99)),
    ]
    rejected = []
    for label,modify in mutations:
        bad = deepcopy(data)
        modify(bad)
        try:
            check(bad)
        except (ValueError,KeyError,IndexError):
            rejected.append(label)
        else:
            raise ValueError('accepted mutation: '+label)
    out.update(status='PASS', scope=data['scope'], mutations_rejected=rejected,
               certificate_sha256=sha256(certificate.read_bytes()).hexdigest(), elapsed_seconds=time.monotonic()-start)
    args.output.write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))
