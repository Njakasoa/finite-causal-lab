"""Independent Fraction checks; does not import the builder or the library."""

from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import gcd
from pathlib import Path
import argparse
import json
import signal


def require(condition, message):
    if not condition:
        raise ValueError(message)


def measures(cells, m, l):
    degrees = {layer: [[F(0) for _ in range(m)] for _ in range(3)] for layer in (1, 2)}
    masses = defaultdict(F)
    for cell, weight in cells:
        require(len(cell) == 3 and all(isinstance(i, int) and 0 <= i < m for i in cell), "cell format")
        weight = F(weight)
        require(weight > 0, "strictly positive listed cell")
        layer = sum(i >= l for i in cell)
        require(layer in degrees, "central support")
        masses[layer] += weight
        for mode, label in enumerate(cell):
            degrees[layer][mode][label] += weight
    return degrees, masses


def expand_face(case):
    r, m, l = case["r"], case["m"], case["r"] + 1
    a_categories = [range(r), [r], range(l, m)]
    b_categories = [range(l), range(l, m - 1), [m - 1]]
    result = {}
    for orbit in case["face_orbits"]:
        mass = F(orbit["mass"])
        require(mass >= 0, "nonnegative orbit")
        a = orbit["a_category"]
        b, c = orbit["bc_categories"]
        pairs = [(b, c)] if b == c else [(b, c), (c, b)]
        cells = [(x, y, z) for i, j in pairs
                 for x in a_categories[a] for y in b_categories[i] for z in b_categories[j]]
        require(cells and len(set(cells)) == len(cells), "orbit count")
        if not mass:
            continue
        for cell in cells:
            require(cell not in result, "disjoint orbits")
            require(sum(i >= l for i in cell) == orbit["layer"], "layer in orbit")
            result[cell] = mass / len(cells)
    return [[list(cell), weight] for cell, weight in sorted(result.items())]


def verify_case(case):
    r, m, l = case["r"], case["m"], case["r"] + 1
    require(r >= 2 and r % 2 == 0 and m == 2 * r + 1 and case["T"] == 3, "family parameters")
    q = case["q0"]
    period = case["period"]
    require(q == 1 + 3 * r // 2 and period == 3 * r * l // gcd(r + 2, 6), "seed or period")
    a = (r + 2) * q - r
    f_low, f_high = F(1, 3 * l), F(2, 3 * r)
    d_low, d_high = F(2 * a, 3 * l), F(a, 3 * r)
    require(d_low % 1 == f_low and d_high % 1 == f_high, "fractions at seed")
    u_low, u_high = F(2 * (r + 2), 3 * l), F(r + 2, 3 * r)
    require((period * u_low).denominator == (period * u_high).denominator == 1, "period degrees")
    for key, value in [("f_low", f_low), ("f_high", f_high), ("u_low", u_low), ("u_high", u_high)]:
        require(F(case[key]) == value, key)
    profile = [[F(value) for value in row] for row in case["profile"]]
    require(len(profile) == 3 and all(len(row) == m and sum(row) == 0 for row in profile), "tangent profile")
    require(sum(profile[mode][i] for mode in range(3) for i in range(l)) == 0, "low profile total")
    expected_profile = [[-f_low] * r + [1 - f_low] + [-f_high] * r]
    expected_profile += [[-f_low] * l + [-f_high] * (r - 1) + [1 - f_high] for _ in range(2)]
    require(profile == expected_profile, "minimal marked pattern")
    norm = sum(value * value for row in profile for value in row)
    require(norm == F(9 * r * r + 4 * r - 4, 3 * r * l) == F(case["N"]), "norm identity")
    omega = {1: 2 * f_low + f_high, 2: f_low + 2 * f_high}
    require(all(0 < value < 1 for value in omega.values()), "adjacent integer interval")
    require(all(F(case["omega"][str(j)]) == omega[j] for j in (1, 2)), "omega archive")
    variance = (r + 2) * omega[1] * (1 - omega[1]) + (r - 1) * omega[2] * (1 - omega[2])
    forced = u_low * (1 - omega[1]) + (1 - u_low) * (1 - omega[2])
    kappa = variance / norm * profile[0][r] - forced
    require(variance == F(case["D"]) and forced == F(case["R0"]), "forced identity")
    require(kappa == F(4 * (r + 2) * (r - 1), 3 * l * (9 * r * r + 4 * r - 4)) == F(case["kappa"]) > 0, "strict defect")
    require(F(case["c"]) == F(3 * r * l, 2 * m * m), "curvature coefficient")
    require(3 * norm > 2 * variance, "scalar monotonicity")
    forced_incident_cells = 0
    for label_b, label_c in product(range(m), repeat=2):
        cell = (r, label_b, label_c)
        layer = sum(label >= l for label in cell)
        if layer not in (1, 2):
            continue
        value = sum(profile[mode][label] for mode, label in enumerate(cell))
        require(value >= 1 - omega[layer], "all central cells incident to marked low")
        if value in {-omega[layer], 1 - omega[layer]}:
            require(value == 1 - omega[layer], "all incident cells on the variance face")
        forced_incident_cells += 1
    face = expand_face(case)
    degrees, masses = measures(face, m, l)
    require(masses[1] == r + 2 and masses[2] == r - 1, "face layer masses")
    matrix_profile = [[F(0) for _ in range(m)] for _ in range(3)]
    observed_variance = F(0)
    sum_by_layer = defaultdict(F)
    for cell, weight in face:
        layer = sum(i >= l for i in cell)
        value = sum(profile[mode][label] for mode, label in enumerate(cell))
        require(value in {-omega[layer], 1 - omega[layer]}, "face variance level")
        if cell[0] == r:
            require(value == 1 - omega[layer], "forced marked low")
        observed_variance += weight * value * value
        sum_by_layer[layer] += weight * value
        for mode, label in enumerate(cell):
            matrix_profile[mode][label] += weight * value
    for layer in (1, 2):
        for mode in range(3):
            for label in range(m):
                expected = u_low if label < l else u_high
                if layer == 2:
                    expected = 1 - expected
                require(degrees[layer][mode][label] == expected, "face degree")
    require(observed_variance == variance and all(value == 0 for value in sum_by_layer.values()), "variance and layer means")
    require(matrix_profile[0][r] == forced and matrix_profile[0][r] != variance / norm * profile[0][r], "failure of eigen equation")
    integer_cell_count = 0
    for kind, size in [("seed", q), ("increment", period)]:
        cells = [entry for layer in ("1", "2") for entry in case[kind][layer]]
        require(all(isinstance(weight, int) and weight > 0 for _, weight in cells), "integer weights")
        deg, mass = measures(cells, m, l)
        require(mass[1] == (r + 2) * size - (r if kind == "seed" else 0), "integer lower mass")
        require(mass[2] == (r - 1) * size + (2 * r if kind == "seed" else 0), "integer upper mass")
        for mode in range(3):
            for label in range(m):
                total = size + int(kind == "seed" and label >= l)
                require(deg[1][mode][label] + deg[2][mode][label] == total, "integer margin")
                expected = (d_low if label < l else d_high) + profile[mode][label]
                if kind == "increment":
                    expected = period * (u_low if label < l else u_high)
                require(deg[1][mode][label] == expected, "integer layer degree")
        integer_cell_count += len(cells)
    return {"r": r, "face_cells": len(face), "forced_incident_cells": forced_incident_cells,
            "integer_cells": integer_cell_count, "kappa": str(kappa)}


def verify_negative_control(control):
    require((control["m"], control["T"], control["r"], control["q"]) == (5, 3, 2, 2), "negative parameters")
    profile = [[F(value) for value in row] for row in control["profile"]]
    require(profile == [[F(-1, 3), F(-1, 3), F(2, 3), F(0), F(0)] for _ in range(3)], "negative profile")
    cells = control["face_cells"]
    deg, mass = measures(cells, 5, 3)
    require(mass == {1: F(4), 2: F(1)}, "negative masses")
    action = [[F(0) for _ in range(5)] for _ in range(3)]
    variance = F(0)
    for cell, weight in cells:
        weight = F(weight)
        layer = sum(label >= 3 for label in cell)
        value = sum(profile[mode][label] for mode, label in enumerate(cell))
        omega = F(2, 3) if layer == 1 else F(1, 3)
        require(value in {-omega, 1 - omega}, "negative variance support")
        variance += weight * value * value
        for mode, label in enumerate(cell):
            action[mode][label] += weight * value
    require(variance == F(10, 9) == F(control["D"]), "negative variance")
    require(sum(x * x for row in profile for x in row) == F(control["N"]) == 2, "negative norm")
    for layer in (1, 2):
        for mode, label in product(range(3), range(5)):
            expected = F(8, 9) if label < 3 else F(2, 3)
            if layer == 2:
                expected = 1 - expected
            require(deg[layer][mode][label] == expected, "negative degrees")
    require(all(action[mode][label] == F(5, 9) * profile[mode][label]
                for mode, label in product(range(3), range(5))), "negative eigen equation")
    require(F(control["kappa"]) == 0, "negative zero defect")
    return len(cells)


def verify_document(document):
    require(document["schema"] == "forced_covariance_family_v1", "schema")
    require(document["contract"] == {
        "shared_encoder": True, "shared_transducer": True, "all_preparations": True,
        "all_adaptive_policies": True, "action_before_observation": True,
        "external_clock": True, "persistent_external_seed": False,
    }, "operational contract")
    results = [verify_case(case) for case in document["cases"]]
    require([item["r"] for item in results] == [2, 4, 6, 8, 10, 12, 14, 20], "finite parameter set")
    negative_cells = verify_negative_control(document["negative_control"])
    for exclusion in document["arithmetic_exclusions"]:
        require(exclusion["r"] % 2 == 1 and exclusion["l"] == exclusion["r"] + 1, "odd-r exclusion")
        require((3 * exclusion["l"]) % 2 == 0, "parity obstruction")
    return {"status": "PASS", "cases": results, "negative_control_cells": negative_cells,
            "scope": "finite rational checks; universal theorem remains analytic"}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("certificate", type=Path)
    args = parser.parse_args()
    print(json.dumps(verify_document(json.loads(args.certificate.read_text())), sort_keys=True))


if __name__ == "__main__":
    signal.signal(signal.SIGALRM, lambda *_: (_ for _ in ()).throw(TimeoutError("590 seconds")))
    signal.alarm(590)
    main()
