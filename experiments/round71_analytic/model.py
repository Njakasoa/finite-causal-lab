"""Desingularized hard normal for card114-, a0=1, k=2 or3.

Variables: (z=r/l, q=1/r, a=u/X=z_contrast/X, zeta=theta/q, unused, t).
The returned reduced polynomials never contain the last two variables.
Only a scalar whose sign is proved in NR70 is divided; no energy inverse.
"""
from functools import lru_cache
from fractions import Fraction as F

from experiments.round62_pure_cube.universal_polynomial import Poly, variable
from experiments.round68_review.full_stationarity import mass_polynomials


def same(left, right):
    assert not (left-right).terms


def divide_monomial(poly, powers, factor=F(1)):
    assert factor
    assert all(all(a >= b for a, b in zip(key, powers)) for key in poly.terms)
    return Poly({tuple(a-b for a, b in zip(key, powers)): value/factor
                 for key, value in poly.terms.items()})


def t_parts(poly):
    assert all(key[5] <= 1 for key in poly.terms)
    return tuple(Poly({key[:5]+(0,): value for key, value in poly.terms.items() if key[5] == i})
                 for i in (0, 1))


@lru_cache(None)
def reconstruct(k):
    assert k in (2, 3)
    frozen = mass_polynomials(114, -1, 1, 0, 1)
    z, q, a, zeta, unused, t = map(variable, range(6))
    replacement = (z*q, 1-k*q, z*q, q, a, t)
    # A common positive factor 3*z*q^4 is removed from normal equations.
    normal_powers = (1, 4, 0, 0, 0, 0)
    def normal(poly):
        return divide_monomial(poly.substitute(replacement), normal_powers, F(3))
    nh = normal(frozen['N_h'])
    nh0, nht = t_parts(nh)
    D = -nht
    Ehard = normal(frozen['theta_denominator'])
    Esoft = normal(frozen['phi_denominator'])
    Fk = (1-7*z+z*z + q*(-2*(k+1)+(14*k+8)*z-2*(k+4)*z*z)
          + q*q*((k+1)**2-(k+1)*(7*k+1)*z+(k+1)*(k+7)*z*z))
    same(D, -2*(k+1)*Fk)
    same(Ehard, (z+1)*(2-z)*(3*k+1)*(1-(k+1)*q))
    same(Esoft, 2*a*(z+1)*(2*z-1)*(3*k+1)*(1-(k+1)*q))
    Tnum = nh0-Ehard*q*zeta
    same(D*nh0-D*Tnum, D*Ehard*q*zeta)
    reduced = {}
    for name in ('angular', 'radial'):
        base, slope = t_parts(normal(frozen[name]))
        cleared = D*base+slope*Tnum
        reduced[name] = divide_monomial(cleared, (0, 1, 0, 0, 0, 0))
    ns0, nst = t_parts(normal(frozen['N_s']))
    eta_numerator = divide_monomial(D*(ns0-Esoft)+nst*Tnum, (0, 1, 0, 0, 0, 0))
    eta_denominator = D*Esoft
    exposure = divide_monomial(D*(1+a-a*a)-Tnum, (0, 1, 0, 0, 0, 0))
    above_one = Tnum-D
    hard = {
        'hard_theta': zeta,
        'hard_cube001': 4*z-zeta,
        'hard_line20': 8*z-3*k-1-zeta,
        'hard_cube100': zeta-4*z+2*k,
        'hard_line10': zeta-8*z+4*k+2,
        'hard_cube010': 2-q*(2*k+zeta),
    }
    soft = {
        'soft_line01': 4*k*eta_denominator+eta_numerator,
        'soft_line10': -2*z*eta_denominator-eta_numerator,
        'soft_line11': (2*z-4*k)*eta_denominator-eta_numerator,
        'soft_line20': eta_denominator+q*eta_numerator,
    }
    r0, rt = t_parts(divide_monomial(frozen['r_scale'].substitute(replacement),
                                    (0, 2, 0, 0, 0, 0)))
    R = divide_monomial(D*r0+rt*Tnum, (0, 1, 0, 0, 0, 0))
    C = (3*k+1)*z*(1-(k+1)*q)
    scale = {
        'R': R,
        'scale_X': R-6*(z+1)*C*D,
        'scale_w': R-6*(z+1)*C*Tnum,
    }
    nonnegative = dict(hard, **soft, exposure=exposure, above_one=above_one, **scale)
    for poly in [D, Tnum, Ehard, Esoft, eta_numerator, eta_denominator,
                 *reduced.values(), *nonnegative.values()]:
        assert all(key[4] == key[5] == 0 for key in poly.terms)
    return dict(k=k, variables=('z', 'q', 'a', 'zeta', 'unused', 'unused'),
                positive_t_denominator=D, t_numerator=Tnum,
                hard_denominator=Ehard, soft_denominator=Esoft,
                angular=reduced['angular'], radial=reduced['radial'],
                eta_numerator=eta_numerator, eta_denominator=eta_denominator,
                exposure=exposure, above_one=above_one,
                nonnegative_polynomials=nonnegative, scale_R=R, scale_C=C,
                identities_verified=True)
