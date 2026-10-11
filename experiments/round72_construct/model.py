"""Exact two-angle category reconstruction for SC51 mixed seven-column cards.

Variables are alpha,rho,p=1/l,q=1/r,a=z/x,b=u/x.  The circuit and hard
quadric eliminate t=w/x; no u=z or H0/H1 relation is imposed.  Only the
historical six-variable rational polynomial representation is imported.
"""
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
import hashlib
import json

from experiments.round62_pure_cube.universal_polynomial import Poly, variable

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / 'experiments/round51/soft_orders.json'
INVENTORY = ROOT / 'experiments/round64_review/inventory.json'
ALIGNED = frozenset((107, 108, 113, 161, 164, 165))
VARIABLES = ('alpha', 'rho', 'p', 'q', 'a', 'b')


def dot(left, right):
    return sum((x*y for x, y in zip(left, right)), Poly(0))


def same(left, right):
    assert not (left-right).terms


def column(layer, kind, cell):
    if kind == 'cube':
        i,j,k = cell
        return (1,0,i,j,0,k) if layer == 1 else (1,0,j,k,0,i)
    n,mark = cell
    return (0,1,n,0,mark,0) if layer == 1 else (0,1,0,0,mark,n)


def raw_row(layer, kind, cell):
    if kind == 'cube':
        i,j,k = cell
        return (i,1,j,k,0) if layer == 1 else (j,1,i,0,k)
    n,mark = cell
    return (n,0,0,0,mark) if layer == 1 else (0,2,n,mark,0)


def affine_solution(layer, cells, rhs):
    """Local exact RREF with all six margin identities checked explicitly."""
    columns = [column(layer,kind,cell) for kind,cell in cells]
    width = len(cells)
    table = [[F(c[i]) for c in columns]+[F(i==j) for j in range(6)]
             for i in range(6)]
    pivots = []
    for j in range(width):
        pivot = next((i for i in range(len(pivots),6) if table[i][j]),None)
        if pivot is None:
            continue
        i = len(pivots)
        table[i],table[pivot] = table[pivot],table[i]
        divisor = table[i][j]
        table[i] = [x/divisor for x in table[i]]
        for k in range(6):
            if k != i:
                factor = table[k][j]
                table[k] = [x-factor*y for x,y in zip(table[k],table[i])]
        pivots.append(j)
    assert len(pivots)==6 and width==7
    base = [Poly(0) for _ in cells]
    for i,j in enumerate(pivots):
        base[j] = dot(table[i][width:],rhs)
    free, = sorted(set(range(width))-set(pivots))
    direction = [F(0)]*width
    direction[free] = F(1)
    for i,j in enumerate(pivots):
        direction[j] = -table[i][free]
    for i in range(6):
        same(dot([c[i] for c in columns],base),rhs[i])
        assert sum(c[i]*d for c,d in zip(columns,direction))==0
    return tuple(base),tuple(direction)


@lru_cache(None)
def catalogue():
    source = json.loads(SOURCE.read_text())['supports']
    inventory = json.loads(INVENTORY.read_text())['supports']
    out = {}
    for row in inventory:
        if row['family']!='mixed':
            continue
        index = row['source_index']
        cells = tuple((kind,tuple(ix)) for kind,ix in source[index]['cells'])
        cubes = {ix for kind,ix in cells if kind=='cube'}
        lines = {ix for kind,ix in cells if kind=='line'}
        fibers = [(j,k) for j in (0,1) for k in (0,1)
                  if (0,j,k) in cubes and (1,j,k) in cubes]
        pairs = [(e,L) for e in (0,1) for L in (0,1)
                 if (e,L) in lines and (e+1,L) in lines]
        assert len(cells)==7 and len(fibers)==len(pairs)==1
        J,K = fibers[0]
        e,L = pairs[0]
        assert row['fibers']==[[J,K]] and row['line_pairs']==[[e,L]]
        contexts = set()
        for eh,lh,order,ab_order in row['contexts_after_t1_second_pair_filter']:
            assert K==1-lh
            contexts.add((eh,lh,0 if eh==lh else order))
        assert contexts
        out[index] = dict(cells=cells,J=J,K=K,epsilon=e,L=L,
                          contexts=tuple(sorted(contexts)),
                          ab_orders=tuple(sorted(set(x[3] for x in row['contexts_after_t1_second_pair_filter']))))
    assert len(out)==42 and len(set(out)-ALIGNED)==36
    return out


@lru_cache(None)
def physical_catalogue():
    """Separate strict-interior t-order filter; the source catalogue is intact.

    A bilinear polynomial is strictly positive on (0,1)^2 when its four
    Bernstein coefficients (corner values) are nonnegative and not all zero.
    This certifies t>0 and exactly one strict sign of t-1, without a grid.
    """
    a,b = variable(4),variable(5)
    corners = ((F(0),)*4+(x,y) for x in (0,1) for y in (0,1))
    corners = tuple(corners)
    out = {}
    for index,row in catalogue().items():
        context = row['contexts'][0]
        eh,lh,unused = context
        t = (2*lh-1)*(row['J']-eh+a*b-row['epsilon']*a-row['L']*b)
        assert all(k[4]<=1 and k[5]<=1 and not any(k[:4]) for k in t.terms)
        tc = tuple(t.evaluate(point) for point in corners)
        assert min(tc)>=0 and max(tc)>0
        delta = tuple(value-1 for value in tc)
        if min(delta)>=0 and max(delta)>0:order=1
        else:
            assert max(delta)<=0 and min(delta)<0
            order=-1
        contexts = tuple(c for c in row['contexts'] if c[2] in (0,order))
        assert len(contexts)==1
        out[index] = dict(row,contexts=contexts,physical_t_order=order,
                          t_bernstein_corner_coefficients=tc,
                          ordered_gap_bernstein_corner_coefficients=tuple(order*v for v in delta),
                          removed_source_contexts=tuple(c for c in row['contexts'] if c not in contexts))
    assert len(out)==42 and sum(len(r['contexts']) for r in out.values())==42
    return out


def hard_lines(eh,lh,order):
    if eh==lh:
        assert order==0
        other = 2*eh
    else:
        assert order in (-1,1)
        other = 1 if order<0 else (2 if lh else 0)
    return ((eh,lh),(eh+1,lh),(other,1-lh))


def reconstruct(index,sign,eh,lh,order):
    """Return exact Mhat, charge, A, B, Ga/Gb, masses and face tangents.

    Mhat=9*p*q*(p+q)*Mphysical and charge=3*p*q*bphysical.
    The scale relation is x*A=3*(p+q)*B; critical angular equations are
    Ga=Gb=0.  Free masses are retained parametrically; their changes in A
    and B vanish identically on the constrained face, including zero masses.
    """
    row = catalogue()[index]
    assert sign in (-1,1) and (eh,lh,order) in row['contexts']
    alpha,rho,p,q,a,b = map(variable,range(6))
    alpha_s,rho_s,S = alpha-sign*p,rho+sign*q,p+q
    J,K,e,L = (row[k] for k in ('J','K','epsilon','L'))
    assert K==1-lh
    t = (2*lh-1)*(J-eh+a*b-e*a-L*b)
    y = eh+lh*t-a*b
    V = (Poly(1),y,a,b,t)
    Va = tuple(v.derivative(4) for v in V)
    Vb = tuple(v.derivative(5) for v in V)
    same(y+e*a+L*b,J+K*t)
    same(y,eh+lh*t-a*b)
    hard_cells = tuple([('cube',ix) for ix in ((1,0,0),(0,1,0),(0,0,1),(0,1,1))]
                       +[('line',ix) for ix in hard_lines(eh,lh,order)])
    soft_cells = row['cells']
    hbase,hd = affine_solution(1,hard_cells,(Poly(2),Poly(1),4*alpha,2*rho,rho_s,2*alpha_s))
    sbase,sd = affine_solution(2,soft_cells,(Poly(2),Poly(1),2*alpha,2*rho_s,alpha_s,4*rho))
    M = [[Poly(0) for _ in range(5)] for _ in range(5)]
    def outer(vector,scale):
        for i in range(5):
            for j in range(5):
                M[i][j] += scale*vector[i]*vector[j]
    raw = ((0,0,0,0,0),(1,0,0,0,0),(0,1,0,0,0),(0,1,1,0,0),
           (0,0,0,0,0),(0,0,0,1,0),(0,0,0,0,0),(0,0,0,0,1))
    populations = (q*(1-alpha),q*alpha,p*(1-rho),p*rho,
                   q*(1-alpha_s),q*alpha_s,p*(1-rho_s),p*rho_s)
    for i in range(8):
        outer(raw[i],27*S*populations[i]*(2 if i<4 else 1))
    changes = []
    for layer,cells,masses,direction,slope in ((1,hard_cells,hbase,hd,2*q-p),
                                              (2,soft_cells,sbase,sd,2*p-q)):
        D = [[Poly(0) for _ in range(5)] for _ in range(5)]
        for (kind,cell),mass,d in zip(cells,masses,direction):
            vector = raw_row(layer,kind,cell)
            outer(vector,-3*S*slope*mass)
            for i in range(5):
                for j in range(5):
                    D[i][j] += -3*S*slope*d*vector[i]*vector[j]
        change = tuple(dot(r,V) for r in D)
        for tangent in (V,Va,Vb):
            same(dot(tangent,change),Poly(0))
        changes.append(change)
    outer((q*alpha,p,p*rho,-q*alpha_s,-p*rho_s),-18)
    outer((-2*alpha,Poly(2),2*rho,-alpha_s,rho_s),-2*S*S)
    r = tuple(dot(row,V) for row in M)
    A = dot(V,r)
    charge = (6*q*alpha*(1-alpha)+2*sign*p*q*alpha,-2*sign*p*q,
              6*p*rho*(1-rho)-2*sign*p*q*rho,
              q*alpha_s*(3*(1-alpha)+sign*p),p*rho_s*(3*(1-rho)-sign*q))
    B = dot(V,charge)
    same(A.derivative(4),2*dot(Va,r))
    same(A.derivative(5),2*dot(Vb,r))
    Ga = 2*B.derivative(4)*A-B*A.derivative(4)
    Gb = 2*B.derivative(5)*A-B*A.derivative(5)
    return dict(index=index,sign=sign,context=(eh,lh,order),circuit=(J,K,e,L),
                A=A,B=B,Ga=Ga,Gb=Gb,V=V,Va=Va,Vb=Vb,t=t,y=y,M=M,r=r,
                charge=charge,changes=tuple(changes),populations=populations,
                hard_cells=hard_cells,soft_cells=soft_cells,
                hard_base=hbase,soft_base=sbase,hard_direction=hd,soft_direction=sd)


def affine_row(poly):
    assert all(sum(k)<=1 and not any(k[4:]) for k in poly.terms)
    return (poly.terms.get((0,)*6,F(0)),)+tuple(
        poly.terms.get(tuple(int(i==j) for i in range(6)),F(0)) for j in range(4))


def projected_rows(data,sign):
    """Exact projection of both mass intervals and positive integer populations."""
    la,ha,lb,hb = (2,1,1,2) if sign==1 else (1,2,2,1)
    rows = [(0,0,0,1,0),(0,0,0,0,1),(0,0,0,2,-1),(0,0,0,-1,2),
            (0,1,0,-la,0),(1,-1,0,-ha,0),(0,0,1,0,-lb),(1,0,-1,0,-hb)]
    for base,direction in ((data['hard_base'],data['hard_direction']),
                           (data['soft_base'],data['soft_direction'])):
        rows.extend(affine_row(m) for m,d in zip(base,direction) if d==0)
        for lower,ld in zip(base,direction):
            if ld<=0:continue
            for upper,ud in zip(base,direction):
                if ud<0:rows.append(affine_row(-ud*lower+ld*upper))
    normalized = set()
    for row in rows:
        row = tuple(map(F,row))
        first = next((abs(x) for x in row if x),None)
        if first is not None:normalized.add(tuple(x/first for x in row))
    return tuple(sorted(normalized))


def serialize(poly):
    return [[list(key),str(value)] for key,value in sorted(poly.terms.items())]


def digest(poly):
    return hashlib.sha256(json.dumps(serialize(poly),separators=(',',':')).encode()).hexdigest()
