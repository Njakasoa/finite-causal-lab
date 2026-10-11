#!/usr/bin/env python3
"""Exact sparse substitution alpha=p,rho=1-k*q in the frozen resultant Q."""
import argparse
from fractions import Fraction as F
from pathlib import Path
from math import comb
from hashlib import sha256
import json
import signal

try:
    from .check import Poly
except ImportError:
    from check import Poly


ROOT = Path(__file__).resolve().parents[2]


def clean(terms):
    return {powers: value for powers, value in terms.items() if value}


def substitute(row, k):
    terms = {}
    for term in row["quotient"]:
        alpha, rho, p, q, a, t = term["powers"]
        assert t == 0
        value = F(term["coefficient"])
        for j in range(rho + 1):
            powers = (alpha+p, q+j, a)
            terms[powers] = terms.get(powers, F(0)) + value*comb(rho, j)*(-k)**j
    return clean(terms)


def evaluate(terms, values):
    return sum(value * values[0]**powers[0] * values[1]**powers[1]
               * values[2]**powers[2] for powers, value in terms.items())


def raw_evaluate(row, alpha, rho, p, q, a):
    values = (alpha, rho, p, q, a, F(0))
    answer = F(0)
    for term in row["quotient"]:
        value = F(term["coefficient"])
        for x, power in zip(values, term["powers"]):
            value *= x**power
        answer += value
    return answer


def serialize(terms):
    return [{"powers": list(powers), "coefficient": str(value)}
            for powers, value in sorted(terms.items())]


def main():
    signal.alarm(540)
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("quotient_reduction.json"))
    args = parser.parse_args()
    source = ROOT / "experiments/round69_construct/resultants.json"
    data = json.loads(source.read_text())
    row = next(item for item in data["rows"] if (item["index"], item["sign"]) == (114, -1))
    cases = []
    for k in (1, 2, 3, 4):
        terms = substitute(row, k)
        common = tuple(min(powers[i] for powers in terms) for i in range(3))
        quotient = {tuple(powers[i]-common[i] for i in range(3)): value
                    for powers, value in terms.items()}
        # p=z*q, with z=r/l. This is an exact polynomial substitution.
        ratio = clean({})
        for (ep, eq, ea), value in terms.items():
            powers = (ep, ep+eq, ea)
            ratio[powers] = ratio.get(powers, F(0)) + value
        ratio = clean(ratio)
        qfactor = min(powers[1] for powers in ratio)
        ratio = {(powers[0], powers[1]-qfactor, powers[2]): value
                 for powers, value in ratio.items()}
        grouped = {}
        for (ep, eq, ea), value in quotient.items():
            grouped.setdefault(str(ea), []).append({"powers": [ep, eq], "coefficient": str(value)})
        # Small independent evaluation checks validate input/order, not a universal sign.
        for p, q, a in [(F(1, 7), F(1, 10), F(3, 4)),
                        (F(1, 19), F(1, 31), F(5, 7))]:
            assert evaluate(terms, (p, q, a)) == raw_evaluate(row, p, 1-k*q, p, q, a)
        case = {"k": k, "variables": ["p", "q", "a"], "terms": len(terms),
                "common_monomial": list(common), "remaining_terms": serialize(quotient),
                "grouped_by_a_power": grouped, "ratio_variables": ["z=r/l", "q", "a"],
                "ratio_q_factor": qfactor, "ratio_terms": serialize(ratio),
                "remaining_coordinate_degrees": [max(e[i] for e in quotient) for i in range(3)],
                "remaining_total_pq_degree": max(e[0]+e[1] for e in quotient)}
        if k in (2, 3):
            z = Poly((0, 1))
            leading = Poly([sum(value for (ez, eq, ea), value in ratio.items()
                                if ez == exponent and eq == 0)
                            for exponent in range(7)])
            if k == 2:
                cubic = 10*z**3-93*z*z+171*z-23
                factored = 2*z*(z-1)*cubic
                p, q, a = F(7, 800), F(1, 100), F(999, 1000)
            else:
                cubic = 4*z**3-39*z*z+81*z-11
                factored = 2*z*(3*z-4)*cubic
                p, q, a = F(5, 2432), F(1, 608), F(999999, 1000000)
            assert leading == factored
            low, high = F(3*k+1, 8), F(2)
            affine = [sum(cubic[j]*comb(j, i)*low**(j-i)*(high-low)**i
                          for j in range(i, len(cubic))) for i in range(4)]
            bernstein = [sum(affine[j]*F(comb(i, j), comb(3, j)) for j in range(i+1))
                         for i in range(4)]
            assert all(value > 0 for value in bernstein)
            value = evaluate(terms, (p, q, a))
            assert value < 0 and F(1, 2) <= a < 1
            assert 8*p == (3*k+1)*q
            assert (2*k+1)*q-2*p >= 0 and 1+2*p-4*k*q >= 0
            assert F(1, 3) >= p > 0 and F(1, k+2) >= q > 0
            assert 2*p > q and 2*q > p
            case["leading_q0_a1"] = {"z_coefficients": [str(x) for x in leading],
                "factorization": "2*z*(z-1)*(10*z^3-93*z^2+171*z-23)" if k == 2 else
                    "2*z*(3*z-4)*(4*z^3-39*z^2+81*z-11)",
                "cubic_bernstein": [str(x) for x in bernstein],
                "cubic_strict_positive_on_z_interval": True}
            case["relaxed_counterexample"] = {"alpha": str(p), "rho": str(1-k*q),
                "p": str(p), "q": str(q), "a": str(a), "Q": str(value),
                "l_not_integer": p.numerator != 1,
                "on_margin_boundary_U0": True, "energetic_candidate": False}
        cases.append(case)
        print(json.dumps({key: case[key] for key in ["k", "terms", "common_monomial",
              "remaining_coordinate_degrees", "remaining_total_pq_degree", "ratio_q_factor"]}))
    report = {"status": "EXACT_SUBSTITUTION_NO_SIGN_CLAIM", "source": str(source.relative_to(ROOT)),
              "source_sha256": sha256(source.read_bytes()).hexdigest(), "cases": cases}
    args.output.write_text(json.dumps(report, indent=2) + "\n")


if __name__ == "__main__":
    main()
