#!/usr/bin/env python3
"""Exact leading terms at alpha=p=z*q,rho=1-k*q, using frozen full equations."""
import argparse
from fractions import Fraction as F
from math import comb
from pathlib import Path
import json
import signal

from experiments.round68_review.full_stationarity import mass_polynomials
from experiments.round62_pure_cube.universal_polynomial import Poly, variable


def expansion(poly, k):
    terms = {}
    for (ealpha, erho, ep, eq, ea, et), value in poly.terms.items():
        for j in range(erho+1):
            powers = (ealpha+ep, ealpha+ep+eq+j, ea, et)
            terms[powers] = terms.get(powers, F(0)) + value*comb(erho, j)*(-k)**j
    return {powers: value for powers, value in terms.items() if value}


def leading(terms):
    order = min(powers[1] for powers in terms)
    return order, {(ez, ea, et): value for (ez, eq, ea, et), value in terms.items() if eq == order}


def record(terms):
    return [{"powers": list(powers), "coefficient": str(value)}
            for powers, value in sorted(terms.items())]


def main():
    signal.alarm(540)
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("asymptotic.json"))
    args = parser.parse_args()
    model = mass_polynomials(114, -1, 1, 0, 1)
    fields = {key: model[key] for key in ["angular", "radial", "N_h", "N_s", "c_scale", "r_scale"]}
    fields.update({"mass_%s_%s_%s" % (item["layer"], item["kind"], ''.join(map(str, item["cell"]))):
                   item["reduced_numerator"] for item in model["mass_numerators"]})
    cases = []
    for k in (2, 3):
        rows = {}
        for name, poly in fields.items():
            order, terms = leading(expansion(poly, k))
            rows[name] = {"q_order": order, "leading_variables": ["z", "a", "t"],
                          "leading_terms": record(terms)}
        z, a, t = variable(0), variable(4), variable(5)
        nh_lead = 6*(k+1)*z*(z*z-7*z+1)*(t-1-a+a*a)
        expected = {"N_h": nh_lead, "angular": (2*a-3)*nh_lead,
                    "radial": (a*a-3*a-F(k+3, k+1))*nh_lead}
        for name, polynomial in expected.items():
            terms = {tuple([ez, 0, 0, 0, ea, et]): value
                     for (ez, ea, et), value in leading(expansion(fields[name], k))[1].items()}
            assert rows[name]["q_order"] == 4
            assert not (Poly(terms)-polynomial).terms
        cases.append({"k": k, "leading_factor_identities_verified": True, "rows": rows})
        print(json.dumps({"k": k, "status": "EXACT_LEADING_IDENTITIES_PASS",
                          "polynomials": len(rows), "leading_factor_identities_verified": True}))
    args.output.write_text(json.dumps({"status": "EXACT_EXPANSION_NO_UNIFORM_SIGN_CLAIM",
        "substitution": "alpha=p=z*q,rho=1-k*q; q->0; a,t fixed", "cases": cases}, indent=2) + "\n")


if __name__ == "__main__":
    main()
