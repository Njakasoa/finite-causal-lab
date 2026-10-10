"""Rational witnesses for the integer-margin horizon equality classes.

Uses only the Python standard library and imports no checker or src module.
The universal upper bound uses the analytic theorem GH, not these instances.
"""

import argparse
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
import platform
import time


CASES = ((5, 2, 6), (7, 2, 6), (9, 2, 3), (5, 3, 3),
         (7, 3, 6), (8, 3, 3), (7, 4, 4), (15, 4, 3),
         (18, 4, 3), (16, 5, 3), (24, 5, 4), (25, 6, 3),
         (25, 6, 4), (6, 4, 3), (8, 3, 4), (5, 2, 5),
         (8, 3, 2), (10, 4, 2), (24, 5, 2))
BITS = 80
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


def arithmetic(n, m, horizon):
    q, r = divmod(n, m)
    if not (horizon >= 2 and q >= 1 and 0 < r < m):
        raise ValueError("nondegenerate GH parameters required")
    low = m-r
    k, b = divmod(horizon*r*(q+1), n)
    a = n-b
    if (k*a) % (horizon*r) or ((horizon-k)*a) % (horizon*low):
        raise ValueError("GH integer-attainment divisibility fails")
    return {"q": q, "r": r, "l": low, "k": k, "a": a, "b": b}


def root_polynomial(z, parameters, horizon):
    a, b, k = (parameters[key] for key in ("a", "b", "k"))
    low, high = parameters["l"], parameters["r"]
    return (low*(k*a+(k+1)*b*z)
            - high*z**horizon*((horizon-k)*a+(horizon-k-1)*b*z))


def bracket(parameters, horizon):
    left, right = Fraction(1), Fraction(2)
    assert root_polynomial(left, parameters, horizon) > 0
    while root_polynomial(right, parameters, horizon) > 0:
        right *= 2
    if root_polynomial(right, parameters, horizon) == 0:
        return right, right
    while right-left > Fraction(1, 2**BITS):
        middle = (left+right)/2
        value = root_polynomial(middle, parameters, horizon)
        if value == 0:
            return middle, middle
        if value > 0:
            left = middle
        else:
            right = middle
    return left, right


def cyclic_rows(parameters, horizon):
    low, high = parameters["l"], parameters["r"]
    rows, layers = [], []
    for layer, count in ((parameters["k"], parameters["a"]),
                         (parameters["k"]+1, parameters["b"])):
        low_used, high_used = [0]*horizon, [0]*horizon
        for label in range(count):
            high_modes = {(label*layer+offset) % horizon
                          for offset in range(layer)}
            row = []
            for mode in range(horizon):
                if mode in high_modes:
                    row.append(low+high_used[mode] % high)
                    high_used[mode] += 1
                else:
                    row.append(low_used[mode] % low)
                    low_used[mode] += 1
            rows.append(row)
            layers.append(layer)
        assert low_used == [(horizon-layer)*count//horizon]*horizon
        assert high_used == [layer*count//horizon]*horizon
        assert all(value % low == 0 for value in low_used)
        assert all(value % high == 0 for value in high_used)
    return rows, layers


def product(values):
    answer = Fraction(1)
    for value in values:
        answer *= value
    return answer


def build_case(n, m, horizon):
    parameters = arithmetic(n, m, horizon)
    rows, layers = cyclic_rows(parameters, horizon)
    assert len(rows) == n
    lo, hi = bracket(parameters, horizon)
    z = (lo+hi)/2
    weights = [Fraction(1) if layer == parameters["k"] else z
               for layer in layers]
    blocks = [[[label for label in range(n) if rows[label][mode] == state]
               for state in range(m)] for mode in range(horizon)]
    masses = [[sum((weights[label] for label in block), Fraction(0))
               for block in partition] for partition in blocks]
    for partition in blocks:
        assert list(map(len, partition)) == ([parameters["q"]]*parameters["l"]
                                             + [parameters["q"]+1]*parameters["r"])
    kernels = []
    for mode, partition in enumerate(blocks):
        outcomes = []
        for state, block in enumerate(partition):
            row = [[label, rows[label][mode+1] if mode+1 < horizon else state,
                    str(weights[label]/masses[mode][state])] for label in block]
            assert sum((Fraction(entry[2]) for entry in row), Fraction(0)) == 1
            outcomes.append(row)
        kernels.append(outcomes)
    successes = [weights[label]**horizon
                 / product(masses[mode][rows[label][mode]] for mode in range(horizon))
                 for label in range(n)]
    scalar = ((parameters["a"]*z**parameters["k"]
               + parameters["b"]*z**(parameters["k"]+1))
              / (parameters["l"]+parameters["r"]*z**horizon))
    lower = min(successes)
    upper = scalar**(-horizon)
    assert Fraction(0) < lower <= upper <= Fraction(1)
    return {
        "labels": n, "states": m, "horizon": horizon,
        "arithmetic": parameters, "rows": rows, "layers": layers,
        "root_interval": [str(lo), str(hi)],
        "root_values": [str(root_polynomial(lo, parameters, horizon)),
                        str(root_polynomial(hi, parameters, horizon))],
        "z": str(z), "weights": list(map(str, weights)),
        "block_masses": [list(map(str, layer)) for layer in masses],
        "encoder_states": [row[0] for row in rows], "kernels": kernels,
        "successes": list(map(str, successes)), "minimum_success": str(lower),
        "scalar_value": str(scalar), "upper_bound_success": str(upper),
        "success_gap": str(upper-lower),
    }


def fixed_lower(value, places=18):
    value = Fraction(value)
    scaled = value.numerator*10**places//value.denominator
    whole, remainder = divmod(scaled, 10**places)
    return f"{whole}.{remainder:0{places}d}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args()
    started = time.perf_counter()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    targets = [args.output_dir/name for name in ("certificate.json", "manifest.json", "RESULTS.md")]
    if any(path.exists() for path in targets):
        raise FileExistsError("refusing to overwrite an archived output")
    cases, timings = [], []
    for n, m, horizon in CASES:
        case_started = time.perf_counter()
        cases.append(build_case(n, m, horizon))
        timings.append({"parameters": [n, m, horizon],
                        "elapsed_seconds": time.perf_counter()-case_started})
        if time.perf_counter()-started > 590:
            raise TimeoutError("bounded experiment expired")
    certificate = {"schema": SCHEMA, "bits": BITS, "scope": SCOPE,
                   "contract": CONTRACT, "cases": cases}
    encoded = (json.dumps(certificate, indent=2, sort_keys=True)+"\n").encode()
    digest = sha256(encoded).hexdigest()
    with targets[0].open("xb") as stream:
        stream.write(encoded)
    manifest = {"python": platform.python_version(), "workers": 1,
                "maximum_seconds": 600, "seed": None, "bits": BITS,
                "parameters": [list(case) for case in CASES], "case_timings": timings,
                "elapsed_seconds": time.perf_counter()-started,
                "certificate_sha256": digest,
                "builder_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
                "command": "python3 experiments/round13_models/build.py --output-dir experiments/round13_models",
                "reproduce_command": "python3 experiments/round13_models/build.py --output-dir /tmp/finite-causal-round13-models"}
    with targets[1].open("x") as stream:
        stream.write(json.dumps(manifest, indent=2, sort_keys=True)+"\n")
    lines = ["# Témoins rationnels : tous horizons et mémoires", "",
             "10 octobre 2026. Une expérience Python standard, un processus, borne600 secondes.",
             "Les fractions du certificat sont exactes. Les décimales ci-dessous sont des",
             "troncatures par défaut à18 chiffres, et ne servent pas de preuve.", "",
             "Le même encodeur déterministe et les mêmes noyaux servent à toutes les",
             "préparations et politiques adaptatives. Une émission propose un label selon",
             "son poids normalisé dans le bloc courant, émet (label+action) modulo n, puis",
             "retient le bloc du label au prochain tour. La dernière transition conserve",
             "l'état courant. L'horloge est externe ; aucune graine persistante extérieure.", "",
             "Le succès de chaque label est son produit de probabilités le long du mot",
             "constant décodé. Cela évite toute énumération de mots ou de politiques.",
             "Le minimum de ces produits est une borne constructive exacte ; GH.1 donne",
             "la borne supérieure universelle f(z)^(-T). La garantie uniforme utilise",
             "la preuve analytique et la bijection causale modulaire, pas une exploration finie.", "",
             "| n | m | T | k | a | b | Succès réalisable, tronqué |",
             "|---:|---:|---:|---:|---:|---:|---:|"]
    for case in cases:
        parameters = case["arithmetic"]
        lines.append(f"| {case['labels']} | {case['states']} | {case['horizon']} | "
                     f"{parameters['k']} | {parameters['a']} | {parameters['b']} | "
                     f"{fixed_lower(case['minimum_success'])} |")
    lines += ["", f"Certificat SHA256 : `{digest}`.",
              f"Durée de génération : {manifest['elapsed_seconds']:.6f} s.",
              "", "Reproduction dans un répertoire neuf :", "", "```bash",
              manifest["reproduce_command"], "```", "",
              "Cas demandé puis exclu de la construction : (n,m,T)=(14,5,2). Il donne",
              "q=2,r=4,l=1,k=1,b=10,a=4 ; Tr=8 ne divise pas ka=4, tandis que",
              "Tl=2 divise (T-k)a=4. La relaxation est strictement inaccessible au",
              "domaine entier. Ce cas est remplacé par (24,5,2), qui satisfait GH.5.", "",
              "Le constructeur refuse d'écraser ses archives et n'importe aucun vérificateur.",
              "La validation indépendante est à effectuer avec certificates/integer_margin_horizon.py."]
    with targets[2].open("x") as stream:
        stream.write("\n".join(lines)+"\n")
    print(json.dumps({"cases": len(cases), "elapsed_seconds": manifest["elapsed_seconds"],
                      "certificate_bytes": len(encoded), "certificate_sha256": digest}, sort_keys=True))


if __name__ == "__main__":
    main()
