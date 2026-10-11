"""Uniform two-mass reconstruction for pure-line cards 54/55/114/115.

Variable order: alpha,rho,p=1/l,q=1/r,a=z/X=u/X,t=w/X.
The hard context is (eh,lh,order(t-1)); order zero means that its third
line is independent of this order, not that t equals one.  All seven soft
columns must be tight.  Calling this module proves no alignment/exclusion.
"""
from fractions import Fraction as F

from experiments.round62_pure_cube.universal_polynomial import Poly, variable
from experiments.round66_review.model import reconstruct, hard_lines
from experiments.round67_review.full_stationarity import dot, matvec, same, normalized_layer


CONTEXTS = {
    54: ((0, 1, -1),),
    55: ((0, 1, -1),),
    114: ((0, 1, -1), (0, 1, 1), (1, 0, -1), (1, 0, 1), (1, 1, 0)),
    115: ((0, 1, -1), (0, 1, 1), (1, 0, -1), (1, 0, 1)),
}


def closed_layers(index, sign, eh, lh, order):
    """Explicit margin solutions: actual theta=cube011, phi=soft line20."""
    assert (eh, lh, order) in CONTEXTS[index] and sign in (-1, 1)
    alpha, rho, p, q, a, t = map(variable, range(6))
    als, rhs = alpha - sign * p, rho + sign * q
    Q = 2 - 2 * rho - 2 * als
    nu = 4 * alpha - Q
    lines = hard_lines(eh, lh, order)
    other = lines[2][0]
    pair = rhs if lh else 1 - rhs
    opposite = 1 - pair
    upper = nu - eh * pair - other * opposite
    hard_cells = [('cube', ix) for ix in ((1, 0, 0), (0, 1, 0), (0, 0, 1), (0, 1, 1))]
    hard_cells += [('line', ix) for ix in lines]
    hard = (Q, 2 * rho, 2 * als, Poly(0), pair - upper, upper, opposite)
    hd = tuple(map(F, (1, -1, -1, 1, 1, -1, 0)))

    if index == 54:
        cubes = ((0, 1, 0), (1, 0, 0), (1, 0, 1))
        cube_base = (2 * alpha, 2 - 2 * alpha - 2 * rhs, 2 * rhs)
        kappa = 3 - 2 * alpha - 4 * rho
    elif index == 55:
        cubes = ((0, 1, 0), (0, 1, 1), (1, 0, 1))
        cube_base = (2 - 2 * rhs, -2 + 2 * alpha + 2 * rhs, 2 - 2 * alpha)
        kappa = 3 - 2 * alpha - 4 * rho
    elif index == 114:
        cubes = ((1, 0, 0), (1, 0, 1), (1, 1, 0))
        cube_base = (2 - 2 * alpha - 2 * rhs, 2 * rhs, 2 * alpha)
        kappa = 3 - 4 * rho
    else:
        assert index == 115
        cubes = ((0, 1, 1), (1, 0, 1), (1, 1, 0))
        cube_base = (-2 + 2 * alpha + 2 * rhs, 2 - 2 * alpha, 2 - 2 * rhs)
        kappa = 5 - 2 * alpha - 4 * rho - 2 * rhs
    soft_cells = [('cube', ix) for ix in cubes]
    soft_cells += [('line', ix) for ix in ((0, 1), (1, 0), (1, 1), (2, 0))]
    soft = cube_base + (kappa, 1 - als, als - kappa, Poly(0))
    sd = tuple(map(F, (0, 0, 0, 1, -1, -1, 1)))
    return ((hard_cells, hard, hd, (Poly(2), Poly(1), 4 * alpha, 2 * rho, rhs, 2 * als)),
            (soft_cells, soft, sd, (Poly(2), Poly(1), 2 * alpha, 2 * rhs, als, 4 * rho)))


def mass_polynomials(index, sign, eh=0, lh=1, order=-1):
    """Return the fourteen necessary mass numerators and two compatibilities.

    The normalization is Mhat=9*p*q*(p+q)*M, charge=3*p*q*b5 and
    X*Mhat*V=3*(p+q)*charge.  c_scale=C and r_scale=R give
    X=3*(p+q)*C/R, theta=N_h/(H*C), phi=N_s/(2*a*J*C).
    C,H,J,a are positive on the physical domain; R>0 is necessary.
    No energy matrix, determinant or sign-undecided polynomial is inverted.
    Public nonnegative_polynomials contains 14 reduced mass numerators,
    R, R-6*(p+q)*C and R-6*(p+q)*t*C, in that order.
    """
    assert (eh, lh, order) in CONTEXTS[index] and sign in (-1, 1)
    data = reconstruct(index, sign, eh, lh, order)
    alpha, rho, p, q, a, t = map(variable, range(6))
    size = p + q
    H, J = 3 * size * (2 * q - p), 3 * size * (2 * p - q)
    V, c = data['V'], data['charge']
    Va = (Poly(0), -2 * a, Poly(1), Poly(1), Poly(0))
    Vt = (Poly(0), Poly(lh), Poly(0), Poly(0), Poly(1))
    hb, hd, Dh, hshift = normalized_layer(data['hard_cells'], data['hard_mass'],
                                         data['hard_kernel'][0], ('cube', (0, 1, 1)),
                                         2 * q - p, size, 1)
    sb, sd, Ds, sshift = normalized_layer(data['soft_cells'], data['soft_mass'],
                                         data['soft_kernel'][0], ('line', (2, 0)),
                                         2 * p - q, size, 2)
    M0 = [[data['M'][i][j] - hshift * Dh[i][j] - sshift * Ds[i][j]
           for j in range(5)] for i in range(5)]
    dh, ds = matvec(Dh, V), matvec(Ds, V)
    same(dh, (H * (eh + a * a), -H, -H * a, -H * a, lh * H))
    same(ds, (Poly(0), Poly(0), -J * a, J * a, Poly(0)))
    assert all(not dot(tangent, direction).terms
               for tangent in (V, Va, Vt) for direction in (dh, ds))
    r = matvec(M0, V)
    A, B = dot(V, r), dot(V, c)
    C, R = c[4] + lh * c[1], r[4] + lh * r[1]
    expected_C = (p * (1 - rho - sign * q) * (3 * rho + sign * q) if lh
                  else p * (rho + sign * q) * (3 * (1 - rho) - sign * q))
    same((C,), (expected_C,))
    same((A, B), (data['A'], data['B']))
    same((A.derivative(4), A.derivative(5)), (2 * dot(Va, r), 2 * R))
    same((B.derivative(4), B.derivative(5)), (dot(Va, c), C))
    N_h = C * r[1] - c[1] * R
    N_s = R * (c[3] - c[2]) - C * (r[3] - r[2])
    D = 2 * a * H * J * C
    mass_numerators = []
    for layer, cells, base, direction in ((1, data['hard_cells'], hb, hd),
                                         (2, data['soft_cells'], sb, sd)):
        for (kind, ix), mass, coefficient in zip(cells, base, direction):
            denominator = H * C if layer == 1 else 2 * a * J * C
            reduced = denominator * mass + coefficient * (N_h if layer == 1 else N_s)
            factor = 2 * a * J if layer == 1 else H
            mass_numerators.append(dict(layer=layer, kind=kind, cell=ix,
                                        base=mass, coefficient=coefficient,
                                        reduced_numerator=reduced, denominator=denominator,
                                        numerator=factor * reduced))
    residual = tuple(R * ci - C * ri for ci, ri in zip(c, r))
    same((residual[4] + lh * residual[1],), (Poly(0),))
    compatibility = (residual[0] + (eh + a * a) * residual[1],
                     residual[2] + residual[3] - 2 * a * residual[1])
    radial = R * B - C * A
    angular = R * dot(Va, c) - C * dot(Va, r)
    same((compatibility[1], compatibility[0] + a * compatibility[1]),
         (angular, radial))
    same((data['Gt'],), (-2 * radial,))
    same((C * data['Ga'] - dot(Va, c) * data['Gt'],), (2 * B * angular,))
    cleared = tuple(2 * a * H * J * residual[i] - 2 * a * J * N_h * dh[i]
                    - H * N_s * ds[i] for i in range(5))
    same(cleared, (2 * a * H * J * compatibility[0], Poly(0),
                   a * H * J * compatibility[1], a * H * J * compatibility[1], Poly(0)))
    scale_bounds = {'X': R - 6 * size * C,
                    'z_and_u': R - 6 * size * a * C,
                    'w': R - 6 * size * t * C}
    nonnegative = {'mass_%d_%s_%s' % (item['layer'], item['kind'], ''.join(map(str, item['cell']))):
                   item['reduced_numerator'] for item in mass_numerators}
    nonnegative.update(r_scale=R, scale_X=scale_bounds['X'], scale_w=scale_bounds['w'])
    return dict(index=index, sign=sign, context=(eh, lh, order),
                variables=('alpha', 'rho', 'p', 'q', 'a', 't'),
                V=V, Va=Va, Vt=Vt, M0=M0, Dh=Dh, Ds=Ds, dh=dh, ds=ds,
                charge=c, r=r, H=H, J=J, A=A, B=B, Ga=data['Ga'], Gt=data['Gt'],
                c_scale=C, r_scale=R, N_h=N_h, N_s=N_s,
                theta_denominator=H * C, phi_denominator=2 * a * J * C,
                mass_denominator=D, mass_numerators=mass_numerators,
                radial=radial, angular=angular, compatibility=compatibility,
                scale_bounds=scale_bounds, nonnegative_polynomials=nonnegative,
                co_upper=2 * a * size + 2 * q - p - 3 * q * t,
                hard_cells=data['hard_cells'], soft_cells=data['soft_cells'],
                hard_base=hb, hard_direction=hd, soft_base=sb, soft_direction=sd)
