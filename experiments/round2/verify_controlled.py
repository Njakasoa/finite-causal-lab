"""Independent full-tree minimum AND maximum TV for the controlled examples.

Uses only the existing separate path-summation checker, never src or generators.
Equality of the minimum and maximum checks every deterministic policy at T=3.
The universal randomized-policy extension remains an analytical statement.
"""

from fractions import Fraction as F
from hashlib import sha256
import importlib.util
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
SPEC = importlib.util.spec_from_file_location("path_checker", ROOT / "certificates/verify.py")
CHECKER = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(CHECKER)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def verify(path):
    encoded = path.read_bytes()
    data = json.loads(encoded)
    require(data["schema"] == "round2-cyclic-control-v1", "wrong schema")
    require([case["name"] for case in data["cases"]] ==
            ["simple_47_over_144", "near_optimal_rational"], "incomplete cases")
    answers = []
    for case in data["cases"]:
        checked = CHECKER.check_case(case)
        p, q = CHECKER.read_model(case["left"]), CHECKER.read_model(case["right"])
        require(p["actions"] == q["actions"] == p["observations"] == q["observations"] == [0, 1, 2],
                "wrong cyclic interface")
        require(len(p["K"]) == len(q["K"]) == 3, "wrong horizon")
        require(p["rho"] == (F(1, 3),) * 3 and q["rho"] == (F(1), F(0)), "wrong preparations")
        proposals = [[[[F(value) for value in outcome] for outcome in row] for row in layer]
                     for layer in case["proposal_kernels"]]
        for t in range(3):
            for s in range(3):
                for u in range(3):
                    for y in range(3):
                        for nxt in range(3):
                            correct = y == (s if t == 0 else (s + u) % 3) and nxt == s
                            require(p["K"][t][s][u][y][nxt] == int(correct), "wrong controlled source")
            for s in range(2):
                for u in range(3):
                    for y in range(3):
                        for nxt in range(2):
                            symbol = y if t == 0 else (y - u) % 3
                            require(q["K"][t][s][u][y][nxt] == proposals[t][s][symbol][nxt],
                                    "not a cyclic lift of the archived proposals")

        def minimum(us=(), ys=()):
            if len(us) == 3:
                return abs(CHECKER.path_probability(p, us, ys) - CHECKER.path_probability(q, us, ys)) / 2
            return min(sum((minimum(us + (u,), ys + (y,)) for y in range(3)), F(0))
                       for u in range(3))

        smallest = minimum()
        require(smallest == F(checked["adaptive"]), "some deterministic policy has a different TV")
        parameter = F(case["parameter"])
        family_error = F(1, 3) - (1 - 2 / (3 * parameter)) * (1 - parameter) ** 2
        require(family_error == smallest, "wrong family formula")
        answers.append({**checked, "minimum_policy_distance": str(smallest)})
    require(F(answers[0]["adaptive"]) == F(47, 144), "simple witness changed")
    require(F(answers[1]["adaptive"]) == F(1467261748133953, 4497609375000000), "near-optimal witness changed")
    bounds = data["analytical_candidate"]
    lo, hi = F(bounds["root_lower"]), F(bounds["root_upper"])
    require(3 <= lo < hi <= 4 and lo * lo < 13 < hi * hi, "invalid square-root enclosure")
    elo, ehi = (13 * lo - 41) / 18, (13 * hi - 41) / 18
    require(elo == F(bounds["error_lower"]) and ehi == F(bounds["error_upper"]), "invalid error enclosure")
    require(ehi < F(answers[1]["adaptive"]) < F(answers[0]["adaptive"]), "invalid rational approximation order")
    return {"verified_cases": answers, "root_enclosure": "exact rational inequalities verified",
            "scope": "finite policy optima and root bounds; global memory optimum is analytical",
            "certificate_sha256": sha256(encoded).hexdigest()}


if __name__ == "__main__":
    print(json.dumps(verify(Path(__file__).with_name("controlled_certificates.json")), indent=2))
