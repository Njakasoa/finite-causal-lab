"""Independent category reconstruction for SC51's nine pure-line cards.

Variables: alpha,rho,p=1/l,q=1/r,a=z/X=u/X,t=w/X. No alignment is imposed.
The historical exact RREF and Poly arithmetic are reused, not root66 moments.
"""
from fractions import Fraction as F
from pathlib import Path
import json
from experiments.round62_pure_cube.universal_polynomial import Poly, variable
from experiments.round64_review.check import affine_solution, raw_sum, column, projected_rows

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / 'experiments/round51/soft_orders.json'
INDICES = (54, 55, 56, 57, 114, 115, 166, 194, 195)
# (epsilon_h,L_h,order(t-1)); order=0 means the hard lines do not depend on t.
CONTEXTS = {
    54: ((0, 0, 0), (0, 1, -1)),
    55: ((0, 0, 0), (0, 1, -1)),
    56: ((0, 0, 0),), 57: ((0, 0, 0),),
    114: ((0, 1, -1), (0, 1, 1), (1, 0, -1), (1, 0, 1), (1, 1, 0)),
    115: ((0, 1, -1), (0, 1, 1), (1, 0, -1), (1, 0, 1)),
    166: ((1, 0, -1), (1, 1, 0)),
    194: ((1, 0, 1),), 195: ((1, 0, 1),)}


def hard_lines(eh, lh, order):
    assert eh in (0, 1) and lh in (0, 1)
    if (eh, lh) == (0, 0): other = 0
    elif (eh, lh) == (1, 1): other = 2
    else:
        assert order in (-1, 1)
        other = (1 if order < 0 else (2 if lh else 0))
    return ((eh, lh), (eh + 1, lh), (other, 1 - lh))


def reconstruct(index, sign, eh, lh, order, source=None):
    assert index in INDICES and sign in (-1, 1)
    assert (eh, lh, order) in CONTEXTS[index]
    source = json.loads(SOURCE.read_text()) if source is None else source
    alpha, rho, p, q, a, t = map(variable, range(6))
    als, rhs, size = alpha - sign * p, rho + sign * q, p + q
    V = (Poly(1), eh + lh * t - a * a, a, a, t)
    hard_cells = [('cube', ix) for ix in ((1, 0, 0), (0, 1, 0), (0, 0, 1), (0, 1, 1))]
    hard_cells += [('line', ix) for ix in hard_lines(eh, lh, order)]
    soft_cells = [(kind, tuple(ix)) for kind, ix in source['supports'][index]['cells']]
    hard_mass, hard_kernel = affine_solution(1, hard_cells, (Poly(2), Poly(1), 4 * alpha, 2 * rho, rhs, 2 * als))
    soft_mass, soft_kernel = affine_solution(2, soft_cells, (Poly(2), Poly(1), 2 * alpha, 2 * rhs, als, 4 * rho))
    assert len(hard_kernel) == len(soft_kernel) == 1
    M = [[Poly(0) for _ in range(5)] for _ in range(5)]

    def outer(row, scale):
        for i in range(5):
            for j in range(5):
                M[i][j] += scale * row[i] * row[j]

    raw = ((0, 0, 0, 0, 0), (1, 0, 0, 0, 0), (0, 1, 0, 0, 0),
           (0, 1, 1, 0, 0), (0, 0, 0, 0, 0), (0, 0, 0, 1, 0),
           (0, 0, 0, 0, 0), (0, 0, 0, 0, 1))
    population = (q * (1 - alpha), q * alpha, p * (1 - rho), p * rho,
                  q * (1 - als), q * als, p * (1 - rhs), p * rhs)
    for i in range(8): outer(raw[i], 27 * size * population[i] * (2 if i < 4 else 1))
    annihilated = []
    for layer, cells, masses, kernels, slope in (
            (1, hard_cells, hard_mass, hard_kernel, 2 * q - p),
            (2, soft_cells, soft_mass, soft_kernel, 2 * p - q)):
        for (kind, ix), mass in zip(cells, masses): outer(raw_sum(layer, kind, ix), -3 * size * slope * mass)
        for direction in kernels:
            variation = sum((d * sum((v * c for v, c in zip(V, raw_sum(layer, kind, ix))), Poly(0)) ** 2
                             for (kind, ix), d in zip(cells, direction)), Poly(0))
            assert not variation.terms
            annihilated.append(layer)
    outer((q * alpha, p, p * rho, -q * als, -p * rhs), -18)
    outer((-2 * alpha, Poly(2), 2 * rho, -als, rhs), -2 * size * size)
    A = sum((V[i] * M[i][j] * V[j] for i in range(5) for j in range(5)), Poly(0))
    charge = (6 * q * alpha * (1 - alpha) + 2 * sign * p * q * alpha,
              -2 * sign * p * q,
              6 * p * rho * (1 - rho) - 2 * sign * p * q * rho,
              q * als * (3 * (1 - alpha) + sign * p),
              p * rhs * (3 * (1 - rho) - sign * q))
    B = sum((v * c for v, c in zip(V, charge)), Poly(0))
    Ga, Gt = (2 * B.derivative(i) * A - B * A.derivative(i) for i in (4, 5))
    assert all(k[5] <= 1 for k in Gt.terms)
    return dict(A=A, B=B, Ga=Ga, Gt=Gt, V=V, M=M, charge=charge,
                hard_cells=hard_cells, soft_cells=soft_cells,
                hard_mass=hard_mass, soft_mass=soft_mass,
                hard_kernel=hard_kernel, soft_kernel=soft_kernel,
                annihilated=annihilated)


def margin_rows(data, sign):
    la, ha, lb, hb = (2, 1, 1, 2) if sign == 1 else (1, 2, 2, 1)
    population = [(0, 0, 0, 1, 0), (0, 0, 0, 0, 1),
                  (0, 0, 0, 2, -1), (0, 0, 0, -1, 2),
                  (0, 1, 0, -la, 0), (1, -1, 0, -ha, 0),
                  (0, 0, 1, 0, -lb), (1, 0, -1, 0, -hb)]
    return sorted(set(tuple(map(F, row)) for row in population)
                  | set(projected_rows(data['hard_mass'], data['hard_kernel']))
                  | set(projected_rows(data['soft_mass'], data['soft_kernel'])))
