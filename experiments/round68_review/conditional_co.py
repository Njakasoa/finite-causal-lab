"""Exact Shigh conditional differences and their polynomial CO bounds."""
from experiments.round62_pure_cube.universal_polynomial import Poly, variable
from experiments.round68_review.full_stationarity import closed_layers, dot, same


def high_conditional(index, sign, eh, lh, order):
    """Return -Delta_R_soft/X=numerator/denominator and hard range [U,L]."""
    alpha, rho, p, q, a, t = map(variable, range(6))
    rhs = rho + sign * q
    if index == 54:
        numerator, denominator = (1 - a) * alpha, 1 - rhs
    elif index == 55:
        numerator, denominator = (1 - a) * (1 - alpha), rhs
    elif index == 114:
        numerator, denominator = alpha, 1 - rhs
    else:
        assert index == 115
        numerator, denominator = a * rhs + (1 - a) * (1 - alpha), rhs
    lower, upper = (1, 2) if order > 0 and (eh, lh) != (1, 1) else (0, 1)
    return dict(numerator=numerator, denominator=denominator,
                hard_negative_difference_interval=(lower, upper))


def high_bounds(data):
    """Necessary polynomial lower/upper bounds on the CO Shigh equation."""
    index, sign = data['index'], data['sign']
    eh, lh, order = data['context']
    alpha, rho, p, q, a, t = map(variable, range(6))
    S, C, R = p + q, data['c_scale'], data['r_scale']
    info = high_conditional(index, sign, eh, lh, order)
    n, d = info['numerator'], info['denominator']
    U, L = info['hard_negative_difference_interval']
    lower = S * C * ((6 * p * t + L * (2 * q - p)) * d + 2 * (2 * p - q) * n) - p * R * d
    upper = p * R * d - S * C * ((6 * p * t + U * (2 * q - p)) * d + 2 * (2 * p - q) * n)
    return dict(lower=lower, upper=upper, **info)


def a_low_conditional(index, sign):
    """Exact -Delta_R_soft/X for the A-low contrast, with positive denominator."""
    alpha, rho, p, q, a, t = map(variable, range(6))
    rhs = rho + sign * q
    if index == 54:
        numerator, denominator = a * (1 - alpha) + t * rhs, 1 - alpha
    elif index == 55:
        numerator, denominator = a * alpha + t * (1 - rhs), alpha
    elif index == 114:
        numerator, denominator = t * rhs, 1 - alpha
    else:
        assert index == 115
        numerator, denominator = t * (1 - rhs) + a * (alpha + rhs - 1), alpha
    return dict(numerator=numerator, denominator=denominator)


def a_low_bound(data):
    """CO upper bound, using the hard-layer ordering Delta_R_hard<=0."""
    alpha, rho, p, q, a, t = map(variable, range(6))
    info = a_low_conditional(data['index'], data['sign'])
    n, d = info['numerator'], info['denominator']
    upper = q * d * data['r_scale'] - (p + q) * data['c_scale'] * (6 * q * d + (2 * p - q) * n)
    return dict(upper=upper, **info)


def check_conditional_identities(data):
    """Verify the exact differences from sums of the closed masses."""
    index, sign = data['index'], data['sign']
    eh, lh, order = data['context']
    alpha, rho, p, q, a, t = map(variable, range(6))
    rhs = rho + sign * q
    layers = closed_layers(index, sign, eh, lh, order)
    soft_cells, soft_base, _, _ = layers[1]
    marked, unmarked = Poly(0), Poly(0)
    marked_mass, unmarked_mass = Poly(0), Poly(0)
    for (kind, cell), mass in zip(soft_cells, soft_base):
        if kind != 'cube':
            continue
        I, J, K = cell
        # The common y drops from both conditional means.
        companion = I * a + J
        if K:
            marked += mass * companion
            marked_mass += mass
        else:
            unmarked += mass * companion
            unmarked_mass += mass
    same((marked_mass, unmarked_mass), (2 * rhs, 2 * (1 - rhs)))
    info = high_conditional(index, sign, eh, lh, order)
    n, d = info['numerator'], info['denominator']
    same((d * (marked * (1 - rhs) - unmarked * rhs),),
         (-2 * rhs * (1 - rhs) * n,))

    # A low appears once in each soft cube, with mark J.  Its companions
    # have values y+I*a+K*t; the common y cancels as before.
    marked, unmarked = Poly(0), Poly(0)
    marked_mass, unmarked_mass = Poly(0), Poly(0)
    for (kind, cell), mass in zip(soft_cells, soft_base):
        if kind == 'cube':
            I, J, K = cell
            companion = I * a + K * t
            if J:
                marked += mass * companion
                marked_mass += mass
            else:
                unmarked += mass * companion
                unmarked_mass += mass
    same((marked_mass, unmarked_mass), (2 * alpha, 2 * (1 - alpha)))
    low_info = a_low_conditional(index, sign)
    low_n, low_d = low_info['numerator'], low_info['denominator']
    same((low_d * (marked * (1 - alpha) - unmarked * alpha),),
         (-2 * alpha * (1 - alpha) * low_n,))
    low_probe = (Poly(1), alpha, Poly(0), Poly(0), Poly(0))
    same((dot(low_probe, data['charge']),), (6 * q * alpha * (1 - alpha),))
    same((dot(low_probe, data['dh']), dot(low_probe, data['ds'])),
         (data['H'] * (eh + a * a - alpha), Poly(0)))

    # The hard difference is affine in the actual theta.  Verify its
    # constant and theta coefficients without dividing by a population.
    hard_cells, hard_base, hard_direction, _ = layers[0]
    pair = rhs if lh else 1 - rhs
    other = hard_cells[-1][1][0]
    nu = 4 * alpha - (2 - 2 * rho - 2 * (alpha - sign * p))
    for masses, theta_coefficient in ((hard_base, 0), (hard_direction, 1)):
        marked, unmarked = Poly(0), Poly(0)
        for (kind, cell), mass in zip(hard_cells, masses):
            if kind == 'line':
                nline, L = cell
                if L:
                    marked += mass * nline
                else:
                    unmarked += mass * nline
        expected = (2 * lh - 1) * (nu - other if not theta_coefficient else Poly(-1))
        same((pair * (marked * (1 - rhs) - unmarked * rhs),),
             (rhs * (1 - rhs) * expected,))

    # Direct covector of the complete equations for the physical Shigh
    # contrast.  Its positive charge is not the Vt scale covector's charge.
    probe = (Poly(0), rhs, Poly(0), Poly(0), Poly(1))
    same((dot(probe, data['charge']),), (3 * p * rhs * (1 - rhs),))
    same((dot(probe, data['dh']), dot(probe, data['ds'])),
         (data['H'] * (lh - rhs), Poly(0)))
    S = p + q
    expected = (18 * S * p * rhs * (1 - rhs) * t * pair * d
                + 3 * S * rhs * (1 - rhs) * (2 * q - p) * (2 * lh - 1) * (other - nu) * d
                + 6 * S * rhs * (1 - rhs) * (2 * p - q) * n * pair)
    same((pair * d * dot(probe, data['r']),), (expected,))

    # Complete A-low CO equation.  Pool the two symmetric A modes; there
    # are four alpha marked slots in the hard layer, not two alpha.
    hard_low_delta = []
    y = eh + lh * t - a * a
    for masses, homogeneous in ((hard_base, False), (hard_direction, True)):
        marked, unmarked = Poly(0), Poly(0)
        count1, count0 = Poly(0), Poly(0)
        for (kind, cell), mass in zip(hard_cells, masses):
            if kind == 'cube':
                I, J, K = cell
                companion = y + (J + K) * a
                marked += mass * I * companion
                unmarked += mass * (1 - I) * companion
                count1 += mass * I
                count0 += mass * (1 - I)
            else:
                nline, L = cell
                marked += mass * nline * (nline - 1 + L * t)
                unmarked += mass * (2 - nline) * (nline + L * t)
                count1 += mass * nline
                count0 += mass * (2 - nline)
        same((count1, count0), ((Poly(0), Poly(0)) if homogeneous
                               else (4 * alpha, 4 * (1 - alpha))))
        hard_low_delta.append(marked * (1 - alpha) - unmarked * alpha)
    same((hard_low_delta[1],), (alpha - eh - a * a,))
    expected_low = (36 * S * q * alpha * (1 - alpha) * low_d
                    - 3 * S * (2 * q - p) * hard_low_delta[0] * low_d
                    + 6 * S * alpha * (1 - alpha) * (2 * p - q) * low_n)
    same((low_d * dot(low_probe, data['r']),), (expected_low,))
    return info
