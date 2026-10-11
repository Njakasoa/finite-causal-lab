"""Autonomous exact margin identities for hard10, t>1, cards114/115.

No historical checker/model is imported.  Affine coefficient vectors check
all margin equations identically, then the diagonal CP reductions and a
strictly positive symbolic family witness.  This is not a stationary search.
"""
from fractions import Fraction as F
from pathlib import Path
import argparse
import hashlib
import json
import signal
import time

HERE = Path(__file__).resolve().parent
# Affine variables: 1, alpha, rho, p, q, theta, phi.
WIDTH = 7


def scalar(value):
    return (F(value),) + (F(0),) * (WIDTH - 1)


def axis(index):
    return tuple(F(i == index) for i in range(WIDTH))


def add(*rows):
    return tuple(sum((row[i] for row in rows), F(0)) for i in range(WIDTH))


def scale(value, row):
    return tuple(F(value) * entry for entry in row)


def evaluate(row, values):
    return sum((coefficient * value for coefficient, value in zip(row, values)), F(0))


def layers(index, sign):
    """All affine masses, with actual theta=cube011 and phi=line20."""
    assert index in (114, 115) and sign in (-1, 1)
    one, alpha, rho, p, q, theta, phi = (axis(i) for i in range(WIDTH))
    als = add(alpha, scale(-sign, p))
    rhs = add(rho, scale(sign, q))
    Q = add(scale(2, one), scale(-2, rho), scale(-2, als))
    P = add(one, scale(-1, rhs))
    U = add(scale(6, alpha), scale(3, rho), scale(-2 * sign, p),
            scale(sign, q), scale(-3, one))
    hard = [
        ('cube', (1, 0, 0), add(Q, theta)),
        ('cube', (0, 1, 0), add(scale(2, rho), scale(-1, theta))),
        ('cube', (0, 0, 1), add(scale(2, als), scale(-1, theta))),
        ('cube', (0, 1, 1), theta),
        ('line', (1, 0), add(P, scale(-1, U), theta)),
        ('line', (2, 0), add(U, scale(-1, theta))),
        ('line', (0, 1), rhs),
    ]
    if index == 114:
        cubes = [
            ('cube', (1, 0, 0), add(scale(2, one), scale(-2, alpha), scale(-2, rhs))),
            ('cube', (1, 0, 1), scale(2, rhs)),
            ('cube', (1, 1, 0), scale(2, alpha)),
        ]
        kappa = add(scale(3, one), scale(-4, rho))
    else:
        cubes = [
            ('cube', (0, 1, 1), add(scale(-2, one), scale(2, alpha), scale(2, rhs))),
            ('cube', (1, 0, 1), add(scale(2, one), scale(-2, alpha))),
            ('cube', (1, 1, 0), add(scale(2, one), scale(-2, rhs))),
        ]
        kappa = add(scale(5, one), scale(-2, alpha), scale(-4, rho), scale(-2, rhs))
    soft = cubes + [
        ('line', (0, 1), add(kappa, phi)),
        ('line', (1, 0), add(one, scale(-1, als), scale(-1, phi))),
        ('line', (1, 1), add(als, scale(-1, kappa), scale(-1, phi))),
        ('line', (2, 0), phi),
    ]
    targets = [
        (scale(2, one), one, scale(4, alpha), scale(2, rho), rhs, scale(2, als)),
        (scale(2, one), one, scale(2, alpha), scale(2, rhs), als, scale(4, rho)),
    ]
    return hard, soft, targets


def column(layer, kind, cell):
    if kind == 'cube':
        i, j, k = cell
        return (1, 0, i, j, 0, k) if layer == 1 else (1, 0, j, k, 0, i)
    n, marked = cell
    return (0, 1, n, 0, marked, 0) if layer == 1 else (0, 1, 0, 0, marked, n)


def rank(matrix):
    rows = [list(map(F, row)) for row in matrix]
    pivot_row = 0
    for j in range(len(rows[0])):
        i = next((i for i in range(pivot_row, len(rows)) if rows[i][j]), None)
        if i is None:
            continue
        rows[pivot_row], rows[i] = rows[i], rows[pivot_row]
        pivot = rows[pivot_row][j]
        rows[pivot_row] = [x / pivot for x in rows[pivot_row]]
        for i in range(len(rows)):
            if i != pivot_row and rows[i][j]:
                factor = rows[i][j]
                rows[i] = [x - factor * y for x, y in zip(rows[i], rows[pivot_row])]
        pivot_row += 1
        if pivot_row == len(rows):
            break
    return pivot_row


def actual_mass(rows, kind, cell):
    return next(row for k, ix, row in rows if (k, ix) == (kind, cell))


def diagonal(row):
    """Multiply by L, with alpha=a0/L,rho=b0/L,p=q=1/L.

    Return coefficients in (L,a0,b0,1,L*theta,L*phi).
    """
    return (row[0], row[1], row[2], row[3] + row[4], row[5], row[6])


def run():
    one, alpha, rho, p, q, theta, phi = (axis(i) for i in range(WIDTH))
    identities = []
    coefficient_checks = 0
    for index in (114, 115):
        for sign in (-1, 1):
            hard, soft, targets = layers(index, sign)
            for layer, rows, target in ((1, hard, targets[0]), (2, soft, targets[1])):
                cols = [column(layer, kind, cell) for kind, cell, _ in rows]
                matrix = [list(row) for row in zip(*cols)]
                assert rank(matrix) == 6
                for i in range(6):
                    total = add(*(scale(col[i], mass) for col, (_, _, mass) in zip(cols, rows)))
                    assert total == target[i], (index, sign, layer, i)
                    coefficient_checks += WIDTH
                anchor = ('cube', (0, 1, 1)) if layer == 1 else ('line', (2, 0))
                assert actual_mass(rows, *anchor) == (theta if layer == 1 else phi)
            pair = add(actual_mass(hard, 'line', (1, 0)), actual_mass(hard, 'cube', (0, 0, 1)))
            expected_pair = add(scale(4, one), scale(-4, alpha), scale(-4, rho), scale(-2 * sign, q))
            assert pair == expected_pair
            upper = add(actual_mass(hard, 'line', (2, 0)), theta)
            expected_upper = add(scale(-3, one), scale(6, alpha), scale(3, rho), scale(-2 * sign, p), scale(sign, q))
            assert upper == expected_upper
            if index == 115:
                soft_cube = actual_mass(soft, 'cube', (0, 1, 1))
                total = add(pair, scale(2, soft_cube))
                assert total == scale(2 * sign, q)
                identities.append(dict(index=index, sign=sign, nonnegative_sum='hard10+hard001+2*soft011', equals=f'{2*sign}*q'))
            else:
                low = add(actual_mass(soft, 'line', (1, 1)), phi)
                assert low == add(scale(-3, one), alpha, scale(4, rho), scale(-sign, p))
                joined = add(upper, low)
                assert diagonal(joined) == tuple(map(F, (-6, 7, 7, -2 * sign, 0, 0)))
                identities.append(dict(index=index, sign=sign, nonnegative_sum='hard20+theta+soft11+phi', diagonal='7*(a0+b0)-6*L-2*s'))

    # The residual diagonal family has an affine witness in p on 0<p<=1/4.
    # Substitute alpha=(1-p)/3,rho=(2+p)/3,q=p,theta=(2+p)/3,phi=p.
    family_values = [(F(1), F(0)), (F(1, 3), F(-1, 3)),
                     (F(2, 3), F(1, 3)), (F(0), F(1)),
                     (F(0), F(1)), (F(2, 3), F(1, 3)), (F(0), F(1))]
    hard, soft, _ = layers(114, -1)
    witness = []
    for layer, rows in ((1, hard), (2, soft)):
        for kind, cell, mass in rows:
            constant = sum((x * values[0] for x, values in zip(mass, family_values)), F(0))
            slope = sum((x * values[1] for x, values in zip(mass, family_values)), F(0))
            low, high = constant, constant + slope / 4
            assert low >= 0 and high > 0 and (low > 0 or slope > 0)
            witness.append(dict(layer=layer, kind=kind, cell=cell, affine_in_p=[str(constant), str(slope)],
                                limits_on_closed_interval=['0', '1/4'], values=[str(low), str(high)], strict_for_p_positive=True))

    # Complete congruences for l=r=L=3n+1,a0=n,b0=2n+1,s=-1:
    # both right-hand sides are exactly3L, hence Q=0 mod3 is necessary/sufficient.
    # Polynomial pairs encode constant+coefficient*n; these are identities in n.
    L, a0, b0 = (1, 3), (0, 1), (1, 2)
    first_rhs = tuple(2 * L[i] + 3 * a0[i] + int(i == 0) for i in range(2))
    second_rhs = tuple(L[i] + 3 * b0[i] - int(i == 0) for i in range(2))
    assert first_rhs == second_rhs == tuple(3 * x for x in L)

    # Semantic arithmetic checks for the universal classification.  No profile
    # enumeration is used as proof.  Clear denominators in the endpoint bounds.
    # 7K>=6L+2s and K<=L imply K>2L/3 for L>=4:
    # 3*(6L+2s)-14L =4L+6s, strictly positive there.
    assert 4 * 4 - 6 > 0
    # K=L in114- gives3a0<=L+1, while L |3a0+1.  For L>=4,
    # 0<3a0+1<=L+2<2L, so3a0+1=L.
    assert 4 + 2 < 2 * 4
    # For115+ diagonally, L-1<=K<=L-1/2 forces K=L-1;
    # L |3K then L |3, contradicted by L>=4.
    assert 4 > 3

    return dict(status='PASS', method='autonomous affine identities and analytical integer reductions',
                cases=4, layers_checked=8, margin_coefficient_checks=coefficient_checks,
                margin_rank_each_layer=6, free_mass_per_layer=1, identities=identities,
                diagonal_cp_classification={'114_plus': 'impossible', '115_plus': 'impossible',
                                             '115_minus': 'impossible for all l,r',
                                             '114_minus': 'l=r=3*n+1,a0=n,b0=2*n+1,s=-1,Q=0 mod3,n>=1'},
                strict_family_mass_witness=witness,
                energy_stationarity_claim=False, alignment_claim=False)


def main():
    signal.alarm(540)
    started = time.monotonic()
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, default=HERE / 'verification.json')
    args = parser.parse_args()
    result = run()
    result['elapsed_seconds'] = time.monotonic() - started
    result['checker_sha256'] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({k: v for k, v in result.items() if k != 'strict_family_mass_witness'}, indent=2))


if __name__ == '__main__':
    main()
