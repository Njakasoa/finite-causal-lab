"""Reconstruct eight-category marginals and MX72 from SC51 cells only.

Only the small historical sparse rational polynomial container is imported.
Copied locally from the frozen independent round74 review, then extended.
No constructor implementation from round74 or round75 is imported.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from pathlib import Path
import json
from experiments.round62_pure_cube.universal_polynomial import Poly, variable

ROOT = Path(__file__).resolve().parents[2]


def equal(left, right):
    assert not (Poly.cast(left) - right).terms


def dot(left, right):
    return sum((x*y for x, y in zip(left, right)), Poly(0))


def incidence(layer, kind, cell):
    """Count the eight population categories of a three-place cell."""
    categories = []
    if kind == 'cube':
        i, j, k = cell
        categories = [(0, i), (2, j), (4, k)] if layer == 1 else [(2, i), (0, j), (6, k)]
    else:
        n, mark = cell
        repeated, single = (0, 6) if layer == 1 else (2, 4)
        categories = [(repeated, 1)]*n + [(repeated, 0)]*(2-n) + [(single, mark)]
    out = [F(0)]*8
    for offset, mark in categories:
        out[offset+mark] += 1
    assert sum(out) == 3
    return tuple(out)


def category_margins(layer, sign):
    alpha, rho, p, q = [variable(i) for i in range(4)]
    fractions = (alpha, rho, alpha-sign*p, rho+sign*q)
    multiplicities = (4, 2, 2, 1) if layer == 1 else (2, 4, 1, 2)
    return tuple(v for m, f in zip(multiplicities, fractions) for v in (m*(1-f), m*f))


def reduce_rows(matrix, width):
    table = [list(row) for row in matrix]
    pivots = []
    for j in range(width):
        hit = next((i for i in range(len(pivots), len(table)) if table[i][j]), None)
        if hit is None:
            continue
        i = len(pivots)
        table[i], table[hit] = table[hit], table[i]
        divisor = table[i][j]
        table[i] = [v*(1/divisor) for v in table[i]]
        for k in range(len(table)):
            if k != i:
                multiplier = table[k][j]
                table[k] = [x-multiplier*y for x, y in zip(table[k], table[i])]
        pivots.append(j)
    return table, pivots


def affine_masses(layer, cells, sign, anchor):
    columns = [incidence(layer, kind, cell) for kind, cell in cells]
    rhs = category_margins(layer, sign)
    table, pivots = reduce_rows([[c[i] for c in columns] + [Poly.cast(rhs[i])] for i in range(8)], 7)
    assert len(pivots) == 6
    for row in table[6:]:
        equal(row[-1], 0)
    free, = set(range(7))-set(pivots)
    base = [Poly(0)]*7
    direction = [F(0)]*7
    direction[free] = 1
    for i, j in enumerate(pivots):
        base[j] = table[i][-1]
        direction[j] = -table[i][free]
    at = cells.index(anchor)
    assert direction[at]
    direction = tuple(v/direction[at] for v in direction)
    base = tuple(v-direction[j]*base[at] for j, v in enumerate(base))
    equal(base[at], 0)
    assert direction[at] == 1
    for i in range(8):
        equal(dot([c[i] for c in columns], base), rhs[i])
        assert sum(c[i]*d for c, d in zip(columns, direction)) == 0
    return base, direction


@lru_cache(None)
def data():
    sc = json.loads((ROOT/'experiments/round51/soft_orders.json').read_text())
    inv = {r['source_index']: r for r in json.loads((ROOT/'experiments/round64_review/inventory.json').read_text())['supports']}
    return sc, inv


def physical_card(index):
    sc, inv = data()
    cells = tuple((kind, tuple(cell)) for kind, cell in sc['supports'][index]['cells'])
    cube = {cell for kind, cell in cells if kind == 'cube'}
    lines = {cell for kind, cell in cells if kind == 'line'}
    fiber, = [(j, k) for j, k in product((0, 1), repeat=2) if (0, j, k) in cube and (1, j, k) in cube]
    pair, = [(e, l) for e, l in product((0, 1), repeat=2) if (e, l) in lines and (e+1, l) in lines]
    j, k = fiber
    e, l = pair
    normalized = {(eh, lh, 0 if eh == lh else order) for eh, lh, order, _ in inv[index]['contexts_after_t1_second_pair_filter']}
    physical = []
    for eh, lh, order in normalized:
        assert k == 1-lh
        corners = [(2*lh-1)*(j-eh+a*b-e*a-l*b) for a, b in product((0, 1), repeat=2)]
        assert min(corners) >= 0 and max(corners) > 0
        below = max(corners) <= 1 and min(corners) < 1
        above = min(corners) >= 1 and max(corners) > 1
        assert below != above
        actual = -1 if below else 1
        if order in (0, actual):
            physical.append((eh, lh, order))
    context, = physical
    eh, lh, order = context
    other = 2*eh if eh == lh else (1 if order < 0 else 2*lh)
    hard = tuple(('cube', ix) for ix in ((1, 0, 0), (0, 1, 0), (0, 0, 1), (0, 1, 1))) + (
        ('line', (eh, lh)), ('line', (eh+1, lh)), ('line', (other, 1-lh)))
    return {'cells': cells, 'hard': hard, 'fiber': fiber, 'pair': pair, 'context': context}


def raw_from_categories(layer, kind, cell):
    # A=(0,X,y,y+z), S=(0,u,0,w). Sum the category covectors.
    category_rows = ((0,0,0,0,0), (1,0,0,0,0), (0,1,0,0,0), (0,1,1,0,0),
                     (0,0,0,0,0), (0,0,0,1,0), (0,0,0,0,0), (0,0,0,0,1))
    counts = incidence(layer, kind, cell)
    return tuple(sum(counts[i]*category_rows[i][j] for i in range(8)) for j in range(5))


@lru_cache(None)
def reconstruct(index, sign):
    assert sign in (-1, 1)
    card = physical_card(index)
    alpha, rho, p, q, a, b = map(variable, range(6))
    eh, lh, order = card['context']
    j, k = card['fiber']
    e, l = card['pair']
    t = (2*lh-1)*(j-eh+a*b-e*a-l*b)
    y = eh+lh*t-a*b
    V = (Poly(1), y, a, b, t)
    Va, Vb = (tuple(v.derivative(axis) for v in V) for axis in (4,5))
    nh = (eh+a*b, Poly(-1), -b, -a, Poly(lh))
    ns = tuple(map(Poly, (-j,1,e,l,-k)))
    equal(y+e*a+l*b, j+k*t)
    for v in (V, Va, Vb):
        equal(dot(v, nh), 0)
        equal(dot(v, ns), 0)
    assert k-lh in (-1,1)
    S = p+q
    H, Js = 3*S*(2*q-p), 3*S*(2*p-q)
    bases = [affine_masses(1, card['hard'], sign, ('cube',(0,1,1))),
             affine_masses(2, card['cells'], sign, ('line',(e+1,l)))]
    category_rows = ((0,0,0,0,0), (1,0,0,0,0), (0,1,0,0,0), (0,1,1,0,0),
                     (0,0,0,0,0), (0,0,0,1,0), (0,0,0,0,0), (0,0,0,0,1))
    fractions = (alpha, rho, alpha-sign*p, rho+sign*q)
    sizes = (q, p, q, p)
    populations = tuple(v for f, size in zip(fractions, sizes) for v in (size*(1-f), size*f))
    matrix = [[Poly(0) for _ in range(5)] for _ in range(5)]
    def add_outer(row, factor):
        for i in range(5):
            for n in range(5):
                matrix[i][n] += factor*row[i]*row[n]
    for number, (row, pop) in enumerate(zip(category_rows, populations)):
        add_outer(row, 27*S*pop*(2 if number<4 else 1))
    variation = []
    for layer, (cells, (base, direction)), weight in zip((1,2), zip((card['hard'],card['cells']),bases), (H,Js)):
        delta = [Poly(0)]*5
        for (kind, cell), mass, slope in zip(cells, base, direction):
            row = raw_from_categories(layer, kind, cell)
            add_outer(row, -weight*mass)
            scalar = -weight*slope*dot(row,V)
            delta = [v+scalar*c for v,c in zip(delta,row)]
        variation.append(tuple(delta))
    for actual, expected in zip(variation[0], nh):
        equal(actual, H*expected)
    for actual, expected in zip(variation[1], ns):
        equal(actual, -a*Js*expected)
    add_outer((q*alpha,p,p*rho,-q*(alpha-sign*p),-p*(rho+sign*q)), -18)
    add_outer((-2*alpha,Poly(2),2*rho,-(alpha-sign*p),rho+sign*q), -2*S*S)
    r = tuple(dot(row,V) for row in matrix)
    A = dot(V,r)
    charge = (6*q*alpha*(1-alpha)+2*sign*p*q*alpha, -2*sign*p*q,
              6*p*rho*(1-rho)-2*sign*p*q*rho,
              q*(alpha-sign*p)*(3*(1-alpha)+sign*p),
              p*(rho+sign*q)*(3*(1-rho)-sign*q))
    B = dot(charge,V)
    equal(A.derivative(4),2*dot(Va,r))
    equal(A.derivative(5),2*dot(Vb,r))
    Ga = 2*B.derivative(4)*A-B*A.derivative(4)
    Gb = 2*B.derivative(5)*A-B*A.derivative(5)
    residual = tuple(A*c-B*v for c,v in zip(charge,r))
    Nh = (2*lh-1)*(residual[4]+k*residual[1])
    Ns = -(2*lh-1)*(residual[4]+lh*residual[1])
    wanted = (-a*Ga-b*Gb,Poly(0),Ga,Gb,Poly(0))
    for re,hn,sn,target in zip(residual,nh,ns,wanted):
        equal(2*(re-Nh*hn+Ns*sn),target)
    masses = {}
    for layer,cells,(base,direction),den,num in zip((1,2),(card['hard'],card['cells']),bases,(H*B,a*Js*B),(Nh,Ns)):
        for (kind,cell),x,d in zip(cells,base,direction):
            masses[(layer,kind,cell)] = den*x+d*num
    # Multiplication back in category coordinates does not invert Mhat.
    # The denominators H*B and a*Js*B are positive by MX72.2--3 on
    # physical profiles; individual cell masses may vanish.
    for layer, cells, denominator in ((1,card['hard'],H*B),(2,card['cells'],a*Js*B)):
        for category in range(8):
            equal(sum((incidence(layer,*cell)[category]*masses[(layer,*cell)] for cell in cells),Poly(0)),
                  denominator*category_margins(layer,sign)[category])
    if index in (216,217):
        equal(t,a*b);equal(V[1],1)
        upper=6*alpha+3*rho-4-2*sign*p+sign*q
        for cell,bound in ((('cube',(0,1,0)),2*rho),(('cube',(0,0,1)),2*(alpha-sign*p)),(('line',(2,1)),upper)):
            equal(masses[(1,*cell)],H*B*bound-Nh)
    return dict(card=card,bases=bases,A=A,B=B,Ga=Ga,Gb=Gb,Nh=Nh,Ns=Ns,H=H,Js=Js,masses=masses,t=t,
                V=V,matrix=matrix,charge=charge,residual=residual,normal_h=nh,normal_s=ns)


def affine_coefficients(poly):
    assert all(sum(k)<=1 and not any(k[4:]) for k in poly.terms)
    return (poly.terms.get((0,)*6,F(0)),)+tuple(poly.terms.get(tuple(int(i==j) for i in range(6)),F(0)) for j in range(4))


def domain_rows(model,sign):
    # Positive integral categories give the following closed relaxation.
    lp,hp,lq,hq = (2,1,1,2) if sign==1 else (1,2,2,1)
    rows = [(0,0,0,1,0),(0,0,0,0,1),(0,0,0,2,-1),(0,0,0,-1,2),
            (0,1,0,-lp,0),(1,-1,0,-hp,0),(0,0,1,0,-lq),(1,0,-1,0,-hq)]
    # x_i=b_i+d_i theta >=0 iff all zero-slope rows and all lower/upper pairs hold.
    for base,direction in model['bases']:
        for x,d in zip(base,direction):
            if d==0:
                rows.append(affine_coefficients(x))
        for lower,dl in zip(base,direction):
            if dl>0:
                for upper,du in zip(base,direction):
                    if du<0:
                        rows.append(affine_coefficients((-du)*lower+dl*upper))
    normalized=set()
    for row in rows:
        row=tuple(map(F,row))
        divisor=next((abs(v) for v in row if v),None)
        if divisor:
            normalized.add(tuple(v/divisor for v in row))
    return tuple(sorted(normalized))
