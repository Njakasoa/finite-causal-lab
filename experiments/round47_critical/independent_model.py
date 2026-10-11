"""Category-count reconstruction45, separate from the pair model40 builder."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'experiments/round45_planar'))
from planar_model import build
sys.path.insert(0, str(ROOT / 'experiments/round39_central'))
from polynomial_exact import plus, times, scaled, variable, constant, diff


def sources():
    raw = build(1, 'low')

    def lower(poly):
        assert all(key[4] == key[5] == 0 for key in poly), 'constant category model'
        return {key[:4] + (0,): value for key, value in poly.items()}

    matrix = [[lower(entry) for entry in row] for row in raw['M']]
    linear = [lower(entry) for entry in raw['b']]
    tau = lower(raw['tau'])
    nu, one = variable(4), constant(1)
    a = [one, one, {}, nu, one]
    z = [{}, scaled(nu, -1), one, {}, {}]
    dot = lambda u, v: plus(*(times(x, y) for x, y in zip(u, v)))
    ma, mz = [dot(row, a) for row in matrix], [dot(row, z) for row in matrix]
    k00, k01, k11 = dot(a, ma), dot(a, mz), dot(z, mz)
    d0, d1 = dot(a, linear), dot(z, linear)
    determinant = plus(times(k00, k11), scaled(times(k01, k01), -1))
    nx = plus(times(k11, d0), scaled(times(k01, d1), -1))
    nz = plus(times(k00, d1), scaled(times(k01, d0), -1))
    assert plus(times(k00, nx), times(k01, nz)) == times(determinant, d0)
    assert plus(times(k01, nx), times(k11, nz)) == times(determinant, d1)
    vector = [plus(times(x, nx), times(y, nz)) for x, y in zip(a, z)]
    residual = [plus(dot(row, vector), scaled(times(b, determinant), -1)) for row, b in zip(matrix, linear)]
    assert not dot(a, residual) and not dot(z, residual)
    # Construct C from the two physical residuals, then audit the independent
    # derivative of N/D.  No reverse_projection or critical_model is imported.
    critical = scaled(plus(times(nz, residual[1]), scaled(times(nx, residual[3]), -1)), 2)
    numerator = plus(times(d0, nx), times(d1, nz))
    assert critical == plus(times(diff(numerator), determinant), scaled(times(numerator, diff(determinant)), -1))
    assert max(key[4] for key in critical) <= 6, 'exact leading cancellation'
    mt = [[{} for _ in range(5)] for _ in range(5)]
    me = [[{} for _ in range(5)] for _ in range(5)]
    for i, j, sign in [(0, 1, -1), (2, 3, -1), (0, 4, 1)]:
        mt[i][j] = mt[j][i] = scaled(tau, sign)
    me[0][0] = scaled(tau, -2)
    me[0][4] = me[4][0] = tau
    for form in (mt, me):
        for u in (a, z):
            for v in (a, z):
                assert not dot(u, [dot(row, v) for row in form]), 'free mass cancellation'
    assert dot(mt[1], vector) == scaled(times(tau, nx), -1)
    assert dot(mt[3], vector) == scaled(times(tau, nz), -1)
    assert dot(mt[4], vector) == dot(me[4], vector) == times(tau, nx)
    assert not dot(me[1], vector) and not dot(me[3], vector)
    alpha, rho, p, q = [variable(i) for i in range(4)]
    v0 = plus(scaled(alpha, 6), scaled(rho, 3), scaled(p, -2), q, constant(-3))
    h = scaled(plus(residual[4], times(v0, tau, nx)), -1)
    gamma = scaled(times(plus(p, q), plus(p, q), plus(p, q),
                         plus(one, scaled(alpha, -1), scaled(rho, -1), scaled(q, -1)),
                         plus(one, scaled(alpha, -1), scaled(rho, -1), scaled(q, -1))), 49)
    return {'D': determinant, 'NX': nx, 'NZ': nz, 'N': numerator,
            'critical': critical, 'H': h, 'gamma': gamma,
            'combined': plus(critical, times(gamma, h))}
