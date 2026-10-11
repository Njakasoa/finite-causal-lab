"""Exact two-angle mixed circuits and categorical companion supports.

SC51 is read as data. No historical executable or new round72 model is
imported. Coordinates are a=z/X,b=u/X; every polynomial uses that order.
"""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / 'experiments/round51/soft_orders.json'
INVENTORY = ROOT / 'experiments/round64_review/inventory.json'


class Poly:
    def __init__(self, value=0):
        if isinstance(value, Poly):
            self.terms = dict(value.terms)
        elif isinstance(value, dict):
            self.terms = {tuple(k): F(v) for k, v in value.items() if v}
        else:
            self.terms = {(0, 0): F(value)} if value else {}

    def __add__(self, other):
        out = dict(self.terms)
        for ix, value in Poly(other).terms.items():
            out[ix] = out.get(ix, F(0)) + value
        return Poly(out)

    __radd__ = __add__

    def __neg__(self):
        return Poly({ix: -v for ix, v in self.terms.items()})

    def __sub__(self, other):
        return self + -Poly(other)

    def __rsub__(self, other):
        return Poly(other) - self

    def __mul__(self, other):
        out = {}
        for ix, value in self.terms.items():
            for jx, factor in Poly(other).terms.items():
                kx = tuple(i+j for i, j in zip(ix, jx))
                out[kx] = out.get(kx, F(0)) + value*factor
        return Poly(out)

    __rmul__ = __mul__

    def __pow__(self, power):
        assert isinstance(power, int) and power >= 0
        out = Poly(1)
        for unused in range(power):
            out *= self
        return out

    def compose(self, a, b):
        return sum((value*a**i*b**j for (i,j),value in self.terms.items()), Poly())

    def encode(self):
        return [[list(ix), str(value)] for ix, value in sorted(self.terms.items())]

    def __eq__(self, other):
        return self.terms == Poly(other).terms


a = Poly({(1, 0): 1})
b = Poly({(0, 1): 1})


def catalogue():
    source = json.loads(SOURCE.read_text())['supports']
    inventory = json.loads(INVENTORY.read_text())['supports']
    out = []
    for item in inventory:
        if item['family'] != 'mixed':
            continue
        index = item['source_index']
        cells = [(kind, tuple(ix)) for kind, ix in source[index]['cells']]
        cubes = {ix for kind, ix in cells if kind == 'cube'}
        lines = {ix for kind, ix in cells if kind == 'line'}
        fibers = [(j,k) for j,k in product((0,1), repeat=2)
                  if (0,j,k) in cubes and (1,j,k) in cubes]
        pairs = [(e,L) for e,L in product((0,1), repeat=2)
                 if (e,L) in lines and (e+1,L) in lines]
        (J,K), = fibers
        (e,L), = pairs
        raw = item['contexts_after_t1_second_pair_filter']
        normalized = sorted({(eh,lh,0 if eh == lh else order)
                             for eh,lh,order,ab_order in raw})
        assert all(K == 1-lh for eh,lh,order in normalized)
        out.append(dict(index=index,cells=cells,J=J,K=K,e=e,L=L,
                        raw_contexts=raw,contexts=normalized))
    assert len(out) == 42
    return out


def reconstruct(item, context):
    eh,lh,order = context
    J,K,e,L = (item[k] for k in ('J','K','e','L'))
    t = (2*lh-1)*(J-eh+a*b-e*a-L*b)
    y = eh+lh*t-a*b
    assert y+e*a+L*b == J+K*t
    other = 2*eh if eh == lh else (1 if order < 0 else 2*lh)
    hard = [('cube', ix) for ix in ((1,0,0),(0,1,0),(0,0,1),(0,1,1))]
    hard += [('line',(eh,lh)),('line',(eh+1,lh)),('line',(other,1-lh))]
    price = J+K*t
    exposure = []
    for kind,ix in item['cells']:
        if kind == 'cube':
            i,j,k = ix
            value = j+k*t
            exposure.append(value-price if i == 0 else price-value)
        else:
            n,mark = ix
            if n:
                exposure.append(price-y-(n-1)*a-mark*b)
            if n < 2:
                exposure.append(y+n*a+mark*b-price)
    return dict(item,context=context,hard=hard,t=t,y=y,exposure=exposure)


def angular_order(case):
    """The complete line-exposure condition on the open angle square."""
    e,L = case['e'],case['L']
    other, = [ix for kind,ix in case['cells'] if kind == 'line' and ix[1] != L]
    n,unused = other
    key = (e,L,n)
    return {(1,0,0):'a_le_b',(1,0,1):'b_le_a',
            (0,1,1):'b_le_a',(0,1,2):'a_le_b',
            (1,1,2):'free',(0,0,0):'free'}[key]


def tight_completion(case):
    """Cost-minus-dual slacks, normalized by X**2.

    A fibre fixes the AH mark increment. Three JK corners determine the
    affine plane. Pair and singleton fix the two line intercepts. This
    reconstructs a minorant of the squared-sum transport cost directly.
    """
    y,t = case['y'],case['t']
    J,K = case['J'],case['K']
    delta = J+K*t
    beta = a*a+2*a*(y+delta)
    t_below = case['context'][2] < 0 or case['context'][0] == case['context'][1]
    order = ((0,0),(0,1),(1,0),(1,1)) if t_below else ((0,0),(1,0),(0,1),(1,1))
    position = {jk:i for i,jk in enumerate(order)}
    g = {}
    for j,k in product((0,1),repeat=2):
        mark = int(position[j,k] < position[J,K])
        g[j,k] = (y+j+k*t)**2+mark*2*a*(j+k*t-delta)
    corners = {ix[1:] for kind,ix in case['cells'] if kind == 'cube'}
    assert len(corners) == 3
    missing, = set(product((0,1),repeat=2))-corners
    if missing == (1,1):
        base,price_j,price_k = g[0,0],g[1,0]-g[0,0],g[0,1]-g[0,0]
    else:
        assert missing == (0,0)
        base = g[1,0]+g[0,1]-g[1,1]
        price_j,price_k = g[1,1]-g[0,1],g[1,1]-g[1,0]
    cube = {}
    for i,j,k in product((0,1),repeat=3):
        cube[i,j,k] = (y+i*a+j+k*t)**2-i*beta-base-j*price_j-k*price_k
    line = {}
    for L in (0,1):
        chosen = [ix[0] for kind,ix in case['cells'] if kind == 'line' and ix[1] == L]
        n0 = min(chosen)
        intercept = (2*y+n0*a+L*b)**2-n0*beta
        for n in (0,1,2):
            line[n,L] = (2*y+n*a+L*b)**2-n*beta-intercept
    interaction = g[1,1]-g[1,0]-g[0,1]+g[0,0]
    expected = 2*t if (J,K) in ((0,0),(1,1)) else 2*(t-a*(t if t_below else 1))
    assert interaction == expected
    return dict(beta=beta,cube=cube,line=line,interaction=interaction,missing=missing)


def category_counts(layer,kind,ix):
    """Counts in AL0,AL1,AH0,AH1,SL0,SL1,SH0,SH1."""
    counts = [0]*8
    if kind == 'cube':
        i,j,k = ix
        marks = ((0,i),(2,j),(4,k)) if layer == 1 else ((2,i),(0,j),(6,k))
        for offset,mark in marks:
            counts[offset+mark] += 1
    else:
        n,L = ix
        offset, singleton = (0,6) if layer == 1 else (2,4)
        counts[offset] = 2-n
        counts[offset+1] = n
        counts[singleton+L] = 1
    assert sum(counts) == 3
    return counts


def companions(case,layer,contrast):
    """Return exact possible companion sums by own mark, divided by X.

    Duplicate values retain their occurrence. All conditional masses may
    vanish; positive category marginals make the conditional means exist.
    """
    own = {'AL':0,'AH':2,'SL':4,'SH':6}[contrast]
    potentials = (Poly(),Poly(1),case['y'],case['y']+a,
                  Poly(),b,Poly(),case['t'])
    cells = case['hard'] if layer == 1 else case['cells']
    out = [[],[]]
    for kind,ix in cells:
        counts = category_counts(layer,kind,ix)
        total = sum((count*value for count,value in zip(counts,potentials)),Poly())
        for mark in (0,1):
            if counts[own+mark]:
                out[mark].append(total-potentials[own+mark])
    assert out[0] and out[1]
    return out


def delta_lower_polynomials(case,layer,contrast,bound):
    unmarked,marked = companions(case,layer,contrast)
    return [one-zero-bound for one in marked for zero in unmarked]


CO_CANDIDATES = {
    50: 'AH_half',
    52: 'a_le_b', 53: 'a_le_b',
    74: 'SL_half', 75: 'SL_half',
    76: 'b_le_a', 77: 'b_le_a',
    107: 'SL_half_product', 108: 'SL_half_product',
    163: 'a_le_b', 172: 'SL_half', 173: 'b_le_a',
}
