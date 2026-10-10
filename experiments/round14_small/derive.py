"""Deterministic exact reconstruction of the small four-round witnesses.

Preserves failed rounding attempts. Uses no model generator, src, or checker.
"""

import argparse
from fractions import Fraction as F
from hashlib import sha256
import json
from math import prod
from pathlib import Path
import platform
import time


SCALES = (10, 30, 50, 100, 300, 1000)
TABLE = {
    1: {"weights": (16, 1, 25), "threshold": F(3, 20), "z": F(6, 5),
        "products": (F(256, 1681), None, F(25, 164)),
        "product_crosses": (77, None, 8), "bound": F(3090, 1921),
        "bound_cross": 1141068068380},
    2: {"weights": (28, 29, 33), "threshold": F(233, 10000), "z": F(10, 9),
        "products": (F(153664, 6579225), F(707281, 30215700), F(131769, 5595500)),
        "product_crosses": (3680575, 32551900, 13938500), "bound": F(42390, 16561),
        "bound_cross": 109748683535120000},
    3: {"weights": (66, 67, 73), "threshold": F(1591, 250000), "z": F(14, 13),
        "products": (F(131769, 20702500), F(20151121, 3164616000), F(28398241, 4430462400)),
        "product_crosses": (4572500, 2876194000, 50694571600), "bound": F(237146, 66977),
        "bound_cross": 1049874622473669820896},
}
KINDS = ("special", "cross", "triple")


def phi(y, h):
    return (h+2*y-h*y**4)**4*(h+y)-y**8*(h+2*y+y**5)


def upper_cost(q, z):
    return ((2*q-1)*z**2+2*z**3+z*(z-1)**2)/(1+z**4)


def calendar(q):
    h = q-1
    specification = (((0, 1), 1, "special"),
                     ((0, 3), h, "cross"), ((1, 2), h, "cross"),
                     ((0, 2, 3), 1, "triple"), ((1, 2, 3), 1, "triple"))
    rows, classes = [], []
    for modes, count, kind in specification:
        for _ in range(count):
            rows.append([int(mode in modes) for mode in range(4)])
            classes.append(kind)
    return rows, classes


def witness(q, weights_by_class, z):
    rows, classes = calendar(q)
    weights = [weights_by_class[kind] for kind in classes]
    block_sums = [[sum(weights[label] for label in range(len(rows)) if rows[label][t] == state)
                   for state in (0, 1)] for t in range(4)]
    products = [prod(F(weights[label], block_sums[t][rows[label][t]]) for t in range(4))
                for label in range(len(rows))]
    class_products = {}
    for kind in KINDS:
        values = {products[label] for label in range(len(rows)) if classes[label] == kind}
        assert len(values) <= 1
        class_products[kind] = str(next(iter(values))) if values else None
    minimum = min(products)
    cost = upper_cost(q, z)
    comparison = minimum*cost**4
    return {"q": q, "weights_by_class": weights_by_class,
            "rows": rows, "weight_classes": classes, "weights": weights,
            "block_sums": block_sums, "products": list(map(str, products)),
            "class_products": class_products, "minimum_product": str(minimum),
            "z": str(z), "outside_cost": str(cost),
            "exclusion_product": str(comparison), "clears_outside_bound": comparison > 1}


def rounding_attempt(q, x, y, scale):
    weights = {"special": round(scale*x), "cross": scale, "triple": round(scale*y)}
    assert min(weights.values()) > 0
    result = witness(q, weights, TABLE[q]["z"])
    result["scale"] = scale
    return result


def derive_case(q):
    h = q-1
    lo, hi = F(1), F(6, 5)
    initial_values = [phi(lo, h), phi(hi, h)]
    assert initial_values[0] > 0 > initial_values[1]
    for _ in range(50):
        mid = (lo+hi)/2
        if phi(mid, h) > 0:
            lo = mid
        else:
            hi = mid
    y = (lo+hi)/2
    x = (h+2*y)/y**4-h
    coarse = [rounding_attempt(q, x, y, scale) for scale in SCALES]
    search = []
    for scale in range(1, 151):
        attempt = rounding_attempt(q, x, y, scale)
        search.append(attempt)
        if attempt["clears_outside_bound"]:
            break
    assert search[-1]["clears_outside_bound"]
    assert search[-1]["scale"] == {2: 29, 3: 67}[q]
    assert tuple(search[-1]["weights_by_class"][kind] for kind in KINDS) == TABLE[q]["weights"]
    return {"q": q, "h": h, "bisection_steps": 50,
            "initial_interval": ["1", "6/5"], "initial_values": list(map(str, initial_values)),
            "root_interval": [str(lo), str(hi)],
            "root_values": [str(phi(lo, h)), str(phi(hi, h))],
            "y_midpoint": str(y), "x_from_midpoint": str(x),
            "rounding_rule": "nearest integer; exact half ties to even",
            "coarse_scales": list(SCALES), "coarse_attempts": coarse,
            "ascending_limit": 150, "ascending_attempts": search,
            "first_success_scale": search[-1]["scale"],
            "first_success_weights": search[-1]["weights_by_class"]}


def proof_witness(q):
    row = TABLE[q]
    result = witness(q, dict(zip(KINDS, row["weights"])), row["z"])
    threshold = row["threshold"]
    crosses = {}
    for kind, expected, expected_cross in zip(KINDS, row["products"], row["product_crosses"]):
        value = result["class_products"][kind]
        if expected is None:
            assert value is None
            crosses[kind] = None
            continue
        value = F(value)
        assert value == expected
        cross = value.numerator*threshold.denominator-value.denominator*threshold.numerator
        assert cross == expected_cross and cross > 0
        crosses[kind] = cross
    cost = F(result["outside_cost"])
    assert cost == row["bound"]
    cross = threshold.numerator*cost.numerator**4-threshold.denominator*cost.denominator**4
    assert cross == row["bound_cross"] and cross > 0
    result.update(threshold=str(threshold), product_threshold_crosses=crosses,
                  threshold_cost_cross=cross)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args()
    started = time.perf_counter()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    paths = [args.output_dir/name for name in ("derivation.json", "manifest.json", "RESULTS.md")]
    if any(path.exists() for path in paths):
        raise FileExistsError("refusing to overwrite archived output")
    cases = [derive_case(q) for q in (2, 3)]
    witnesses = [proof_witness(q) for q in (1, 2, 3)]
    if time.perf_counter()-started > 590:
        raise TimeoutError("bounded experiment expired")
    document = {"schema": "binary-four-round-small-derivation-v1",
                "scope": "Deterministic reconstruction of exact rounding attempts and the three rational small-case witnesses; no floating discovery, exhaustive tensor search or universal proof is performed.",
                "cases": cases, "proof_witnesses": witnesses}
    payload = (json.dumps(document, indent=2, sort_keys=True)+"\n").encode()
    digest = sha256(payload).hexdigest()
    with paths[0].open("xb") as stream:
        stream.write(payload)
    manifest = {"python": platform.python_version(), "workers": 1, "seed": None,
                "maximum_seconds": 590, "elapsed_seconds": time.perf_counter()-started,
                "q_parameters": [2, 3], "bisection_steps": 50,
                "coarse_scales": list(SCALES), "ascending_limit": 150,
                "attempts": sum(len(case["coarse_attempts"])+len(case["ascending_attempts"]) for case in cases),
                "failed_attempts": sum(not attempt["clears_outside_bound"] for case in cases
                                       for attempt in case["coarse_attempts"]+case["ascending_attempts"]),
                "derivation_sha256": digest,
                "builder_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
                "command": "python3 experiments/round14_small/derive.py --output-dir experiments/round14_small",
                "reproduce_command": "python3 experiments/round14_small/derive.py --output-dir /tmp/finite-causal-round14-small"}
    with paths[1].open("x") as stream:
        stream.write(json.dumps(manifest, indent=2, sort_keys=True)+"\n")
    lines = ["# Reproduction des petits témoins rationnels", "",
             "10 octobre 2026. Reproduction déterministe des choix déjà utilisés dans la preuve",
             "globale, sans prétendre disposer d'une archive antérieure de leur découverte.",
             "Tous les arrondis sont exacts, avec égalités à mi-distance vers l'entier pair.", "",
             f"{manifest['attempts']} essais conservés, dont {manifest['failed_attempts']} échecs.",
             "Les échelles10,30,50,100,300,1000 précèdent un parcours indépendant des",
             "échelles1..150, interrompu au premier succès. Tous les produits et masses",
             "de blocs sont archivés, y compris pour les essais échoués.", "",
             "| q | Première échelle gagnante | X,C,Y |", "|---:|---:|---|",
             "| 2 | 29 | 28,29,33 |", "| 3 | 67 | 66,67,73 |", "",
             "Les trois témoins q=1,2,3 de la preuve sont recalculés depuis les cellules",
             "du calendrier u=0 ; toutes les fractions et multiplications croisées du",
             "tableau sont vérifiées exactement. Les tests autonomes ne chargent pas ce constructeur.", "",
             f"SHA256 : `{digest}`.", f"Durée : {manifest['elapsed_seconds']:.6f} s.", "",
             "Reproduction dans un répertoire neuf :", "", "```bash",
             manifest["reproduce_command"], "```"]
    with paths[2].open("x") as stream:
        stream.write("\n".join(lines)+"\n")
    print(json.dumps({"attempts": manifest["attempts"], "failed_attempts": manifest["failed_attempts"],
                      "elapsed_seconds": manifest["elapsed_seconds"],
                      "derivation_sha256": digest, "bytes": len(payload)}, sort_keys=True))


if __name__ == "__main__":
    main()
