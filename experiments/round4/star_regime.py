"""Bounded search for rational certificates selecting the long-horizon star class.

Floating point proposes emission parameters only. Every acceptance comparison
uses Fractions and exact powers. Universal implications require the analytical
lemmas in proofs/long_horizon_star.md; this is not a formal proof of those lemmas.
"""

import argparse
from fractions import Fraction as F
import json
import math
from pathlib import Path
import time


def propose(n, m, cuts):
    counts = [cuts//m+(j < cuts % m) for j in range(m)]

    def bias(r, multiplier):
        if not r:
            return 1.0
        lo, hi = 0.0, 1.0
        for _ in range(64):
            mid = (lo+hi)/2
            if mid+multiplier*mid**(r+1) > 1:
                hi = mid
            else:
                lo = mid
        return (lo+hi)/2

    lo, hi = 0.0, float(n-m)
    for _ in range(64):
        multiplier = (lo+hi)/2
        biases = [bias(r, multiplier) for r in counts]
        if multiplier+sum(p**(-r) for p, r in zip(biases, counts)) > n:
            hi = multiplier
        else:
            lo = multiplier
    biases = [bias(r, (lo+hi)/2) for r in counts]
    denominator = 10**9
    exact = [F(math.ceil(p*denominator), denominator) for p in biases]
    return counts, exact


def root_bracket(value, degree, steps=80):
    lo, hi = F(0), F(1)
    for _ in range(steps):
        mid = (lo+hi)/2
        if mid**degree <= value:
            lo = mid
        else:
            hi = mid
    return lo, hi


def attempt(n, m, cuts):
    if (m+1)**(m+1)*4**cuts <= n**(m+1):
        return None, "full-diagonal exclusion criterion is not strict"
    admissible = []
    j = 1
    while 4**j*m**m < n**m:
        admissible.append(j)
        j += 1
    if admissible and cuts <= max(admissible):
        return None, "not enough cuts for every positive rare/full factor"
    counts, biases = propose(n, m, cuts)
    initial_full = [F(1, n)/p**r for p, r in zip(biases, counts)]
    initial_rare = 1-sum(initial_full)
    rare = initial_rare
    for p, r in zip(biases, counts):
        rare *= (1-p)**r
    if initial_rare <= 0 or rare <= 0:
        return None, "rounded star witness has no positive rare mass"
    comparisons = []
    for j in admissible:
        degree = cuts-j
        radicand = F(4**j*m**m, n**m)
        lower, upper = root_bracket(radicand, degree)
        if rare <= (1-lower)**degree:
            return None, f"chosen rational witness does not beat J={j} bound"
        comparisons.append({"J": j, "L": degree, "c": str(radicand),
                            "root_lower": str(lower), "root_upper": str(upper), "bisection_steps": 80})
    schedule = [j for j, r in enumerate(counts) for _ in range(r)]
    return {"n": n, "m": m, "N": cuts, "horizon": cuts+1, "actions": [0],
            "preparation": "one fixed preparation; fresh local randomness only",
            "persistent_states": list(range(m)), "external_clock": True,
            "pair_schedule": schedule, "counts": counts,
            "full_emission_probabilities": list(map(str, biases)),
            "initial_symbol_probabilities": list(map(str, [initial_rare]+initial_full)),
            "rare_diagonal_probability": str(rare), "full_diagonal_probabilities": [str(F(1, n))]*m,
            "overlap": str(F(m, n)+rare), "distance": str(1-F(m, n)-rare),
            "full_exclusion_left": (m+1)**(m+1)*4**cuts, "full_exclusion_right": n**(m+1),
            "admissible_J": admissible, "excluded_next_J": j if not admissible else max(admissible)+1,
            "comparisons": comparisons}, "certified"


def build():
    cases = []
    for n, m in ((5, 2), (8, 2), (12, 2), (8, 3)):
        earlier = []
        for cuts in range(1, 201):
            case, status = attempt(n, m, cuts)
            if case is not None:
                case["earlier_attempts"] = earlier
                cases.append(case)
                break
            earlier.append({"N": cuts, "status": status})
        else:
            raise ValueError(f"no certificate found within N<=200 for {(n, m)}")
    return {"schema": "long-horizon-star-regime-v1", "cases": cases,
            "search": {"max_cuts": 200, "workers": 1, "random_seed": None,
                       "proposal": "deterministic nested scalar bisection, round probabilities upward to denominator 10^9"},
            "scope": "conditional star-class selection using analytical lemmas; not a compiled global proof or certified algebraic optimum",
            "first_horizon_scope": "first successful witness in this bounded search; no minimal-horizon theorem",
            "theorem_reference": "proofs/long_horizon_star.md"}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    start = time.monotonic()
    data = build()
    encoded = json.dumps(data, indent=2, sort_keys=True)+"\n"
    if args.output:
        args.output.write_text(encoded)
        print(json.dumps({"cases": [{"n": c["n"], "m": c["m"], "N": c["N"]} for c in data["cases"]],
                          "elapsed_seconds": time.monotonic()-start}))
    else:
        print(encoded, end="")
