"""Independent exact checker for finite witnesses of theorem GH.

Imports neither the generator nor src. This checks rational models, margins,
root signs, and bounds; it is not a compiled proof of the universal theorem.
"""

import argparse
from fractions import Fraction as F
from hashlib import sha256
import json
from math import prod
from pathlib import Path


SCHEMA = "integer-margin-horizon-models-v1"
SCOPE = ("Exact rational finite-state witnesses, root brackets and scalar "
         "upper bounds. Universal minimax upper bounds and real optimality "
         "rely on the analytical theorem general_horizon_integer_margins.md; "
         "these finite instances do not prove that theorem. Complete transcript "
         "laws and adaptive-policy trees are not enumerated.")
CONTRACT = {
    "action_before_observation": True,
    "all_preparations_and_policies": True,
    "external_clock": True,
    "hidden_persistent_seed": False,
    "shared_encoder_and_kernels": True,
    "counted_memory": "states before and after every emission",
    "actions": "integers modulo labels",
    "output_rule": "(proposal+action)%labels",
    "target_rule": "(preparation+action)%labels",
    "initial_state_rule": "rows[preparation][0]",
    "next_state_rule": "rows[proposal][time+1]; current state at final time",
}
CASE_FIELDS = ("labels", "states", "horizon", "arithmetic", "rows", "layers",
               "root_interval", "root_values", "z", "weights", "block_masses",
               "encoder_states", "kernels", "successes", "minimum_success",
               "scalar_value", "upper_bound_success", "success_gap")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def fields(value, expected):
    require(type(value) is dict and set(value) == set(expected), "incorrect fields")


def rational(value):
    require(type(value) is str, "rational must be a canonical string")
    try:
        result = F(value)
    except (ValueError, ZeroDivisionError) as error:
        raise ValueError("invalid rational") from error
    require(str(result) == value, "noncanonical rational")
    return result


def vector(value, length):
    require(type(value) is list and len(value) == length, "incorrect vector length")
    return value


def exact_json(value):
    require(type(value) in (dict, list, str, int), "inexact or unsupported JSON type")
    if type(value) is dict:
        require(all(type(key) is str for key in value), "nonstring key")
        for item in value.values():
            exact_json(item)
    elif type(value) is list:
        for item in value:
            exact_json(item)


def parameters(n, m, horizon):
    require(all(type(v) is int for v in (n, m, horizon)), "noninteger parameters")
    require(m >= 2 and n > m and horizon >= 2, "nondegenerate parameters required")
    q, r = divmod(n, m)
    require(0 < r < m, "nonzero remainder required")
    low = m-r
    k, b = divmod(horizon*r*(q+1), n)
    a = n-b
    require((k*a) % (horizon*r) == 0 and ((horizon-k)*a) % (horizon*low) == 0,
            "integer attainment divisibility fails")
    return {"q": q, "r": r, "l": low, "k": k, "a": a, "b": b}


def verify_case(case, bits):
    exact_json(case)
    fields(case, CASE_FIELDS)
    n, m, horizon = (case[key] for key in ("labels", "states", "horizon"))
    p = parameters(n, m, horizon)
    require(case["arithmetic"] == p, "incorrect arithmetic")
    q, r, low, k, a, b = (p[key] for key in ("q", "r", "l", "k", "a", "b"))
    rows = vector(case["rows"], n)
    for row in rows:
        vector(row, horizon)
        require(all(type(state) is int and 0 <= state < m for state in row),
                "state outside counted memory")
    layers = [sum(state >= low for state in row) for row in rows]
    require(case["layers"] == layers, "incorrect layer labels")
    require(all(layer in (k, k+1) for layer in layers)
            and layers.count(k) == a and layers.count(k+1) == b, "incorrect layer support")
    blocks = [[[i for i in range(n) if rows[i][t] == s] for s in range(m)]
              for t in range(horizon)]
    for partition in blocks:
        for s, block in enumerate(partition):
            require(len(block) == q+int(s >= low), "unbalanced margin")
            for layer, mass in ((k, a), (k+1, b)):
                expected = F(layer*mass, horizon*r) if s >= low else F((horizon-layer)*mass, horizon*low)
                require(sum(layers[i] == layer for i in block) == expected,
                        "incorrect layer degree")

    def polynomial(z):
        # Derive the numerator of f'(z), divided by z^(k-1),
        # instead of calling the builder's expanded expression.
        numerator = a+b*z
        derivative = k*a+(k+1)*b*z
        return derivative*(low+r*z**horizon)-horizon*r*z**horizon*numerator

    lo, hi = map(rational, vector(case["root_interval"], 2))
    require(1 < lo <= hi and hi-lo <= F(1, 2**bits), "invalid root interval")
    values = [polynomial(lo), polynomial(hi)]
    require(list(map(rational, vector(case["root_values"], 2))) == values,
            "incorrect root values")
    require(values[0] >= 0 >= values[1], "root signs do not bracket maximum")
    require(lo < hi or values[0] == 0, "singleton interval is not a root")
    z = rational(case["z"])
    require(z == (lo+hi)/2, "incorrect rational root approximation")
    weights = [F(1) if layer == k else z for layer in layers]
    require(list(map(rational, vector(case["weights"], n))) == weights, "incorrect label weights")
    masses = [[sum((weights[i] for i in block), F(0)) for block in partition]
              for partition in blocks]
    supplied_masses = [list(map(rational, vector(row, m)))
                       for row in vector(case["block_masses"], horizon)]
    require(supplied_masses == masses, "incorrect block masses")
    require(case["encoder_states"] == [row[0] for row in rows], "incorrect common encoder")
    kernels = vector(case["kernels"], horizon)
    probabilities = [[F(0)]*horizon for _ in range(n)]
    for t, partition in enumerate(blocks):
        vector(kernels[t], m)
        for s, block in enumerate(partition):
            outcomes = vector(kernels[t][s], len(block))
            labels = []
            total = F(0)
            for entry in outcomes:
                vector(entry, 3)
                i, destination, raw_probability = entry
                require(type(i) is int and i in block and i not in labels,
                        "incorrect or repeated emission label")
                labels.append(i)
                expected = rows[i][t+1] if t+1 < horizon else s
                require(type(destination) is int and destination == expected,
                        "transition does not follow emitted label")
                probability = rational(raw_probability)
                require(probability == weights[i]/masses[t][s], "incorrect emission probability")
                total += probability
                probabilities[i][t] = probability
            require(total == 1, "unnormalized kernel")
    successes = [prod(row) for row in probabilities]
    require(list(map(rational, vector(case["successes"], n))) == successes,
            "incorrect constant-word successes")
    minimum = min(successes)
    require(rational(case["minimum_success"]) == minimum, "incorrect minimum success")
    scalar = sum(z**layer for layer in layers)/(low+r*z**horizon)
    require(rational(case["scalar_value"]) == scalar, "incorrect scalar evaluation")
    upper = scalar**(-horizon)
    require(rational(case["upper_bound_success"]) == upper, "incorrect universal upper bound")
    gap = upper-minimum
    require(rational(case["success_gap"]) == gap, "incorrect success gap")
    require(0 < minimum <= upper <= 1, "invalid success bounds")
    return {"labels": n, "states": m, "horizon": horizon,
            "kernels_checked": horizon*m, "constant_words_checked": n,
            "minimum_success": str(minimum), "upper_bound_success": str(upper),
            "relative_gap": str(gap/upper)}


def verify(document):
    fields(document, ("schema", "bits", "scope", "contract", "cases"))
    require(document["schema"] == SCHEMA and document["scope"] == SCOPE, "incorrect scope")
    contract = document["contract"]
    fields(contract, CONTRACT)
    require(all(type(contract[key]) is type(value) and contract[key] == value
                for key, value in CONTRACT.items()), "changed memory or operational contract")
    bits = document["bits"]
    require(type(bits) is int and 80 <= bits <= 4096, "invalid bracket precision")
    cases = document["cases"]
    require(type(cases) is list and len(cases) > 0, "missing cases")
    results = [verify_case(case, bits) for case in cases]
    keys = [(row["labels"], row["states"], row["horizon"]) for row in results]
    require(len(set(keys)) == len(keys), "duplicate case")
    return {"schema": SCHEMA, "verified_models": len(results),
            "kernels_checked": sum(row["kernels_checked"] for row in results),
            "constant_words_checked": sum(row["constant_words_checked"] for row in results),
            "max_relative_gap": str(max(F(row["relative_gap"]) for row in results)),
            "scope": SCOPE, "cases": results}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", type=Path)
    args = parser.parse_args()
    result = verify(json.loads(args.certificate.read_text()))
    result["certificate_sha256"] = sha256(args.certificate.read_bytes()).hexdigest()
    print(json.dumps(result, indent=2, sort_keys=True))
