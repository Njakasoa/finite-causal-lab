"""Archive exact nonuniform witnesses and a strict balanced-class exclusion."""

import argparse
from fractions import Fraction as F
import json
import math
from pathlib import Path

from .search import witness

PAIRS = ((0, 1), (0, 2), (1, 2))


def propose_dual(counts, requirements):
    weights = [1/3]*3
    for _ in range(5000):
        logs = list(map(lambda d: math.log(float(d)), requirements))
        for (a, b), count in zip(PAIRS, counts):
            pair_mass = weights[a]+weights[b]
            for i in range(3):
                logs[i] += count*math.log(pair_mass if i in (a, b) else weights[i])
        following = [math.exp(value/3) for value in logs]
        total = sum(following)
        following = [value/total for value in following]
        change = max(abs(a-b) for a, b in zip(weights, following))
        weights = following
        if change < 1e-14:
            break
    numerators = [max(1, round(w*10000)) for w in weights]
    numerators[max(range(3), key=lambda i: numerators[i])] += 10000-sum(numerators)
    return numerators


def dual_strict(counts, requirements, weights):
    total = sum(weights)
    lhs, rhs = total**total, 1
    for d, w in zip(requirements, weights):
        lhs *= d.numerator**w
        rhs *= d.denominator**w * w**(3*w)
    for (a, b), count in zip(PAIRS, counts):
        for mass in (weights[a]+weights[b], weights[3-a-b]):
            lhs *= mass**(count*mass)
    return lhs > rhs


def build():
    source = json.loads(Path(__file__).with_name("search_results.json").read_text())
    cases = [{key: row[key] for key in ("preparation_index", "horizon", "best", "balanced_comparison",
                                       "exact_gain_over_comparison_witness")} for row in source["results"]]
    target = (F(1, 2), F(1, 4), F(1, 4))
    explicit = witness(target, (0, 0, 2), (F(1, 2), F(1, 2), F(4, 5)))
    threshold = F(explicit["overlap"])
    duals = []
    for counts in ((0, 1, 1), (1, 0, 1), (1, 1, 0)):
        for partial in range(3):
            requirements = list(target)
            requirements[partial] = threshold-sum(target[i] for i in range(3) if i != partial)
            weights = propose_dual(counts, requirements)
            if not dual_strict(counts, requirements, weights):
                raise ValueError("rounded entropy dual does not prove strict exclusion")
            duals.append({"counts": list(counts), "partial_label": partial,
                          "requirements": list(map(str, requirements)), "weight_numerators": weights})
    return {"schema": "nonuniform-witnesses-v1", "cases": cases,
            "balanced_exclusion": {"target": list(map(str, target)), "horizon": 3,
                                    "witness": explicit, "overlap_threshold": str(threshold),
                                    "dual_witnesses": duals,
                                    "scope": "all continuous emissions in the balanced two-cut partition class"},
            "scope": "finite witness verification plus entropy-dual balanced-class exclusion; no global continuous optimum claimed"}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    encoded = json.dumps(build(), indent=2, sort_keys=True)+"\n"
    if args.output:
        args.output.write_text(encoded)
    else:
        print(encoded, end="")
