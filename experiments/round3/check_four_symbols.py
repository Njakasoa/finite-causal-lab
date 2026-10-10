"""Exact four-symbol witness, cross-checked by the independent path checker.

This small check certifies the rational witness, not the general analytic proof.
No output file is overwritten; stdout can be archived explicitly.
"""

from fractions import Fraction as F
import importlib.util
import json
from pathlib import Path

from finite_causal import Transducer, adaptive_distance, open_loop_distance


ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("independent_checker", ROOT / "certificates/verify.py")
checker = importlib.util.module_from_spec(spec)
spec.loader.exec_module(checker)


def encoded(model):
    def convert(value):
        if isinstance(value, F):
            return str(value)
        if isinstance(value, tuple):
            return [convert(item) for item in value]
        return value
    return {key: convert(getattr(model, key)) for key in
            ("states", "actions", "observations", "initial", "kernels")}


def main():
    first = {(0, 0): F(3, 8), (1, 0): F(1, 4), (2, 1): F(3, 8)}
    right = Transducer.from_mapping(
        states=(0, 1), actions=(0,), observations=(0, 1, 2, 3), initial={0: F(1)},
        kernels=[{(s, 0): first for s in (0, 1)},
                 {(0, 0): {(0, 0): F(2, 3), (1, 1): F(1, 3)},
                  (1, 0): {(2, 1): F(1)}},
                 {(0, 0): {(0, 0): F(1)},
                  (1, 0): {(1, 0): F(1, 3), (2, 0): F(2, 3)}}])
    constant = {(s, 0): {(s, s): F(1)} for s in range(4)}
    left = Transducer.from_mapping(
        states=tuple(range(4)), actions=(0,), observations=tuple(range(4)),
        initial={s: F(1, 4) for s in range(4)}, kernels=[constant] * 3)
    result = adaptive_distance(left, right)
    case = {"name": "four_symbols_two_states", "left": encoded(left), "right": encoded(right),
            "adaptive": str(result.distance), "open_loop": str(open_loop_distance(left, right).distance),
            "policy": [{"history": [list(pair) for pair in history], "action": action}
                       for history, action in sorted(result.policy.items(), key=lambda row: repr(row[0]))]}
    independent = checker.check_case(case)
    if result.distance != F(17, 36) or F(independent["adaptive"]) != F(17, 36):
        raise ValueError("four-symbol witness failed")
    lower = F(36, 25)
    static_lower = F(3, 4) * (lower ** 2 - lower)
    if not (lower ** 3 < 3 and static_lower - result.distance == F(67, 22500)):
        raise ValueError("static comparison failed")
    print(json.dumps({"case": case, "independent_check": independent,
                      "static_error_strict_lower": str(static_lower),
                      "separation_strict_lower": "67/22500",
                      "scope": "rational witness and comparison; global optima require analytic proofs"},
                     indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
