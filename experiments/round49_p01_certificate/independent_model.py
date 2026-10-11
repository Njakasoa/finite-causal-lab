"""Independent category-count45 reconstruction, never imports model40 or reverse46."""
from fractions import Fraction as F
from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[2]
from count_model import build
sys.path.insert(0, str(ROOT / 'experiments/round39_central'))
from polynomial_exact import plus, times, scaled, variable, constant, diff


def sources():
    raw = build(-1, 'low')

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
    identities = {
        'adjugate_X': plus(times(k00, nx), times(k01, nz), scaled(times(determinant, d0), -1)),
        'adjugate_Z': plus(times(k01, nx), times(k11, nz), scaled(times(determinant, d1), -1)),
    }
    vector = [plus(times(x, nx), times(y, nz)) for x, y in zip(a, z)]
    residual = [plus(dot(row, vector), scaled(times(b, determinant), -1)) for row, b in zip(matrix, linear)]
    identities.update(projected_X=dot(a, residual), projected_Z=dot(z, residual))
    critical = scaled(plus(times(nz, residual[1]), scaled(times(nx, residual[3]), -1)), 2)
    numerator = plus(times(d0, nx), times(d1, nz))
    differential = plus(times(diff(numerator), determinant), scaled(times(numerator, diff(determinant)), -1))
    identities['envelope'] = plus(critical, scaled(differential, -1))
    assert max(key[4] for key in numerator) <= 4
    assert max(key[4] for key in determinant) <= 4
    assert max(key[4] for key in critical) <= 6
    mt = [[{} for _ in range(5)] for _ in range(5)]
    me = [[{} for _ in range(5)] for _ in range(5)]
    for i, j, sign in [(0, 1, -1), (2, 3, -1), (0, 4, 1)]:
        mt[i][j] = mt[j][i] = scaled(tau, sign)
    me[0][0] = scaled(tau, -2)
    me[0][4] = me[4][0] = tau
    basis = [a, z]
    for name, form in [('Mt', mt), ('Me', me)]:
        for i, j in [(0, 0), (0, 1), (1, 1)]:
            identities[name + '_projected_' + str(i) + str(j)] = dot(basis[i], [dot(row, basis[j]) for row in form])
    identities.update(
        Mt_y=plus(dot(mt[1], vector), times(tau, nx)),
        Mt_u=plus(dot(mt[3], vector), times(tau, nz)),
        Mt_w=plus(dot(mt[4], vector), scaled(times(tau, nx), -1)),
        Me_w=plus(dot(me[4], vector), scaled(times(tau, nx), -1)),
        Me_y=dot(me[1], vector), Me_u=dot(me[3], vector))
    assert len(identities) == 17 and all(not value for value in identities.values()), 'independent polynomial identities'
    # Independent hard-line11 marginal expression from the category-count model.
    alpha, rho = variable(0), variable(1)
    alpha_s, rho_s = lower(raw['alphaS']), lower(raw['rhoS'])
    q00 = plus(constant(2), scaled(rho, -2), scaled(alpha_s, -2))
    line_v = plus(scaled(alpha, 4), scaled(q00, -1), rho_s, constant(-1))
    closed_v = plus(scaled(alpha, 6), scaled(rho, 3), scaled(variable(2), 2), scaled(variable(3), -1), constant(-3))
    identities['hard_line11_marginal'] = plus(line_v,scaled(closed_v,-1))
    assert not identities['hard_line11_marginal'], 'independent hard line11 marginal'
    expected_soft = {
        ('cube',(1,0,0)): scaled(plus(one,scaled(alpha,-1),scaled(rho_s,-1)),2),
        ('cube',(1,1,0)): scaled(alpha,2),
        ('cube',(1,0,1)): scaled(rho_s,2),
        ('line',(2,0)): plus(one,scaled(alpha_s,-1)),
        ('line',(0,1)): plus(constant(4),scaled(rho,-4),scaled(alpha_s,-1)),
        ('line',(1,1)): plus(scaled(rho,4),constant(-4),scaled(alpha_s,2)),
    }
    assert raw['event']=='p01' and raw['phase']==8 and set(raw['soft_cells'])==set(expected_soft), 'p01 low support'
    for cell, weight in zip(raw['soft_cells'],raw['soft_weights']):
        name='soft_'+cell[0]+'_'+''.join(map(str,cell[1]))
        identities[name]=plus(lower(weight),scaled(expected_soft[cell],-1))
    assert len(identities)==24 and all(not value for value in identities.values()), 'all p01 identities'
    H = scaled(plus(residual[4], times(line_v, tau, nx)), -1)
    combined = plus(critical, scaled(times(nx, H), F(3, 2)))
    return dict(D=determinant, NX=nx, NZ=nz, N=numerator, critical=critical, H=H, combined=combined,
                identity_names=sorted(identities), mass_identity='NX H=-tau NX^2 m11')
