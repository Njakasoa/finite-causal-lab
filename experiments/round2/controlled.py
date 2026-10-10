"""Generate deterministic controlled certificates and rational root bounds."""

from fractions import Fraction as F
import json
from pathlib import Path

from finite_causal import adaptive_distance, open_loop_distance

try:
    from .models import cyclic_lift, cyclic_source, serialize, switching_family
except ImportError:
    from models import cyclic_lift, cyclic_source, serialize, switching_family


def encode_model(model):
    def encode(value):
        if isinstance(value, F):
            return str(value)
        if isinstance(value, tuple):
            return [encode(v) for v in value]
        return value
    return {key: encode(getattr(model, key)) for key in
            ("states", "actions", "observations", "initial", "kernels")}


def build():
    cases = []
    for parameter, name in ((F(3, 4), "simple_47_over_144"),
                            (F(95949, 125000), "near_optimal_rational")):
        layers = switching_family(parameter)
        left, right = cyclic_source(), cyclic_lift(layers)
        result = adaptive_distance(left, right)
        case = {"name": name, "parameter": str(parameter), "left": encode_model(left),
                "right": encode_model(right), "proposal_kernels": serialize(layers),
                "adaptive": str(result.distance),
                "open_loop": str(open_loop_distance(left, right).distance),
                "policy": [{"history": [list(pair) for pair in history], "action": action}
                           for history, action in sorted(result.policy.items(), key=lambda row: repr(row[0]))]}
        cases.append(case)
    low, high = F(3), F(4)
    for _ in range(80):
        middle = (low + high) / 2
        if middle * middle < 13:
            low = middle
        else:
            high = middle
    data = {"schema": "round2-cyclic-control-v1", "cases": cases,
            "analytical_candidate": {"formula": "(13*sqrt(13)-41)/18", "root_iterations": 80,
                                     "root_lower": str(low), "root_upper": str(high),
                                     "error_lower": str((13 * low - 41) / 18),
                                     "error_upper": str((13 * high - 41) / 18),
                                     "qualification": "global optimality requires the separate analytical proof"}}
    return data


if __name__ == "__main__":
    data = build()
    Path(__file__).with_name("controlled_certificates.json").write_text(
        json.dumps(data, indent=2, sort_keys=True) + "\n")
    print(json.dumps({"cases": [{"name": case["name"], "distance": case["adaptive"]}
                               for case in data["cases"]],
                      "root_interval": data["analytical_candidate"]}, indent=2))
