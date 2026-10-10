"""Exact diagonal-path verification, independent of src and star generator.

Since the target has only diagonal support and all model rows are normalized,
TV is exactly one minus the capped sum of those diagonal probabilities.
"""

from fractions import Fraction as F
from hashlib import sha256
import json
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def probability(value):
    require(isinstance(value, str), "exact rational string required")
    value = F(value)
    require(0 <= value <= 1, "invalid probability")
    return value


def verify(path):
    raw = path.read_bytes()
    data = json.loads(raw)
    require(data["schema"] == "round2-star-feasible-v1", "wrong schema")
    require([(c["m"], c["horizon"]) for c in data["cases"]] ==
            [(m, t) for m in (2, 3) for t in (4, 5, 7)], "incomplete cases")
    results = []
    for case in data["cases"]:
        m, n, horizon = case["m"], case["n"], case["horizon"]
        require(n == m + 1, "wrong alphabet size")
        kernels = [[[[probability(value) for value in outcome] for outcome in row] for row in layer]
                   for layer in case["kernels"]]
        require(len(kernels) == horizon, "wrong horizon")
        for layer in kernels:
            require(len(layer) == m, "wrong states")
            for row in layer:
                require(len(row) == n and all(len(outcome) == m for outcome in row), "wrong dimensions")
                require(sum(sum(outcome) for outcome in row) == 1, "unnormalized row")
        counts = case["counts"]
        require(len(counts) == m and sum(counts) == horizon - 1 and max(counts)-min(counts) <= 1,
                "unbalanced or wrong counts")
        require(len(case["pair_schedule"]) == horizon - 1 and
                [case["pair_schedule"].count(i) for i in range(1, n)] == counts, "wrong schedule")
        biases = list(map(probability, case["biases"]))
        require(len(biases) == m and all(p > 0 for p in biases), "wrong biases")

        def path_sum(symbol, t=0, state=0):
            if t == horizon:
                return F(1)
            return sum((p * path_sum(symbol, t + 1, nxt)
                        for nxt, p in enumerate(kernels[t][state][symbol]) if p), F(0))

        diagonals = [path_sum(symbol) for symbol in range(n)]
        require(diagonals == list(map(F, case["diagonals"])), "wrong diagonal values")
        require(diagonals[1:] == [F(1, n)] * m, "full symbols not at target mass")
        rare = 1 - sum(1 / (n * p ** r) for p, r in zip(biases, counts))
        for p, r in zip(biases, counts):
            rare *= (1 - p) ** r
        require(diagonals[0] == rare, "wrong rare probability formula")
        error = 1 - sum(min(F(1, n), p) for p in diagonals)
        require(error == F(case["error"]), "wrong TV")
        lo, hi = F(case["static_alpha_lower"]), F(case["static_alpha_upper"])
        require(0 <= lo <= hi <= 1 and lo ** horizon <= F(1, 2) <= hi ** horizon, "bad static root bounds")
        elo, ehi = F(1, n) - F(2, n)*(1-lo)**horizon, F(1, n) - F(2, n)*(1-hi)**horizon
        require(elo == F(case["static_error_lower"]) and ehi == F(case["static_error_upper"]), "bad static error bounds")
        require(error < elo, "no strict comparison established")
        results.append({"m": m, "n": n, "horizon": horizon, "verified_error": str(error),
                        "error_decimal": float(error), "static_error_interval_decimal": [float(elo), float(ehi)],
                        "strictly_below_static_formula": True})
    return {"verified_cases": results, "certificate_sha256": sha256(raw).hexdigest(),
            "scope": "feasible exact HMMs and strict formula comparisons, not a numerical proof of global optimality"}


if __name__ == "__main__":
    print(json.dumps(verify(Path(__file__).with_name("star_certificates.json")), indent=2))
