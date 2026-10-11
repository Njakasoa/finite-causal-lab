"""Exact rational ST region and positive denominator substitution.

Six-variable input is frozen45: (alpha,rho,p,q,lambda,nu). The returned
fifth coordinate is Z, with the sixth identically zero. No inverse or C.
"""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'experiments/round45_planar'))
from planar_model import constant, variable, plus, scaled, times, divide_linear, build


def power(poly, exponent):
    result = constant(1)
    for _ in range(exponent):
        result = times(result, poly)
    return result


def boundary(name):
    p, q, z = variable(2), variable(3), variable(4)
    total = plus(p, q)
    ratio_den = plus(p, scaled(q, 4))
    three_q = scaled(q, 3)
    if name == 'zero':
        return {}, constant(1), plus(total, times(plus(scaled(q, 2), scaled(p, -1)), z)), three_q
    if name == 'diagonal':
        numerator = plus(total, scaled(times(q, z), 3))
        return numerator, ratio_den, numerator, ratio_den
    if name == 'stationarity':
        return (times(total, plus(constant(1), scaled(z, -1))), ratio_den,
                times(total, plus(three_q, times(total, z))), times(three_q, ratio_den))
    raise ValueError(name)


def substitute(poly, name):
    ln, ld, nn, nd = boundary(name)
    a = max(key[4] for key in poly)
    b = max(key[5] for key in poly)
    if not ln:
        a = 0
    lp = [power(ln, i) for i in range(a + 1)]
    ldp = [power(ld, i) for i in range(a + 1)]
    np = [power(nn, i) for i in range(b + 1)]
    ndp = [power(nd, i) for i in range(b + 1)]
    out = {}
    for key, value in poly.items():
        if not ln and key[4]:
            continue
        monomial = {key[:4] + (0, 0): value}
        out = plus(out, times(monomial, lp[key[4]], ldp[a - key[4]], np[key[5]], ndp[b - key[5]]))
    assert all(key[5] == 0 for key in out)
    # Retain all Z factors because endpoint strictness has its own contract.
    monomial = tuple(min(key[i] for key in out) if i in (2, 3) else 0 for i in range(6))
    out = {tuple(key[i] - monomial[i] for i in range(6)): value for key, value in out.items()}
    removed = []
    for label, first, second in [('p+q', 1, 1), ('p+4q', 1, 4)]:
        while True:
            quotient, remainder = divide_linear(out, 2, 3, first, second)
            if remainder:
                break
            out = quotient
            removed.append(label)
    return {key[:5]: value for key, value in out.items()}, {
        'lambda_denominator_power': a, 'nu_denominator_power': b,
        'removed_positive_monomial': list(monomial), 'removed_positive_linear_factors': removed}


def obstruction(s, triangle, target):
    model = build(s, triangle)
    if target == 'theta':
        return scaled(model['forms']['upper_alphaS'], -1)
    if target == 'eta':
        shape = (constant(1), plus(constant(1), scaled(times(variable(4), variable(5)), -1)),
                 variable(4), variable(5), constant(1))
        psi_w = plus(*(times(model['M'][4][j], shape[j]) for j in range(5)))
        eta = plus(times(model['b'][4], model['gamma']), scaled(times(model['beta'], psi_w), -1), scaled(model['Theta'], -1))
        assert all(key[4] <= 1 for key in eta)
        return scaled(eta, -1)
    raise ValueError(target)
