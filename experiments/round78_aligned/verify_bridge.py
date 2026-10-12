"""Independent exact D6 -> SC51[113] bridge, standard library only.

Historical executable models are not imported. Inputs are the published local
D6 formulas and the frozen SC51/round64 catalogues, read as data. All writes
stay in this directory. This verifies an existing D6 theorem and its new
catalogue identification; it does not establish historical priority.
"""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations, permutations, product
from pathlib import Path
import json
import math
import argparse
import signal
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
PROFILE = (6, 10, 3, 1, 1)
F_POLY = (4221657305331, -158980023885500, -9071355500975,
          14100771603000, 183178800000, -331003800000, 10530000000)
E_POLY = (73821674313221642562491608268800,
          -471818937572760788107900984344576,
          418574427939738130337171260945920,
          -147840623414847073728108325193408,
          24231561261935204053996864502853,
          -1774771675370671945918090770162,
          47397302270585949821003906173)
HARD = (("cube", (1, 0, 0)), ("cube", (0, 1, 0)),
        ("cube", (0, 0, 1)), ("cube", (0, 1, 1)),
        ("line", (1, 0)), ("line", (0, 1)), ("line", (1, 1)))
SOFT = (("cube", (0, 0, 0)), ("cube", (0, 0, 1)),
        ("cube", (0, 1, 0)), ("cube", (1, 0, 0)),
        ("line", (0, 0)), ("line", (0, 1)), ("line", (1, 0)))
MASS_H = ((F(17, 15), 1, 0), (F(1, 5), -1, 0),
          (F(2, 3), -1, 0), (0, 1, 0),
          (F(4, 5), 0, 0), (F(2, 15), 1, 0), (F(1, 15), -1, 0))
MASS_S = ((F(1, 5), 0, 1), (F(2, 5), 0, 0), (1, 0, 0),
          (F(2, 5), 0, -1), (F(2, 3), 0, -1),
          (F(1, 3), 0, 0), (0, 0, 1))
ALL_CELLS = tuple(("cube", ix) for ix in product((0, 1), repeat=3)) + tuple(
    ("line", ix) for ix in product(range(3), range(2)))


def trim(p):
    p = list(map(F, p))
    while len(p) > 1 and not p[-1]:
        p.pop()
    return tuple(p or [F(0)])


def padd(a, b):
    return trim([(a[i] if i < len(a) else 0) +
                 (b[i] if i < len(b) else 0) for i in range(max(len(a), len(b)))])


def pscale(a, scalar):
    return trim([scalar * x for x in a])


def pmul(a, b):
    out = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    return trim(out)


def pdiv(a, b):
    a, b = trim(a), trim(b)
    assert any(b)
    out = [F(0)] * max(1, len(a)-len(b)+1)
    while any(a) and len(a) >= len(b):
        k, c = len(a)-len(b), a[-1]/b[-1]
        out[k] += c
        a = padd(a, (F(0),)*k + pscale(b, -c))
    return trim(out), a


def pgcd(a, b):
    while any(b):
        a, b = b, pdiv(a, b)[1]
    return pscale(a, 1/a[-1])


def peval(a, x):
    out = F(0)
    for v in reversed(a):
        out = out*x + v
    return out


def pderiv(a):
    return trim([i*a[i] for i in range(1, len(a))])


def primitive(a):
    denom = math.lcm(*(x.denominator for x in a))
    nums = [int(x*denom) for x in a]
    gcd = math.gcd(*nums)
    if nums[-1] < 0:
        gcd = -gcd
    return tuple(n//gcd for n in nums)


def determinant(mat):
    n = len(mat)
    out = (F(0),)
    for perm in permutations(range(n)):
        term = (F((-1)**sum(perm[i] > perm[j] for i in range(n) for j in range(i+1, n))),)
        for i, j in enumerate(perm):
            term = pmul(term, mat[i][j])
        out = padd(out, term)
    return out


class Element:
    """A residue in Q[T]/(f); f irreducibility is verified separately."""
    def __init__(self, value=0):
        if isinstance(value, Element):
            self.p = value.p
        else:
            p = value if isinstance(value, (tuple, list)) else [value]
            self.p = pdiv(trim(p), F_POLY)[1]

    def __add__(self, other):
        return Element(padd(self.p, Element(other).p))

    __radd__ = __add__

    def __neg__(self):
        return Element(pscale(self.p, -1))

    def __sub__(self, other):
        return self + -Element(other)

    def __rsub__(self, other):
        return Element(other) + -self

    def __mul__(self, other):
        return Element(pmul(self.p, Element(other).p))

    __rmul__ = __mul__

    def __truediv__(self, other):
        b = Element(other)
        assert b
        aa, bb = trim(F_POLY), b.p
        sa, sb = (F(0),), (F(1),)
        while any(bb):
            q, rem = pdiv(aa, bb)
            aa, bb = bb, rem
            sa, sb = sb, padd(sa, pscale(pmul(q, sb), -1))
        assert len(aa) == 1
        return self * Element(pscale(sa, 1/aa[0]))

    def __rtruediv__(self, other):
        return Element(other)/self

    def __bool__(self):
        return any(self.p)

    def __eq__(self, other):
        return self.p == Element(other).p

    def encode(self):
        return list(map(str, self.p))


def interval(poly, lo, hi):
    a, b = F(0), F(0)
    for x in reversed(poly):
        products = (a*lo, a*hi, b*lo, b*hi)
        a, b = min(products)+x, max(products)+x
    return a, b


def isolator():
    lo, hi = F(2651617505, 10**11), F(2651617507, 10**11)
    seq = [trim(F_POLY), pderiv(F_POLY)]
    while any(seq[-1]):
        rem = pdiv(seq[-2], seq[-1])[1]
        if not any(rem):
            break
        seq.append(pscale(rem, -1))

    def variations(x):
        vals = [peval(p, x) for p in seq]
        signs = [int(v > 0)*2-1 for v in vals if v]
        return sum(a != b for a, b in zip(signs, signs[1:]))

    assert variations(lo)-variations(hi) == 1
    assert peval(F_POLY, lo)*peval(F_POLY, hi) < 0
    for _ in range(90):
        mid = (lo+hi)/2
        if peval(F_POLY, lo)*peval(F_POLY, mid) < 0:
            hi = mid
        else:
            lo = mid
    return lo, hi


def mod_trim(a, prime):
    a = [x % prime for x in a]
    while len(a) > 1 and not a[-1]:
        a.pop()
    return a


def mod_rem(a, b, prime):
    a, b = mod_trim(a, prime), mod_trim(b, prime)
    while any(a) and len(a) >= len(b):
        k, factor = len(a)-len(b), a[-1]*pow(b[-1], -1, prime) % prime
        for i, x in enumerate(b):
            a[k+i] = (a[k+i]-factor*x) % prime
        a = mod_trim(a, prime)
    return a


def mod_product(a, b, prime):
    out = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] = (out[i+j]+x*y) % prime
    return mod_rem(out, list(F_POLY), prime)


def mod_power(a, k, prime):
    out = [1]
    while k:
        if k % 2:
            out = mod_product(out, a, prime)
        a = mod_product(a, a, prime)
        k //= 2
    return out


def check_irreducible():
    prime = 53
    assert F_POLY[-1] % prime
    data = []
    for power in (2, 3, 6):
        residue = mod_power([0, 1], prime**power, prime)
        residue += [0]*max(0, 2-len(residue))
        residue[1] -= 1
        residue = mod_trim(residue, prime)
        if power == 6:
            assert residue == [0]
            data.append(dict(power=power, remainder=residue))
        else:
            aa, bb = mod_trim(list(F_POLY), prime), residue
            while any(bb):
                aa, bb = bb, mod_rem(aa, bb, prime)
            assert len(aa) == 1
            data.append(dict(power=power, gcd_degree=0))
    return dict(prime=prime, checks=data)


def counts(layer, cell):
    kind, ix = cell
    row = [0]*8
    if kind == "cube":
        i, j, k = ix
        cats = (i, 2+j, 4+k) if layer == 1 else (j, 2+i, 6+k)
    else:
        n, mark = ix
        offset, solo = (0, 6) if layer == 1 else (2, 4)
        cats = (offset+1,)*n + (offset,)*(2-n) + (solo+mark,)
    for cat in cats:
        row[cat] += 1
    assert sum(row) == 3
    return row


def physical_projection():
    """General SG.12 projection reconstructed at the D6 profile, five coords."""
    l, r, a, b, s = PROFILE
    pops = (l-a, a, r-b, b, l-a+s, a-s, r-b-s, b+s)
    weights = tuple(2*n if i < 4 else n for i, n in enumerate(pops))
    raw = ((0, 0, 0, 0, 0), (1, 0, 0, 0, 0), (0, 1, 0, 0, 0),
           (0, 1, 1, 0, 0), (0, 0, 0, 0, 0), (0, 0, 0, 1, 0),
           (0, 0, 0, 0, 0), (0, 0, 0, 0, 1))
    rows = [list(map(F, row)) for row in raw]
    for start in (0, 4):
        mean = [sum(pops[i]*rows[i][j] for i in range(start, start+4))/F(l+r)
                for j in range(5)]
        for i in range(start, start+4):
            rows[i] = [rows[i][j]-mean[j] for j in range(5)]
    xi = tuple(F(-r if i % 4 < 2 else l) for i in range(8))
    norm = sum(n*v*v for n, v in zip(weights, xi))
    for j in range(5):
        component = sum(weights[i]*xi[i]*rows[i][j] for i in range(8))/norm
        for i in range(8):
            rows[i][j] -= component*xi[i]
    for j in range(5):
        assert sum(pops[i]*rows[i][j] for i in range(4)) == 0
        assert sum(pops[i]*rows[i][j] for i in range(4, 8)) == 0
        assert sum(weights[i]*xi[i]*rows[i][j] for i in range(8)) == 0
    assert [rows[1][j]-rows[0][j] for j in range(5)] == [1, 0, 0, 0, 0]
    assert [rows[3][j]-rows[2][j] for j in range(5)] == [0, 0, 1, 0, 0]
    assert [rows[5][j]-rows[4][j] for j in range(5)] == [0, 0, 0, 1, 0]
    assert [rows[7][j]-rows[6][j] for j in range(5)] == [0, 0, 0, 0, 1]
    assert [rows[2][j]-rows[0][j]-rows[6][j]+rows[4][j] for j in range(5)] == [0, 1, 0, 0, 0]
    return pops, weights, rows


def rows_with_masses():
    out = []
    for layer, cells, masses, factor in ((1, HARD, MASS_H, F(2, 3)),
                                         (2, SOFT, MASS_S, F(14, 3))):
        for cell, mass in zip(cells, masses):
            out.append((layer, cell, tuple(F(x)*factor for x in mass), counts(layer, cell)))
    return out


def energy_pencils(P, rows):
    """Sum of pair differences; no historical matrix formula is imported."""
    base = [[(F(0),) for _ in range(5)] for _ in range(5)]
    soft = [[F(0) for _ in range(5)] for _ in range(5)]
    for layer, cell, (c, t, phi), cnt in rows:
        cats = tuple(i for i, n in enumerate(cnt) for _ in range(n))
        for aa, bb in combinations(cats, 2):
            diff = [P[aa][j]-P[bb][j] for j in range(5)]
            for i, j in product(range(5), repeat=2):
                base[i][j] = padd(base[i][j], (c*diff[i]*diff[j], t*diff[i]*diff[j]))
                soft[i][j] += phi*diff[i]*diff[j]
    keep = (0, 2, 3, 4)
    assert all(soft[i][j] == 0 for i, j in product(keep, repeat=2))
    return base, soft


def gauss(rows, rhs, field=False):
    zero = Element(0) if field else F(0)
    mat = [[zero+x for x in row]+[zero+y] for row, y in zip(rows, rhs)]
    pivots, k = [], 0
    for j in range(len(rows[0])):
        ix = next((i for i in range(k, len(mat)) if mat[i][j]), None)
        if ix is None:
            continue
        mat[k], mat[ix] = mat[ix], mat[k]
        denom = mat[k][j]
        mat[k] = [x/denom for x in mat[k]]
        for i in range(len(mat)):
            if i != k and mat[i][j]:
                factor = mat[i][j]
                mat[i] = [x-factor*y for x, y in zip(mat[i], mat[k])]
        pivots.append(j)
        k += 1
        if k == len(mat):
            break
    assert all(not row[-1] for row in mat[k:])
    answer = [zero for _ in rows[0]]
    for row, j in zip(mat, pivots):
        answer[j] = row[-1]
    return answer, len(pivots)


def power_rank(value):
    powers = [Element(1)]
    for _ in range(5):
        powers.append(powers[-1]*value)
    matrix = [list(v.p)+(6-len(v.p))*[F(0)] for v in powers]
    _, rank = gauss(matrix, [F(0)]*6)
    return rank


def encode_cells(cells):
    return [[kind, list(ix)] for kind, ix in cells]


def catalogue_bridge():
    source = json.loads((ROOT/"experiments/round51/soft_orders.json").read_text())["supports"]
    inventory = json.loads((ROOT/"experiments/round64_review/inventory.json").read_text())["supports"]
    item = next(row for row in inventory if row["source_index"] == 113)
    assert source[113]["cells"] == encode_cells(SOFT)
    assert item["cells"] == encode_cells(SOFT)
    assert item["family"] == "mixed" and item["rank"] == 6 and item["kernel_dimension"] == 1
    assert item["fibers"] == [[0, 0]] and item["line_pairs"] == [[0, 0]]
    assert item["restrictions_order_x_y_z_u_w"] == [[0, 1, 0, 0, 0]]
    assert [0, 1, -1, -1] in item["contexts_after_t1_second_pair_filter"]
    assert source[113]["kernel"] == [["1", "0", "0", "-1", "-1", "0", "1"]]
    incidence = [counts(2, cell) for cell in SOFT]
    _, rank = gauss(incidence, [F(0)]*7)
    assert rank == 6
    kernel = list(map(F, source[113]["kernel"][0]))
    assert all(sum(k*cnt[i] for k, cnt in zip(kernel, incidence)) == 0 for i in range(8))
    return item


def cp_check():
    l, r, a, b, s = PROFILE
    c = 2*l-r
    assert all((2*c*q-2*r-3*a+s) % (3*l) == 0 and
               (c*q-r-3*b-s) % (3*r) == 0 for q in (7, 97, 142))
    residues = [q for q in range(90) if (2*c*q-2*r-3*a+s) % (3*l) == 0 and
                (c*q-r-3*b-s) % (3*r) == 0]
    assert residues == [7, 52]
    pops, _, _ = physical_projection()
    by_mode = [pops[:4], pops[:4], pops[4:]]
    reports = []
    for seed, increment in ((97, False), (45, True)):
        vertices = []
        for mode, ns in enumerate(by_mode):
            part = []
            for cat, n in enumerate(ns):
                if increment:
                    d1 = 10 if cat < 2 else 3
                    total = 45
                else:
                    d1 = ((2*seed-10)//9 if cat < 2 else (seed-5)//15) + cat % 2
                    total = seed+int(cat >= 2)
                part.extend(((mode, cat, label), d1, total-d1) for label in range(n))
            vertices.append(part)
        observed = Counter()
        edge_count = 0
        for layer in (1, 2):
            totals = [sum(row[layer] for row in part) for part in vertices]
            assert len(set(totals)) == 1
            special = [sum(row[layer] for row in part if (row[0][1] >= 2) == (layer == 1))
                       for part in vertices]
            assert sum(special) == totals[0]
            slots = [mode for mode, n in enumerate(special) for _ in range(n)]
            assignment = []
            for mode, part in enumerate(vertices):
                sp = iter([v for v, low, high in part if (v[1] >= 2) == (layer == 1)
                           for _ in range(low if layer == 1 else high)])
                normal = iter([v for v, low, high in part if (v[1] >= 2) != (layer == 1)
                               for _ in range(low if layer == 1 else high)])
                assignment.append([next(sp) if k == mode else next(normal) for k in slots])
            for k in range(totals[0]):
                edge = [assignment[mode][k] for mode in range(3)]
                assert sum(v[1] >= 2 for v in edge) == layer
                observed.update((layer, v) for v in edge)
                edge_count += 1
        for part in vertices:
            for v, d1, d2 in part:
                assert observed[1, v] == d1 and observed[2, v] == d2
                assert min(d1, d2) >= 0
        reports.append(dict(quotient=seed, is_increment=increment, cells=edge_count,
                            verified_category_labeled_degrees=96))
    period0 = math.lcm(1080//math.gcd(1080, 2), 1800//math.gcd(1800, 14))
    assert period0 == 2700 and period0//45 == 60
    return dict(residue=7, period=45, sufficient_IG_period=period0, subclasses=60,
                tensors=reports)


def check():
    started = time.monotonic()
    item = catalogue_bridge()
    irreducibility = check_irreducible()
    lo, hi = isolator()

    def positive(value):
        value = Element(value)
        aa, bb = interval(value.p, lo, hi)
        assert aa > 0
        return [str(aa), str(bb)]

    pops, weights, projection = physical_projection()
    assert pops == (3, 3, 9, 1, 4, 2, 8, 2)
    fL, fH = F(4, 9), F(2, 15)
    charges = (-fL, 1-fL, -fH, 1-fH)*2
    B = [sum(n*d*row[j] for n, d, row in zip(weights, charges, projection)) for j in range(5)]
    rows = rows_with_masses()
    matrix, variation = energy_pencils(projection, rows)
    keep = (0, 2, 3, 4)
    restricted = [[matrix[i][j] for j in keep] for i in keep]
    metric0 = [[(restricted[i][j][0],) for j in range(4)] for i in range(4)]
    sylvester = [determinant([row[:k] for row in metric0[:k]])[0] for k in range(1, 5)]
    assert all(minor > 0 for minor in sylvester)
    perturbation = [[restricted[i][j][1] if len(restricted[i][j]) > 1 else F(0)
                     for j in range(4)] for i in range(4)]
    assert perturbation == [[0, 0, 0, F(2, 3)], [0, 0, F(-2, 3), 0],
                            [0, F(-2, 3), 0, 0], [F(2, 3), 0, 0, 0]]
    target, metric_rank = gauss([[row[0] for row in rr] for rr in metric0],
                               [B[i] for i in keep])
    assert metric_rank == 4
    det = determinant(restricted)
    nums = []
    for j in range(4):
        replaced = [[(B[keep[i]],) if k == j else restricted[i][k]
                     for k in range(4)] for i in range(4)]
        nums.append(determinant(replaced))
    circuit_num = padd(pmul(nums[1], nums[2]), pscale(pmul(nums[0], nums[3]), -1))
    common = pgcd(circuit_num, det)
    quotient, remainder = pdiv(circuit_num, common)
    assert not any(remainder) and primitive(quotient) == F_POLY
    positive(Element(det))
    saddle_sylvester = [positive(Element(determinant([row[:k] for row in restricted[:k]])))
                        for k in range(1, 5)]
    x, z, u, w = [Element(num)/Element(det) for num in nums]
    v = (x, Element(0), z, u, w)
    theta = Element((0, 1))
    assert z*u == x*w
    tau_den = sum(variation[1][j]*v[j] for j in range(5))
    tau = (B[1]-sum(Element(matrix[1][j])*v[j] for j in range(5)))/tau_den
    full_matrix = [[Element(matrix[i][j])+variation[i][j]*tau for j in range(5)] for i in range(5)]
    assert all(sum(full_matrix[i][j]*v[j] for j in range(5)) == B[i] for i in range(5))
    physical = [sum(row[j]*v[j] for j in range(5)) for row in projection]
    margins = {(layer, i): Element(0) for layer in (1, 2) for i in range(8)}
    stationarity = [Element(0) for _ in range(8)]
    positive_masses = []
    realized = []
    for layer, cell, (c, t, ph), cnt in rows:
        mass = c+t*theta+ph*tau
        positive_masses.append(dict(layer=layer, cell=encode_cells([cell])[0],
                                    mass=mass.encode(), bounds=positive(mass)))
        total = sum(n*p for n, p in zip(cnt, physical))
        for i, n in enumerate(cnt):
            margins[layer, i] += mass*n
            stationarity[i] += mass*n*(3*physical[i]-total)
        realized.append((layer, cell, mass, cnt))
    for layer, i in margins:
        lower = F(2, 9) if i % 4 < 2 else F(1, 15)
        marginal = lower if layer == 1 else 1-lower
        assert margins[layer, i] == weights[i]*marginal
    assert all(stationarity[i] == weights[i]*charges[i] for i in range(8))
    assert sum(mass for layer, cell, mass, cnt in realized if layer == 1) == 2
    assert sum(mass for layer, cell, mass, cnt in realized if layer == 2) == 14
    contrast_bounds = {name: positive(value) for name, value in
                       (("x", x), ("z", z), ("u", u), ("w", w),
                        ("x-z", x-z), ("x-u", x-u), ("x-w", x-w),
                        ("1/2-x", F(1, 2)-x), ("u-z", u-z))}
    # Exactly one hard pair; all other hard and soft cells strictly separate.
    duals, slack_rows, support_keys = {}, [], {}
    for layer in (1, 2):
        active = [row for row in realized if row[0] == layer]
        incidence = [cnt for _, _, _, cnt in active]
        costs = []
        for cnt in incidence:
            total = sum(n*p for n, p in zip(cnt, physical))
            costs.append(total*total)
        dual, rank = gauss(incidence, costs, field=True)
        assert rank == 6
        duals[layer] = dual
        support_keys[layer] = {cell for _, cell, _, _ in active}
        for cell in ALL_CELLS:
            cnt = counts(layer, cell)
            total = sum(n*p for n, p in zip(cnt, physical))
            slack = total*total-sum(n*d for n, d in zip(cnt, dual))
            if cell in support_keys[layer]:
                assert not slack
                bound = ["0", "0"]
            else:
                bound = positive(slack)
            slack_rows.append(dict(layer=layer, cell=encode_cells([cell])[0],
                                   zero=not bool(slack), bounds=bound))
    assert sum(row["zero"] for row in slack_rows) == 14
    # Label connectivity, independent of exact field arithmetic after mass positivity.
    per_mode = (pops[:4], pops[:4], pops[4:])
    vertices = [[(mode, cat, k) for cat, n in enumerate(ns) for k in range(n)]
                for mode, ns in enumerate(per_mode)]
    parent = {v: v for part in vertices for v in part}

    def find(vertex):
        while parent[vertex] != vertex:
            vertex = parent[vertex]
        return vertex

    active_counts = {(layer, tuple(cnt)) for layer, cell, mass, cnt in realized}
    allowed, positive_edges = 0, 0
    for edge in product(*vertices):
        layer = sum(vv[1] >= 2 for vv in edge)
        if layer not in (1, 2):
            continue
        allowed += 1
        cnt = [0]*8
        for mode, cat, label in edge:
            cnt[cat+(4 if mode == 2 else 0)] += 1
        if (layer, tuple(cnt)) not in active_counts:
            continue
        positive_edges += 1
        for aa, bb in zip(edge, edge[1:]):
            ra, rb = find(aa), find(bb)
            parent[ra] = rb
    assert allowed == 2880 and positive_edges == 2136
    assert len({find(vv) for vv in parent}) == 1
    E = sum(n*d*p for n, d, p in zip(weights, charges, physical))
    assert E == sum(B[i]*v[i] for i in range(5))
    assert E == sum(v[i]*full_matrix[i][j]*v[j] for i, j in product(range(5), repeat=2))
    power = Element(1)
    annihilator = Element(0)
    for coefficient in E_POLY:
        annihilator += coefficient*power
        power *= E
    assert not annihilator and power_rank(E) == 6
    assert power_rank(theta) == 6
    target_norm = sum(B[i]*a for i, a in zip(keep, target))
    weighted_distance = target_norm-E
    assert power_rank(weighted_distance) == 6
    weighted_distance_bounds = positive(weighted_distance)
    cp = cp_check()
    # Targeted mutations must be rejected by the exact obligation they corrupt.
    rejected = []
    for name, test in (
        ("catalogue_extra_cell", lambda: encode_cells(SOFT)+[["cube", [1, 1, 1]]] == item["cells"]),
        ("catalogue_wrong_index_161", lambda: item["source_index"] == 161),
        ("wrong_alignment_H1", lambda: v[1]-x+z+u-w == 0),
        ("wrong_CP_quotient_98", lambda: (4*98-28) % 18 == 0 and (2*98-14) % 30 == 0),
        ("shift_one_mass", lambda: margins[1, 1]+F(1, 1000) == weights[1]*F(2, 9)),
        ("shift_energy_polynomial_constant", lambda: annihilator+1 == 0),
        ("drop_declared_equality_at_zero_mass", lambda: len(SOFT[:-1]) == item["columns"]),
    ):
        assert not test(), name
        rejected.append(name)
    result = dict(status="PASS_EXACT_D6_SC51_113_BRIDGE", profile=list(PROFILE),
                  scientific_scope="Existing D6 saddle, now identified with SC51[113]; no new optimality result or priority claim.",
                  schema="finite-causal/round78-aligned-bridge/v1",
                  catalogue_index=113, sign=1, hard_context=[0, 1, -1], angle_order=-1,
                  fully_exposed_hard=encode_cells(HARD), fully_exposed_soft=encode_cells(SOFT),
                  hard_pair=[0, 1], soft_fiber=[0, 0], soft_pair=[0, 0],
                  catalogue_circuit=[0, 1, 0, 0, 0], hard_circuit="xy+zu-xw=0",
                  normalization="actual masses: hard*(2/3), soft*(14/3)",
                  projection=[[str(vv) for vv in row] for row in projection],
                  projected_charge=list(map(str, B)), polynomial=list(F_POLY),
                  derived_polynomial=list(primitive(quotient)),
                  isolating_interval=[str(lo), str(hi)], irreducibility=irreducibility,
                  restricted_determinant=list(map(str, det)),
                  rational_ED_metric=[[str(entry[0]) for entry in row] for row in metric0],
                  metric_sylvester_minors=list(map(str, sylvester)),
                  saddle_sylvester_bounds=saddle_sylvester,
                  rational_ED_target=list(map(str, target)),
                  ED_constraint="det([[x,z],[u,w]])=xw-zu=0",
                  perturbation_quadratic="v'Dv=(4/3)(xw-zu)",
                  theta=theta.encode(), tau=tau.encode(),
                  contrasts=[vv.encode() for vv in v], physical_potential=[vv.encode() for vv in physical],
                  contrast_bounds=contrast_bounds, masses=positive_masses, slacks=slack_rows,
                  dual_prices={str(layer): [d.encode() for d in dual] for layer, dual in duals.items()},
                  energy=E.encode(), energy_polynomial=list(E_POLY), energy_degree=6,
                  ED_target_squared_norm=str(target_norm),
                  ED_squared_distance=weighted_distance.encode(),
                  ED_squared_distance_bounds=weighted_distance_bounds,
                  ED_squared_distance_degree=6,
                  common_saddle_field_degree=6, rational_stationarity_equations=8,
                  layer_category_margins=16, all_declared_equalities=14, strict_other_slacks=14,
                  allowed_labeled_cells=allowed, positive_labeled_cells=positive_edges,
                  labeled_connected_vertices=48, cp=cp, rejected_mutations=rejected,
                  elapsed_seconds=time.monotonic()-started)
    return result


def manifest():
    names = ("proofs/degree_six_integer_gap.md", "proofs/cp_transport_connectivity.md",
             "proofs/rational_pencils_and_quadrics.md", "proofs/canonical_profile_congruences.md",
             "proofs/mixed_full_stationarity_reconstruction.md",
             "experiments/round51/soft_orders.json", "experiments/round64_review/inventory.json",
             "experiments/round64_review/catalogue_alignment.md")
    return {name: sha256((ROOT/name).read_bytes()).hexdigest() for name in names}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=HERE/"verification.json",
                        help="JSON output file or output directory; defaults to the canonical local JSON.")
    args = parser.parse_args()
    signal.signal(signal.SIGALRM, lambda *_: (_ for _ in ()).throw(TimeoutError("540 second experiment limit")))
    signal.alarm(540)
    result = check()
    result["source_sha256"] = manifest()
    output = args.output
    if output.is_dir() or (not output.exists() and not output.suffix):
        output = output/"verification.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, ensure_ascii=False, indent=2)+"\n")
    print(json.dumps({key: result[key] for key in ("status", "catalogue_index", "energy_degree",
                                                 "all_declared_equalities", "strict_other_slacks",
                                                 "positive_labeled_cells", "elapsed_seconds")}, indent=2))
