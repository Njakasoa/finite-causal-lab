"""Independent exhaustive circuit and rational-projection checker for SC51."""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from copy import deepcopy
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations, product
from math import gcd, lcm
from pathlib import Path
import json
import signal
import time

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent/'round51/soft_orders.json'


def require(ok,message):
    if not ok: raise ValueError(message)


def nullspace(matrix):
    a = [list(map(F,row)) for row in matrix]
    width = len(a[0]); pivot = 0; pivots = []
    for j in range(width):
        k = next((k for k in range(pivot,len(a)) if a[k][j]),None)
        if k is None: continue
        a[pivot],a[k] = a[k],a[pivot]
        d = a[pivot][j]; a[pivot] = [x/d for x in a[pivot]]
        for k in range(len(a)):
            if k != pivot:
                d = a[k][j]; a[k] = [x-d*y for x,y in zip(a[k],a[pivot])]
        pivots.append(j); pivot += 1
        if pivot == len(a): break
    result = []
    for j in range(width):
        if j not in pivots:
            v = [F(int(i == j)) for i in range(width)]
            for k,col in enumerate(pivots): v[col] = -a[k][j]
            result.append(v)
    return width-len(result),result


def rank(matrix):
    return nullspace(matrix)[0] if matrix else 0


def primitive(v):
    v = list(map(F,v)); m = lcm(*(x.denominator for x in v)); w = [int(x*m) for x in v]
    d = gcd(*w); w = [x//d for x in w]
    return tuple(-x for x in w) if next(x for x in w if x) < 0 else tuple(w)


def margin(c):
    kind,ix = c
    if kind == 'cube':
        I,J,K = ix; return [1,0,J,K,0,I]
    n,L = ix; return [0,1,0,0,L,n]


def costs(c):
    kind,ix = c
    if kind == 'cube':
        I,J,K = ix; return [I*J,I*K,J*K,0,0,0]
    n,L = ix; return [0,0,0,int(n == 2),n,n*L]


def all_circuits(cells):
    columns = [margin(c) for c in cells]; result = []
    for size in range(2,min(7,len(cells))+1):
        for indices in combinations(range(len(cells)),size):
            if any(set(support) <= set(indices) for support,v in result): continue
            matrix = [[columns[k][j] for k in indices] for j in range(6)]
            r,basis = nullspace(matrix)
            if r < size:
                require(len(basis) == 1 and all(basis[0]),'minimal dependence')
                full = [F(0)]*len(cells)
                for k,v in zip(indices,basis[0]): full[k] = v
                result.append((indices,primitive(full)))
    return [v for support,v in result]


def reconstruct_contexts(source):
    contexts = defaultdict(set)
    for case in source['orders']:
        key = tuple(case[k] for k in ('epsilon_h','L_h','t_order','ab_order'))
        for blocks in case['weak_orders']:
            positions = {tuple(e):i for i,b in enumerate(blocks) for e in b}
            for phase in range(-1,2*len(blocks)):
                for triangle in ({(0,0),(1,0),(0,1)},{(1,0),(0,1),(1,1)}):
                    selected = []
                    for J,K in sorted(triangle):
                        threshold = 2*positions['c',J,K]
                        for I in ((0,1) if phase == threshold else (int(phase > threshold),)):
                            selected.append(('cube',(I,J,K)))
                    for L in (0,1):
                        low,high = (2*positions['l',e,L] for e in (0,1))
                        ns = (0,) if phase < low else (0,1) if phase == low else (1,) if phase < high else (1,2) if phase == high else (2,)
                        selected.extend(('line',(n,L)) for n in ns)
                    if len(selected) >= 7: contexts[tuple(sorted(selected))].add(key)
    return contexts


def quadratic(q,v):
    x,y,z,u,w = v
    return q[0]*x*z+q[1]*z*w+q[2]*x*w+q[3]*z*z+q[4]*y*z+q[5]*z*u


def check(document):
    source = json.loads(SOURCE.read_text())
    require(document['schema'] == 'finite-causal/soft-circuit-classification/v1','schema')
    require(document['source_sha256'] == sha256(SOURCE.read_bytes()).hexdigest(),'source hash')
    contexts = reconstruct_contexts(source)
    selected = {i for i,r in enumerate(source['supports']) if len(r['cells']) >= 7}
    seen = set(); counts = Counter(); sizes = Counter(); families = Counter(); signatures = set(); polar_checks = 0; excluded = 0
    for row in document['supports']:
        i = row['source_index']; require(i not in seen,'duplicate support'); seen.add(i)
        original = source['supports'][i]
        cells = tuple((kind,tuple(ix)) for kind,ix in row['cells'])
        require(cells == tuple((kind,tuple(ix)) for kind,ix in original['cells']),'source cells')
        require(len(cells) in (7,8),'selected sizes')
        M = [[margin(c)[j] for c in cells] for j in range(6)]
        r,kernel = nullspace(M)
        require(r == row['rank'] == 6 and len(kernel) == row['kernel_dimension'] == len(cells)-6,'rank and kernel')
        exhaustive = set(all_circuits(cells))
        actual = {tuple(c['coefficients']) for c in row['circuits']}
        require(len(actual) == len(row['circuits']) and exhaustive == actual,'all minimal circuits')
        require(rank(list(actual)) == len(kernel),'circuits span kernel')
        old_kernel = [[F(v) for v in w] for w in original['kernel']]
        require(rank(old_kernel+list(actual)) == len(kernel),'SC51 affine freedom matches')
        cube = {ix for kind,ix in cells if kind == 'cube'}; line = {ix for kind,ix in cells if kind == 'line'}
        fibers = {(J,K) for J,K in product((0,1),repeat=2) if (0,J,K) in cube and (1,J,K) in cube}
        pairs = {(e,L) for e,L in product((0,1),repeat=2) if (e,L) in line and (e+1,L) in line}
        require(fibers == {tuple(v) for v in row['complete_fibers']},'complete fibers')
        require(pairs == {tuple(v) for v in row['line_pairs']},'line pairs')
        require(not(len(fibers) >= 2 and pairs),'SP51 excludes two fibers with a pair')
        restrictions = row['rational_restrictions']; rr,W = nullspace(restrictions)
        require(rr == len(kernel),'number of independent rational restrictions')
        linears = []
        for c in row['circuits']:
            coefficients = c['coefficients']; require(primitive(coefficients) == tuple(coefficients),'primitive direction')
            used = [cells[k] for k,v in enumerate(coefficients) if v]
            require(len(used) == 4,'four-column minimal circuit')
            family = 'cube' if all(k == 'cube' for k,ix in used) else 'line' if all(k == 'line' for k,ix in used) else 'mixed'
            require(family == c['family'],'circuit family'); families[family] += 1
            q = [sum(v*costs(cell)[j] for v,cell in zip(coefficients,cells)) for j in range(6)]
            require(q == c['quadratic'] and q[2] == 0,'quadratic variation and factor z')
            linear = [q[0],q[4],q[3],q[5],q[1]]
            require(linear == c['linear_after_dividing_z'],'linear restriction')
            linears.append(linear); signatures.add(primitive(linear))
            for j,A in enumerate(W):
                for B in W[j:]:
                    require(quadratic(q,[a+b for a,b in zip(A,B)])-quadratic(q,A)-quadratic(q,B) == 0,'projected polarization vanishes')
                    polar_checks += 1
        require(rank(restrictions+linears) == rr,'restriction span equals moment span')
        cs = contexts[cells]
        require(cs == {tuple(v) for v in row['source_contexts']},'source context completeness')
        remaining = {c for c in cs if not(c[2] == 0 and c[:2] in ((1,0),(0,1)))}
        require(remaining == {tuple(v) for v in row['one_hard_pair_contexts']},'SP51 hard pair filter')
        require(row['excluded_from_one_hard_pair'] == (not remaining),'excluded contexts'); excluded += not remaining
        if pairs and fibers:
            require(all(K == 1-c[1] for c in cs for J,K in fibers),'mixed orientation')
            require(all(c[2] != 0 for c in remaining),'mixed t != 1 in one-hard-pair contexts')
        if len(pairs) == 2: require(all(c[3] == 0 for c in cs),'pure line requires u=z')
        if len(fibers) == 2: require(all(c[2] == 0 for c in cs),'pure cube requires t=1')
        expected_family = 'mixed_and_line' if len(cells) == 8 else next(iter({c['family'] for c in row['circuits']}))
        require(row['family'] == expected_family,'support family')
        counts[expected_family] += 1; sizes[len(cells)] += 1
    require(seen == selected and len(seen) == 64,'support completeness')
    require(counts == {'mixed':42,'line':9,'cube':6,'mixed_and_line':7},'family counts')
    require(families == {'mixed':56,'line':16,'cube':6} and excluded == 2,'circuit counts and exclusions')
    require(len(signatures) == 14,'distinct rational restrictions')
    return dict(supports=len(seen),support_sizes=dict(sizes),support_families=dict(counts),minimal_circuits=sum(families.values()),
                circuit_families=dict(families),distinct_rational_restrictions=len(signatures),
                projected_polarizations=polar_checks,excluded_from_one_hard_pair=excluded,
                remaining_combinatorial_supports=len(seen)-excluded)


if __name__ == '__main__':
    signal.alarm(540); parser = ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,default=HERE/'verification.json'); args = parser.parse_args()
    start = time.monotonic(); p = HERE/'certificate.json'; data = json.loads(p.read_text()); out = check(data)
    mutations = [('omitted support',lambda d:d['supports'].pop()),
                 ('wrong circuit',lambda d:d['supports'][0]['circuits'][0]['coefficients'].__setitem__(0,99)),
                 ('omitted circuit',lambda d:d['supports'][0]['circuits'].pop()),
                 ('wrong factor',lambda d:d['supports'][0]['circuits'][0]['linear_after_dividing_z'].__setitem__(0,99)),
                 ('wrong rational restriction',lambda d:d['supports'][0]['rational_restrictions'][0].__setitem__(0,99)),
                 ('wrong context',lambda d:d['supports'][0]['source_contexts'][0].__setitem__(1,99)),
                 ('wrong exclusion',lambda d:d['supports'][0].__setitem__('excluded_from_one_hard_pair',not d['supports'][0]['excluded_from_one_hard_pair']))]
    rejected = []
    for label,mutate in mutations:
        bad = deepcopy(data); mutate(bad)
        try: check(bad)
        except (ValueError,IndexError,KeyError,ZeroDivisionError): rejected.append(label)
        else: raise ValueError('accepted mutation '+label)
    out.update(status='PASS',scope=data['scope'],mutations_rejected=rejected,certificate_sha256=sha256(p.read_bytes()).hexdigest(),elapsed_seconds=time.monotonic()-start)
    args.output.write_text(json.dumps(out,indent=2)+'\n'); print(json.dumps(out,indent=2))
