"""Independent p01 category-count model, adapted explicitly from frozen45.

Sparse variables: (alpha, rho, p=1/l, q=1/r, lambda, nu).
No C, projected inverse, or Psi inverse is used. The frozen phase catalogue
is used only for its affine marginal solution.
"""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'experiments/round39_central'))
from phase_tables import supports, solve_affine

ZERO = (0,) * 6
RAW = ((0, 0, 0, 0, 0), (1, 0, 0, 0, 0), (0, 1, 0, 0, 0),
       (0, 1, 1, 0, 0), (0, 0, 0, 0, 0), (0, 0, 0, 1, 0),
       (0, 0, 0, 0, 0), (0, 0, 0, 0, 1))


def constant(value):
    return {ZERO: F(value)} if value else {}


def variable(index):
    key = [0] * 6
    key[index] = 1
    return {tuple(key): F(1)}


def plus(*polynomials):
    out = {}
    for poly in polynomials:
        for key, value in poly.items():
            out[key] = out.get(key, F(0)) + value
    return {key: value for key, value in out.items() if value}


def scaled(poly, factor):
    return {key: value * factor for key, value in poly.items() if value * factor}


def times(*polynomials):
    out = constant(1)
    for poly in polynomials:
        work = {}
        for key, value in out.items():
            for other, coefficient in poly.items():
                power = tuple(a + b for a, b in zip(key, other))
                work[power] = work.get(power, F(0)) + value * coefficient
        out = {key: value for key, value in work.items() if value}
    return out


def evaluate(poly, point):
    return sum(value * __import__('functools').reduce(
        lambda x, item: x * item, (x ** power for x, power in zip(point, key)), F(1))
               for key, value in poly.items())


def divide_linear(poly, first, second, a=F(1), b=F(1)):
    work = dict(poly)
    quotient = {}
    while any(key[first] for key in work):
        key = max((key for key in work if key[first]), key=lambda key: key[first])
        value = work[key] / a
        smaller = list(key)
        smaller[first] -= 1
        smaller = tuple(smaller)
        quotient[smaller] = quotient.get(smaller, F(0)) + value
        work[key] -= value * a
        if not work[key]:
            del work[key]
        other = list(smaller)
        other[second] += 1
        other = tuple(other)
        work[other] = work.get(other, F(0)) - value * b
        if not work[other]:
            del work[other]
    return {key: value for key, value in quotient.items() if value}, work


def cell_row(layer, kind, indices):
    if kind == 'cube':
        i, j, k = indices
        word = (i, 2 + j, 4 + k) if layer == 1 else (j, 2 + i, 6 + k)
    else:
        n, k = indices
        word = (1,) * n + (0,) * (2 - n) + (6 + k,) if layer == 1 else (
            (3,) * n + (2,) * (2 - n) + (4 + k,))
    return tuple(sum(RAW[index][j] for index in word) for j in range(5))


def build(s, triangle, event="p01"):
    alpha, rho, p, q, lam, nu = [variable(i) for i in range(6)]
    one = constant(1)
    alpha_s = plus(alpha, scaled(p, -s))
    rho_s = plus(rho, scaled(q, s))
    total = plus(p, q)
    tau = scaled(times(total, plus(scaled(q, 2), scaled(p, -1))), 3)
    soft_tau = scaled(times(total, plus(scaled(p, 2), scaled(q, -1))), 3)
    q00 = plus(constant(2), scaled(rho, -2), scaled(alpha_s, -2))
    line_v = plus(scaled(alpha, 4), scaled(q00, -1), rho_s, constant(-1))
    hard = [
        ('cube', (1, 0, 0), q00), ('cube', (0, 1, 0), scaled(rho, 2)),
        ('cube', (0, 0, 1), scaled(alpha_s, 2)), ('cube', (0, 1, 1), {}),
        ('line', (1, 0), plus(one, scaled(rho_s, -1))), ('line', (2, 0), {}),
        ('line', (0, 1), plus(rho_s, scaled(line_v, -1))), ('line', (1, 1), line_v),
    ]
    events, _ = supports('1000', 'A<B', triangle, 0)
    phase = 2 * events.index(event)
    _, cells = supports('1000', 'A<B', triangle, phase)
    rank, weights, kernel, consistency = solve_affine(cells)
    assert rank == 6 and not kernel and not consistency
    point = (one, alpha, rho, alpha_s, rho_s)
    soft = [(kind, indices, plus(*(scaled(value, coefficient) for value, coefficient in zip(point, row))))
            for (kind, indices), row in zip(cells, weights)]
    population_num = [times(q, plus(one, scaled(alpha, -1))), times(q, alpha),
                      times(p, plus(one, scaled(rho, -1))), times(p, rho),
                      times(q, plus(one, scaled(alpha_s, -1))), times(q, alpha_s),
                      times(p, plus(one, scaled(rho_s, -1))), times(p, rho_s)]
    matrix = [[{} for _ in range(5)] for _ in range(5)]

    def outer(row, weight):
        for i, j in product(range(5), repeat=2):
            if row[i] and row[j]:
                matrix[i][j] = plus(matrix[i][j], scaled(weight, row[i] * row[j]))

    for i, population in enumerate(population_num):
        outer(RAW[i], scaled(times(total, population), 27 * (2 if i < 4 else 1)))
    for layer, cells0, factor in ((1, hard, tau), (2, soft, soft_tau)):
        for kind, indices, weight in cells0:
            outer(cell_row(layer, kind, indices), scaled(times(factor, weight), -1))
    u = [times(q, alpha), p, times(p, rho), scaled(times(q, alpha_s), -1),
         scaled(times(p, rho_s), -1)]
    v = [scaled(alpha, -2), constant(2), scaled(rho, 2), scaled(alpha_s, -1), rho_s]
    for row, factor in ((u, constant(-18)), (v, scaled(times(total, total), -2))):
        for i, j in product(range(5), repeat=2):
            matrix[i][j] = plus(matrix[i][j], times(factor, row[i], row[j]))
    fa = plus(constant(3), scaled(alpha, -3), scaled(p, s))
    gr = plus(constant(3), scaled(rho, -3), scaled(q, -s))
    linear = [scaled(times(q, alpha, fa), 2), scaled(times(p, q), -2 * s),
              scaled(times(p, rho, gr), 2), times(q, alpha_s, fa), times(p, rho_s, gr)]
    # xi=(y,X,z,u), with x=w=X.
    embedding = ((0, 1, 0, 0), (1, 0, 0, 0), (0, 0, 1, 0),
                 (0, 0, 0, 1), (0, 1, 0, 0))
    psi0 = [[plus(*(scaled(matrix[i][j], embedding[i][a] * embedding[j][b])
                   for i, j in product(range(5), repeat=2))) for b in range(4)] for a in range(4)]
    b4 = [plus(*(scaled(linear[i], embedding[i][a]) for i in range(5))) for a in range(4)]
    xi_hat = (plus(one, scaled(times(lam, nu), -1)), one, lam, nu)
    psi = [plus(*(times(row[j], xi_hat[j]) for j in range(4))) for row in psi0]
    beta = plus(b4[2], scaled(times(nu, b4[0]), -1))
    gamma = plus(psi[2], scaled(times(nu, psi[0]), -1))
    theta = plus(times(b4[2], psi[0]), scaled(times(b4[0], psi[2]), -1))
    mu1 = plus(scaled(alpha, 2), rho, scaled(p, -F(2 * s, 3)), scaled(q, F(s, 3)))
    lower = {'zero': {}, 'cube00': plus(scaled(rho, 2), scaled(alpha_s, 2), constant(-2)),
             'line11': plus(scaled(mu1, 3), constant(-4))}
    upper = {'rho': scaled(rho, 2), 'alphaS': scaled(alpha_s, 2),
             'line01': plus(scaled(mu1, 3), constant(-3))}
    forms = {('lower_' + name): plus(theta, scaled(times(tau, bound, beta), -1))
             for name, bound in lower.items()}
    forms.update({('upper_' + name): plus(times(tau, bound, beta), scaled(theta, -1))
                  for name, bound in upper.items()})
    assert all(all(key[4] <= 1 and key[5] <= 1 for key in poly) for poly in forms.values())
    return {'s': s, 'triangle': triangle, 'event': event, 'phase': phase, 'M': matrix, 'b': linear,
            'soft_cells': [(kind, indices) for kind, indices, _ in soft],
            'Psi0': psi0, 'b4': b4, 'xi_hat': xi_hat, 'psi': psi, 'beta': beta,
            'gamma': gamma, 'Theta': theta, 'tau': tau, 'forms': forms,
            'alphaS': alpha_s, 'rhoS': rho_s, 'soft_weights': [weight for _, _, weight in soft]}
