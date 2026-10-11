#!/usr/bin/env python3
"""Search-free exact certificate for a negative hard normal slope, k=2,3."""
import argparse
from fractions import Fraction as F
from math import comb
from pathlib import Path
import json
import signal

try:
    from .check import Poly
except ImportError:
    from check import Poly


def slope_polynomials(k):
    assert k in (2, 3)
    z = Poly((0, 1))
    return (1-7*z+z*z,
            -2*(k+1)+(14*k+8)*z-2*(k+4)*z*z,
            (k+1)**2-(k+1)*(7*k+1)*z+(k+1)*(k+7)*z*z)


def normal_t_derivative(k, z, q):
    """d_t N_h at alpha=p=z*q,rho=1-k*q; actual frozen68 normalization."""
    z, q = F(z), F(q)
    fields = slope_polynomials(k)
    fk = sum(poly.at(z)*q**i for i, poly in enumerate(fields))
    return 6*(k+1)*z*q**4*fk


def interval_bernstein(poly, low, high, degree):
    assert len(poly)-1 <= degree
    power = [sum(poly[j]*comb(j, i)*low**(j-i)*(high-low)**i
                 for j in range(i, len(poly))) for i in range(degree+1)]
    return [sum(power[j]*F(comb(i, j), comb(degree, j)) for j in range(i+1))
            for i in range(degree+1)]


def inverse_bernstein(coefficients, low, high):
    """Independent inverse conversion through forward differences."""
    degree = len(coefficients)-1
    differences = list(coefficients)
    unit_powers = []
    for j in range(degree+1):
        unit_powers.append(differences[0]*comb(degree, j))
        differences = [differences[i+1]-differences[i] for i in range(len(differences)-1)]
    x = Poly((-low/(high-low), 1/(high-low)))
    return sum(value*x**j for j, value in enumerate(unit_powers))


def certificate(k):
    z = Poly((0, 1))
    f0, f1, f2 = slope_polynomials(k)
    # Scalar moment contraction, independently of any historical model import.
    # rhs=1-(k+1)q, r_y,t=2*rhs*(p^2-7pq+q^2),
    # r_w,t=18*S*p*rhs-(18p^2+2S^2)*rhs^2,
    # C=(3k+1)pq*rhs and charge_y=2pq.
    moment_factor = (3*k+1)*(z*z-7*z+1) + 18*z*z + 2*(z+1)**2
    raw = [2*z*moment_factor-36*z*z*(z+1),
           -4*(k+1)*z*moment_factor+36*(k+1)*z*z*(z+1),
           2*(k+1)**2*z*moment_factor]
    assert raw == [6*(k+1)*z*poly for poly in (f0, f1, f2)]
    L = 4*k-2*z
    # -L^2 F(z,v/L), first in powers of v, then degree2 Bernstein.
    power_rows = [-f0*L*L, -f1*L, -f2]
    v_rows = [power_rows[0], power_rows[0]+power_rows[1]/2,
              sum(power_rows)]
    low, high = F(3*k+1, 8), F(2)
    coeffs = [interval_bernstein(row, low, high, 4) for row in v_rows]
    for row, values in zip(v_rows, coeffs):
        assert inverse_bernstein(values, low, high) == row
        assert all(value > 0 for value in values)
    # Also invert the v conversion; this checks the full tensor identity.
    assert v_rows[0] == power_rows[0]
    assert 2*(v_rows[1]-v_rows[0]) == power_rows[1]
    assert v_rows[2]-2*v_rows[1]+v_rows[0] == power_rows[2]
    return {"k": k, "z_interval": [str(low), str(high)],
            "v_interval": ["0", "1"], "v_definition": "v=q*(4*k-2*z)",
            "polynomial": "-(4*k-2*z)^2*Fk(z,v/(4*k-2*z))",
            "bernstein_degrees": {"z": 4, "v": 2},
            "coefficients_by_v_then_z": [[str(value) for value in row] for row in coeffs],
            "minimum_coefficient": str(min(value for row in coeffs for value in row)),
            "scalar_moment_identity": True, "inverse_tensor_identity": True,
            "historical_model_imported": False}


def main():
    signal.alarm(540)
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("normal_verification.json"))
    args = parser.parse_args()
    cases = [certificate(k) for k in (2, 3)]
    report = {"status": "PASS_EXACT_NEGATIVE_NORMAL_SLOPE_K2_K3", "cases": cases,
              "strict_positive_coefficients": 30,
              "scope": "114-,a0=1,k=2 or3,marginal domain; no energetic exclusion",
              "reconstruction": "t=(N_h(t=0)-H*C*q*zeta)/(-d_t_N_h), theta=q*zeta",
              "denominator_strict_positive": True, "singular_energy_matrices_excluded": False}
    args.output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps({"status": report["status"], "strict_positive_coefficients": 30,
                      "minima": [case["minimum_coefficient"] for case in cases]}))


if __name__ == "__main__":
    main()
