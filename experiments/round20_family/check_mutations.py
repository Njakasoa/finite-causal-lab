"""Targeted corruptions, including a margin/variance-preserving switch."""

from copy import deepcopy
from fractions import Fraction as F
from pathlib import Path
import argparse
import importlib.util
import json


DIRECTORY = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    spec = importlib.util.spec_from_file_location("family_checker", DIRECTORY / "verify.py")
    checker = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(checker)
    document = json.loads((DIRECTORY / "certificate.json").read_text())
    rejected = []

    def rejection(name, function, value, expected):
        try:
            function(value)
        except ValueError as error:
            if str(error) != expected:
                raise ValueError(f"{name}: unexpected rejection {error}") from error
            rejected.append({"name": name, "reason": str(error)})
        else:
            raise ValueError(f"{name}: corruption was accepted")

    orbit = deepcopy(document["cases"][0])
    orbit["face_orbits"][0]["mass"] = str(F(orbit["face_orbits"][0]["mass"]) - F(1, 90))
    orbit["face_orbits"][1]["mass"] = "1/90"
    rejection("layer_mass_preserving_orbit_change", checker.verify_case, orbit, "face degree")

    seed = deepcopy(document["cases"][0])
    cell = seed["seed"]["1"][0][0]
    mode = next(t for t in range(3) if cell[t] < 3)
    cell[mode] = (cell[mode] + 1) % 3
    rejection("layer_mass_preserving_seed_change", checker.verify_case, seed, "integer margin")

    contract = deepcopy(document)
    contract["contract"]["persistent_external_seed"] = True
    rejection("external_memory_claim", checker.verify_document, contract, "operational contract")

    defect = deepcopy(document["cases"][0])
    defect["kappa"] = "0"
    rejection("erased_positive_defect", checker.verify_case, defect, "strict defect")

    control = deepcopy(document["negative_control"])
    original = {tuple(cell): F(weight) for cell, weight in control["face_cells"]}
    changed = dict(original)
    amount = F(1, 180)
    changes = {(0, 2, 3): amount, (1, 0, 3): amount,
               (0, 0, 3): -amount, (1, 2, 3): -amount}
    for cell, shift in changes.items():
        changed[cell] += shift
    control["face_cells"] = [[list(cell), str(weight)] for cell, weight in sorted(changed.items())]
    before = checker.measures([[list(cell), weight] for cell, weight in original.items()], 5, 3)
    after = checker.measures(control["face_cells"], 5, 3)
    if before != after:
        raise ValueError("switch did not preserve every layer degree")
    profile = [[F(x) for x in row] for row in control["profile"]]
    def variance(weights):
        return sum(weight * sum(profile[t][i] for t, i in enumerate(cell)) ** 2
                   for cell, weight in weights.items())
    if variance(original) != variance(changed) or variance(changed) != F(10, 9):
        raise ValueError("switch did not preserve variance")
    rejection("all_layer_degrees_and_variance_preserved_but_eigen_fails",
              checker.verify_negative_control, control, "negative eigen equation")
    residual = sum(weight * sum(profile[t][i] for t, i in enumerate(cell))
                   for cell, weight in changed.items() if cell[0] == 0) - F(5, 9) * profile[0][0]
    if residual != amount:
        raise ValueError("incorrect switched residual")
    result = {
        "status": "PASS", "rejected": rejected,
        "variance_preserving_switch": {
            "m": 5, "T": 3, "r": 2, "q_mod_9": 2,
            "amount": str(amount), "N": "2", "D": "10/9",
            "all_layer_degrees_preserved": True,
            "all_cell_variance_levels_preserved": True,
            "eigen_residual_at_mode_0_label_0": str(residual),
            "changes": [{"cell": list(cell), "shift": str(shift),
                         "before": str(original[cell]), "after": str(changed[cell])}
                        for cell, shift in changes.items()],
            "scope": "one explicit non-eigen witness; no claim about the optimal energy",
        },
    }
    with args.output.open("x") as output:
        output.write(json.dumps(result, sort_keys=True, indent=2) + "\n")
    print(json.dumps({"status": result["status"], "rejected_count": len(rejected)}, sort_keys=True))


if __name__ == "__main__":
    main()
