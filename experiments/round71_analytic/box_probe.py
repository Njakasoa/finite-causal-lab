"""Exact exploratory sign multipliers on the normal-coordinate box.

This is a bounded discovery tool, not a universal exclusion by itself.
The physical zeta interval is split at every lower/upper-envelope switch.
"""
from fractions import Fraction as F
from math import comb
from pathlib import Path
import argparse
import json
import signal

from experiments.round62_pure_cube.universal_polynomial import Poly, variable
from experiments.round67_co.full_mass_probe import discover
from .model import reconstruct

HERE = Path(__file__).resolve().parent


def segments(k):
    z = variable(0)
    if k == 2:
        return [(F(7, 8), F(1), Poly(0), 8*z-7),
                (F(1), F(3, 2), 4*z-4, 8*z-7),
                (F(3, 2), F(7, 4), 8*z-10, 8*z-7),
                (F(7, 4), F(2), 8*z-10, 4*z)]
    assert k == 3
    return [(F(5, 4), F(3, 2), Poly(0), 8*z-10),
            (F(3, 2), F(2), 4*z-6, 8*z-10)]


def box_transform(poly, k, segment, qdegree):
    z, v, aa, uu, _, unused = map(variable, range(6))
    L = 4*k-2*z
    powers = [Poly(1)]
    for _ in range(qdegree):
        powers.append(powers[-1]*L)
    out = Poly(0)
    for key, value in poly.terms.items():
        term_key = list(key)
        term_key[1] = 0
        out += Poly({tuple(term_key): value}) * v**key[1] * powers[qdegree-key[1]]
    lo, hi, lower, upper = segment
    # zeta bounds still use the original z at the first substitution.
    out = out.substitute((z, v, aa, lower+(upper-lower)*uu, Poly(0), Poly(0)))
    return out.substitute((lo+(hi-lo)*z, v, (1+aa)/2, uu, Poly(0), Poly(0)))


def tensor_bernstein(poly, degrees):
    values = {key[:4]: value for key, value in poly.terms.items()}
    assert all(key[4] == key[5] == 0 for key in poly.terms)
    for axis, degree in enumerate(degrees):
        out = {}
        for key, value in values.items():
            power = key[axis]
            assert power <= degree
            denominator = comb(degree, power)
            for index in range(power, degree+1):
                target = list(key)
                target[axis] = index
                target = tuple(target)
                out[target] = out.get(target, F(0))+value*F(comb(index, power), denominator)
        values = {key: value for key, value in out.items() if value}
    return values


def main():
    signal.alarm(540)
    ap = argparse.ArgumentParser()
    ap.add_argument('--k', type=int, choices=(2, 3), required=True)
    ap.add_argument('--segment', type=int)
    ap.add_argument('--output', type=Path)
    args = ap.parse_args()
    data = reconstruct(args.k)
    names = list(data['nonnegative_polynomials'])
    polys = [data['angular'], data['radial']]+list(data['nonnegative_polynomials'].values())
    qdegree = max(key[1] for poly in polys for key in poly.terms)
    rows = []
    path = args.output or HERE/f'normal_box_k{args.k}.json'
    for number, segment in enumerate(segments(args.k)):
        if args.segment is not None and args.segment != number:
            continue
        transformed = [box_transform(poly, args.k, segment, qdegree) for poly in polys]
        degrees = tuple(max(key[i] for poly in transformed for key in poly.terms) for i in range(4))
        values = [tensor_bernstein(poly, degrees) for poly in transformed]
        attempts = []
        for orientation in (1, -1):
            result, combined = discover(values, orientation)
            attempts.append(result)
            if result['feasible']:
                # A successful coefficient witness still requires a face audit.
                result['minimum'] = min(combined.values())
                break
        rows.append(dict(number=number, z_interval=[segment[0], segment[1]],
                         degrees=degrees, attempts=attempts))
        path.write_text(json.dumps(dict(status='NORMAL_BOX_EXACT_DIAGNOSTIC_ONLY', k=args.k,
                                       common_positive_factor=f'(4*k-2*z)^{qdegree}',
                                       nonnegative_polynomials=names, rows=rows), indent=2, default=str)+'\n')
        print(args.k, number, degrees, [(r['feasible'], r.get('reason')) for r in attempts], flush=True)


if __name__ == '__main__':
    main()
