"""Exact CO equations for SC51 card196, with explicit companion sums.

Unknowns: K=1/X, theta (hard cube011), phi (soft line11),
psi (soft line20). No full-energy stationarity is assumed by solve_co.
"""
from fractions import Fraction as F
from math import gcd, lcm


def counts(layer, kind, ix):
    row = [0] * 8
    if kind == 'cube':
        i, j, k = ix
        categories = (i, 2 + j, 4 + k) if layer == 1 else (2 + i, j, 6 + k)
        for category in categories:
            row[category] += 1
    else:
        n, mark = ix
        lo, hi, singleton = (0, 1, 6 + mark) if layer == 1 else (2, 3, 4 + mark)
        row[lo], row[hi], row[singleton] = 2 - n, n, 1
    return tuple(row)


def profile(l, r, a0, b0):
    assert all(isinstance(v, int) for v in (l, r, a0, b0))
    pop = (l - a0, a0, r - b0, b0, l - a0 - 1, a0 + 1, r - b0 + 1, b0 - 1)
    assert min(pop) >= 1 and 2 * l > r and 2 * r > l
    alpha, rho, p, q = F(a0, l), F(b0, r), F(1, l), F(1, r)
    return {'l': l, 'r': r, 'a0': a0, 'b0': b0, 'population': pop,
            'alpha': alpha, 'rho': rho, 'p': p, 'q': q,
            'alpha_s': alpha + p, 'rho_s': rho - q}


def cells(pars):
    alpha, rho, als, rhs = (pars[k] for k in ('alpha', 'rho', 'alpha_s', 'rho_s'))
    nu = 4 * alpha - 2 + 2 * rho + 2 * als
    up = nu - (1 - rhs)
    hard = [('cube', (1, 0, 0), (2 - 2 * rho - 2 * als, 1, 0, 0)),
            ('cube', (0, 1, 0), (2 * rho, -1, 0, 0)),
            ('cube', (0, 0, 1), (2 * als, -1, 0, 0)),
            ('cube', (0, 1, 1), (0, 1, 0, 0)),
            ('line', (1, 0), (1 - rhs - up, 1, 0, 0)),
            ('line', (2, 0), (up, -1, 0, 0)),
            ('line', (0, 1), (rhs, 0, 0, 0))]
    soft = [('cube', (0, 0, 1), (3 - 4 * rho - als, 0, 1, 1)),
            ('cube', (1, 0, 0), (2 - 2 * alpha - 2 * rhs, 0, 0, 0)),
            ('cube', (1, 0, 1), (-3 + 4 * rho + als + 2 * rhs, 0, -1, -1)),
            ('cube', (1, 1, 0), (2 * alpha, 0, 0, 0)),
            ('line', (0, 1), (als, 0, -1, 0)),
            ('line', (1, 0), (1 - als, 0, 0, -1)),
            ('line', (1, 1), (0, 0, 1, 0)),
            ('line', (2, 0), (0, 0, 0, 1))]
    return hard, soft


def shape(a):
    a = F(a)
    y, t = 1 - a * a, 1 + a - a * a
    return (F(0), F(1), y, y + a, F(0), a, F(0), t)


def co_system(pars, a):
    values = shape(a)
    hard, soft = cells(pars)
    l, r = pars['l'], pars['r']
    f, k = F(2 * (2 * l - r), 3 * l), F(2 * l - r, 3 * r)
    slopes = ((f, 1 - f), (k, 1 - k), (f, 1 - f), (k, 1 - k))
    matrix, rhs, details = [], [], []
    for block, (unmarked, marked) in enumerate(((0, 1), (2, 3), (4, 5), (6, 7))):
        probability = pars[('alpha', 'rho', 'alpha_s', 'rho_s')[block]]
        delta = [F(0)] * 4
        rows = []
        for layer, source in ((1, hard), (2, soft)):
            sums = [[F(0)] * 4 for unused in range(2)]
            totals = [[F(0)] * 4 for unused in range(2)]
            for kind, ix, mass in source:
                col = counts(layer, kind, ix)
                total_potential = sum(c * v for c, v in zip(col, values))
                for flag, category in enumerate((unmarked, marked)):
                    for j, coefficient in enumerate(mass):
                        totals[flag][j] += coefficient * col[category]
                        sums[flag][j] += coefficient * col[category] * (total_potential - values[category])
            assert all(v == 0 for row in totals for v in row[1:])
            norm = totals[0][0] + totals[1][0]
            assert totals[1][0] == norm * probability
            difference = [sums[1][j] / totals[1][0] - sums[0][j] / totals[0][0] for j in range(4)]
            for j in range(4):
                delta[j] += slopes[block][layer - 1] * difference[j]
            rows.append({'layer': layer, 'delta_R_over_X': difference})
        contrast = values[marked] - values[unmarked]
        matrix.append([F(1)] + delta[1:])
        rhs.append(2 * contrast - delta[0])
        details.append({'block': ('AL', 'AH', 'SL', 'SH')[block], 'layers': rows,
                        'weighted_delta': delta})
    return matrix, rhs, details


def solve(matrix, rhs):
    n = len(rhs)
    table = [list(map(F, row)) + [F(value)] for row, value in zip(matrix, rhs)]
    for column in range(n):
        pivot = next((i for i in range(column, n) if table[i][column]), None)
        if pivot is None:
            return None
        table[column], table[pivot] = table[pivot], table[column]
        value = table[column][column]
        table[column] = [v / value for v in table[column]]
        for i in range(n):
            if i != column:
                value = table[i][column]
                table[i] = [x - value * y for x, y in zip(table[i], table[column])]
    return tuple(row[-1] for row in table)


def solve_co(pars, a):
    matrix, rhs, details = co_system(pars, a)
    solution = solve(matrix, rhs)
    if solution is None:
        return None
    K, theta, phi, psi = solution
    masses = [[sum(F(c) * v for c, v in zip(mass, (1, theta, phi, psi)))
               for kind, ix, mass in source] for source in cells(pars)]
    return {'K': K, 'theta': theta, 'phi': phi, 'psi': psi,
            'X': 1 / K if K else None, 'masses': masses,
            'minimum_mass': min(v for row in masses for v in row), 'details': details}


def cp_class(pars):
    l, r, a0, b0 = (pars[k] for k in ('l', 'r', 'a0', 'b0'))
    c = 2 * l - r
    congruences = []
    for coefficient, value, modulus in ((2 * c, 2 * r + 3 * a0 + 1, 3 * l),
                                        (c, r + 3 * b0 - 1, 3 * r)):
        divisor = gcd(coefficient, modulus)
        if value % divisor:
            return None
        modulus //= divisor
        residue = 0 if modulus == 1 else (value // divisor) * pow(coefficient // divisor, -1, modulus) % modulus
        congruences.append((residue, modulus))
    (u, m), (v, n) = congruences
    divisor = gcd(m, n)
    if (v - u) % divisor:
        return None
    k = 0 if n // divisor == 1 else ((v - u) // divisor) * pow(m // divisor, -1, n // divisor) % (n // divisor)
    return ((u + m * k) % lcm(m, n), lcm(m, n))
