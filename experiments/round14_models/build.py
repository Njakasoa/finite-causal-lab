"""Exact rational models for every binary four-round optimum family listed.

No src, proof checker, or previous generator is imported. Root bracketing
is restricted to N(y)>0; no extraneous polynomial branch is admitted.
"""

import argparse
from fractions import Fraction as F
from hashlib import sha256
import json
from math import prod
from pathlib import Path
import platform
import time


CASES = ((1, 0), (2, 0), (3, 0), (3, 1), (4, 0), (4, 1),
         (5, 0), (5, 1), (5, 2), (6, 0), (6, 2), (7, 0),
         (7, 3), (10, 0), (10, 4), (25, 0), (25, 12),
         (100, 0), (100, 49))
BITS = 96
SCHEMA = "binary-four-round-models-v1"
SCOPE = ("Exact rational finite-state witnesses, admissible scalar-root brackets "
         "and Rayleigh success upper bounds. Universal optimality relies on the "
         "analytical global binary four-round theorem and the candidate norm "
         "identity; these finite instances do not prove those results or provide "
         "a compiled formalization. Complete transcript laws and adaptive-policy "
         "trees are not enumerated.")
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


def numerator_n(y, h):
    return h+2*y-h*y**4


def polynomial(y, h):
    if h == 0:
        return 16-2*y**4-y**8
    return numerator_n(y, h)**4*(h+y)-y**8*(h+2*y+y**5)


def bracket(h):
    lo, outside = F(1), F(2)
    assert numerator_n(lo, h) > 0 and polynomial(lo, h) > 0
    # Locate an upper endpoint below rho, where N remains positive.
    while True:
        if numerator_n(outside, h) > 0 and polynomial(outside, h) <= 0:
            hi = outside
            break
        candidate = (lo+outside)/2
        if numerator_n(candidate, h) <= 0:
            outside = candidate
        elif polynomial(candidate, h) <= 0:
            hi = candidate
            break
        else:
            lo = candidate
    if polynomial(hi, h) == 0:
        return hi, hi
    while hi-lo > F(1, 2**BITS):
        mid = (lo+hi)/2
        value = polynomial(mid, h)
        if value == 0:
            return mid, mid
        if value > 0:
            lo = mid
        else:
            hi = mid
    assert numerator_n(hi, h) > 0
    return lo, hi


def candidate_rows(q, u):
    h = q-1
    v = h-u
    assert q >= 1 and 0 <= u <= h
    specification = (((0, 1), 1, "special"),
                     ((0, 2), u, "cross"), ((1, 3), u, "cross"),
                     ((0, 3), v, "cross"), ((1, 2), v, "cross"),
                     ((0, 2, 3), 1, "triple"), ((1, 2, 3), 1, "triple"))
    rows, classes = [], []
    for high_modes, count, kind in specification:
        for _ in range(count):
            rows.append([int(mode in high_modes) for mode in range(4)])
            classes.append(kind)
    return rows, classes


def build_case(q, u):
    h, n = q-1, 2*q+1
    rows, classes = candidate_rows(q, u)
    lo, hi = bracket(h)
    y = (lo+hi)/2
    x = numerator_n(y, h)/y**4
    assert x > 0 and y > 1
    weights = [x if kind == "special" else F(1) if kind == "cross" else y
               for kind in classes]
    partitions = [[[label for label in range(n) if rows[label][mode] == state]
                   for state in range(2)] for mode in range(4)]
    assert all(list(map(len, partition)) == [q, q+1] for partition in partitions)
    masses = [[sum((weights[label] for label in block), F(0)) for block in partition]
              for partition in partitions]
    kernels = []
    for mode, partition in enumerate(partitions):
        layer = []
        for state, block in enumerate(partition):
            outcomes = [[label, rows[label][mode+1] if mode < 3 else state,
                         str(weights[label]/masses[mode][state])] for label in block]
            assert sum((F(entry[2]) for entry in outcomes), F(0)) == 1
            layer.append(outcomes)
        kernels.append(layer)
    successes = [prod(weights[label]/masses[mode][rows[label][mode]]
                      for mode in range(4)) for label in range(n)]
    r, s = x*y, y
    rayleigh_numerator = r*r+2*h*r*s+2*r*s*s
    denominator_square = (1+r**4)*(1+s**4)
    upper = denominator_square**2/rayleigh_numerator**4
    lower = min(successes)
    assert 0 < lower <= upper <= 1
    return {
        "labels": n, "states": 2, "horizon": 4,
        "arithmetic": {"q": q, "h": h, "u": u, "v": h-u},
        "rows": rows, "weight_classes": classes,
        "root_interval": [str(lo), str(hi)],
        "root_values": [str(polynomial(lo, h)), str(polynomial(hi, h))],
        "root_N_values": [str(numerator_n(lo, h)), str(numerator_n(hi, h))],
        "y": str(y), "x": str(x), "r": str(r), "s": str(s),
        "weights": list(map(str, weights)),
        "block_masses": [list(map(str, layer)) for layer in masses],
        "encoder_states": [row[0] for row in rows], "kernels": kernels,
        "successes": list(map(str, successes)), "minimum_success": str(lower),
        "rayleigh_numerator": str(rayleigh_numerator),
        "rayleigh_denominator_square": str(denominator_square),
        "upper_bound_success": str(upper), "success_gap": str(upper-lower),
    }


def fixed_lower(value, places=18):
    value = F(value)
    scaled = value.numerator*10**places//value.denominator
    whole, remainder = divmod(scaled, 10**places)
    return f"{whole}.{remainder:0{places}d}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args()
    started = time.perf_counter()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    paths = [args.output_dir/name for name in ("certificate.json", "manifest.json", "RESULTS.md")]
    if any(path.exists() for path in paths):
        raise FileExistsError("refusing to overwrite archived output")
    cases, timings = [], []
    for q, u in CASES:
        case_started = time.perf_counter()
        cases.append(build_case(q, u))
        timings.append({"parameters": [q, u], "elapsed_seconds": time.perf_counter()-case_started})
        if time.perf_counter()-started > 590:
            raise TimeoutError("bounded experiment expired")
    gaps = [F(case["success_gap"]) for case in cases]
    assert max(gaps) < F(1, 2**BITS)
    document = {"schema": SCHEMA, "bits": BITS, "scope": SCOPE,
                "contract": CONTRACT, "cases": cases}
    payload = (json.dumps(document, indent=2, sort_keys=True)+"\n").encode()
    digest = sha256(payload).hexdigest()
    with paths[0].open("xb") as stream:
        stream.write(payload)
    manifest = {
        "python": platform.python_version(), "workers": 1,
        "maximum_seconds": 590, "seed": None, "bits": BITS,
        "parameters": [list(case) for case in CASES], "case_timings": timings,
        "elapsed_seconds": time.perf_counter()-started,
        "certificate_sha256": digest,
        "builder_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "command": "python3 experiments/round14_models/build.py --output-dir experiments/round14_models",
        "reproduce_command": "python3 experiments/round14_models/build.py --output-dir /tmp/finite-causal-round14-models",
        "all_success_gaps_below_2^-96": True,
    }
    with paths[1].open("x") as stream:
        stream.write(json.dumps(manifest, indent=2, sort_keys=True)+"\n")
    lines = ["# Modèles rationnels optimaux approchés : deux états, quatre tours", "",
             "10 octobre 2026. Python standard, un processus, limite590 secondes.",
             "Tous les paramètres et probabilités du certificat sont des fractions exactes.",
             "Les décimales du tableau sont tronquées par défaut à18 chiffres.", "",
             "La bisection reste dans N(y)>0 ; elle n'utilise aucune racine extrinsèque",
             "de l'équation polynomiale. Les intervalles ont largeur au plus2^−96.",
             "Les noyaux normalisent les poids x,1,y dans chaque bloc. L'encodeur prend",
             "la première colonne du label préparé, puis chaque émission retient le bloc",
             "du label proposé au tour suivant ; la dernière transition conserve l'état.",
             "La sortie ajoute l'action modulo n. Le modèle est commun à toutes les",
             "préparations et politiques, avec temps externe et deux états persistants.", "",
             "Le minimum des produits par label est une borne constructive. L'évaluation",
             "de Rayleigh fournit une borne supérieure globale en utilisant le théorème",
             "analytique d'optimalité de la famille. Ni les lois complètes ni les politiques",
             "ne sont énumérées ; aucun calcul fini ne remplace cette preuve universelle.",
             "Tous les écarts de succès sont strictement inférieurs à2^−96.", "",
             "| q | n | u | v | Succès réalisable, tronqué |",
             "|---:|---:|---:|---:|---:|"]
    for case in cases:
        p = case["arithmetic"]
        lines.append(f"| {p['q']} | {case['labels']} | {p['u']} | {p['v']} | "
                     f"{fixed_lower(case['minimum_success'])} |")
    lines += ["", f"Certificat SHA256 : `{digest}`.",
              f"Durée de génération : {manifest['elapsed_seconds']:.6f} s.", "",
              "Reproduction dans un répertoire neuf :", "", "```bash",
              manifest["reproduce_command"], "```", "",
              "Le constructeur refuse d'écraser les archives et n'importe aucun vérificateur.",
              "Le contrôle indépendant relève de certificates/binary_four_round_models.py."]
    with paths[2].open("x") as stream:
        stream.write("\n".join(lines)+"\n")
    print(json.dumps({"models": len(cases), "constant_words": sum(case["labels"] for case in cases),
                      "elapsed_seconds": manifest["elapsed_seconds"],
                      "certificate_bytes": len(payload), "certificate_sha256": digest}, sort_keys=True))


if __name__ == "__main__":
    main()
