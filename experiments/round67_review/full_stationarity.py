"""Five stationarity equations and all fourteen masses, hard00 cards 56/57.

Variables alpha,rho,p=1/l,q=1/r,a=z/X=u/X,t=w/X.  The matrices are
reconstructed from the category Laplacian, independently of root67 moments.
theta is the actual hard cube011 mass; phi is the actual soft line20 mass.
No stationarity, positivity or exclusion is asserted by calling this module.
"""
from fractions import Fraction as F
from experiments.round62_pure_cube.universal_polynomial import Poly, variable
from experiments.round64_review.check import raw_sum
from experiments.round66_review.model import reconstruct


def dot(left, right):
    return sum((x * y for x, y in zip(left, right)), Poly(0))


def matvec(matrix, vector):
    return tuple(dot(row, vector) for row in matrix)


def same(left, right):
    assert len(left) == len(right)
    assert all(not (x - y).terms for x, y in zip(left, right))


def normalized_layer(cells, masses, kernel, anchor, slope, size, layer):
    """Set the actual mass at anchor to zero, normalize its direction to one."""
    position = cells.index(anchor)
    assert kernel[position]
    direction = tuple(F(x) / kernel[position] for x in kernel)
    base = tuple(mass - masses[position] * d for mass, d in zip(masses, direction))
    variation = [[Poly(0) for _ in range(5)] for _ in range(5)]
    for (kind, ix), d in zip(cells, direction):
        row = raw_sum(layer, kind, ix)
        for i in range(5):
            for j in range(5):
                variation[i][j] -= 3 * size * slope * d * row[i] * row[j]
    assert not base[position].terms and direction[position] == 1
    return base, direction, variation, masses[position]


def mass_polynomials(index, sign):
    """Return exact numerators whose nonnegativity is necessary at a saddle.

    Public keys: Ga,Gt,N_h,N_s,mass_numerators,mass_denominator,r_w,
    scale_bounds,co_upper,radial,angular.  Polynomial variable order is the
    six-variable order in this module's docstring.  All 14 masses share the
    denominator D=2*a*H*J*c_w>0 on the physical domain; no determinant of M
    is inverted.  r_w>0 is a separate necessary condition.
    """
    assert index in (56, 57) and sign in (-1, 1)
    data = reconstruct(index, sign, 0, 0, 0)
    alpha, rho, p, q, a, t = map(variable, range(6))
    size = p + q
    H, J = 3 * size * (2 * q - p), 3 * size * (2 * p - q)
    V, c = data['V'], data['charge']
    Va, Vt = (Poly(0), -2 * a, Poly(1), Poly(1), Poly(0)), (Poly(0),) * 4 + (Poly(1),)
    hb, hd, Dh, hshift = normalized_layer(data['hard_cells'], data['hard_mass'],
                                         data['hard_kernel'][0], ('cube', (0, 1, 1)),
                                         2 * q - p, size, 1)
    sb, sd, Ds, sshift = normalized_layer(data['soft_cells'], data['soft_mass'],
                                         data['soft_kernel'][0], ('line', (2, 0)),
                                         2 * p - q, size, 2)
    M0 = [[data['M'][i][j] - hshift * Dh[i][j] - sshift * Ds[i][j]
           for j in range(5)] for i in range(5)]
    dh, ds = matvec(Dh, V), matvec(Ds, V)
    same(dh, (H * a * a, -H, -H * a, -H * a, Poly(0)))
    same(ds, (Poly(0), Poly(0), -J * a, J * a, Poly(0)))
    assert all(not dot(tangent, direction).terms for tangent in (V, Va, Vt) for direction in (dh, ds))
    r = matvec(M0, V)
    A, B = dot(V, r), dot(V, c)
    same((A, B), (data['A'], data['B']))
    same((A.derivative(4), A.derivative(5)), (2 * dot(Va, r), 2 * r[4]))
    same((B.derivative(4), B.derivative(5)), (dot(Va, c), c[4]))

    # X=3*(p+q)*c_w/r_w; theta=N_h/(H*c_w), phi=N_s/(2*a*J*c_w).
    N_h = c[4] * r[1] - c[1] * r[4]
    N_s = r[4] * (c[3] - c[2]) - c[4] * (r[3] - r[2])
    D = 2 * a * H * J * c[4]
    mass_numerators = []
    for layer, cells, base, direction in ((1, data['hard_cells'], hb, hd),
                                         (2, data['soft_cells'], sb, sd)):
        for (kind, ix), mass, coefficient in zip(cells, base, direction):
            numerator = D * mass + coefficient * (2 * a * J * N_h if layer == 1 else H * N_s)
            denominator = H * c[4] if layer == 1 else 2 * a * J * c[4]
            reduced_numerator = denominator * mass + coefficient * (N_h if layer == 1 else N_s)
            mass_numerators.append(dict(layer=layer, kind=kind, cell=ix, base=mass,
                                        coefficient=coefficient, numerator=numerator,
                                        reduced_numerator=reduced_numerator, denominator=denominator))

    radial = r[4] * B - c[4] * A
    angular = r[4] * dot(Va, c) - c[4] * dot(Va, r)
    Ga, Gt = data['Ga'], data['Gt']
    same((Gt,), (-2 * radial,))
    same((c[4] * Ga - dot(Va, c) * Gt,), (2 * B * angular,))
    residual = tuple(r[4] * ci - c[4] * ri for ci, ri in zip(c, r))
    # Decomposition modulo exactly the two compatibility equations.
    compatibility = (residual[0] + a * a * residual[1],
                     residual[2] + residual[3] - 2 * a * residual[1])
    same((compatibility[1],), (angular,))
    same((compatibility[0] + a * compatibility[1],), (radial,))
    cleared = tuple(2 * a * H * J * residual[i]
                    - 2 * a * J * N_h * dh[i] - H * N_s * ds[i] for i in range(5))
    same(cleared, (2 * a * H * J * compatibility[0], Poly(0),
                   a * H * J * compatibility[1], a * H * J * compatibility[1], Poly(0)))

    return dict(index=index, sign=sign, variables=('alpha', 'rho', 'p', 'q', 'a', 't'),
                V=V, Va=Va, Vt=Vt, M0=M0, Dh=Dh, Ds=Ds, dh=dh, ds=ds,
                charge=c, r=r, H=H, J=J, A=A, B=B, Ga=Ga, Gt=Gt,
                N_h=N_h, N_s=N_s, theta_denominator=H * c[4],
                phi_denominator=2 * a * J * c[4], mass_denominator=D,
                mass_numerators=mass_numerators, r_w=r[4],
                radial=radial, angular=angular, compatibility=compatibility,
                scale_bounds={'X': r[4] - 6 * size * c[4],
                              'z_and_u': r[4] - 6 * size * a * c[4],
                              'w': r[4] - 6 * size * t * c[4]},
                co_upper=2 * a * (p + q) + 2 * q - p - 3 * q * t,
                hard_base=hb, hard_direction=hd, soft_base=sb, soft_direction=sd)
