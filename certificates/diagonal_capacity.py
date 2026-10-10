"""Exact integer checker for global diagonal-capacity exclusion certificates.

No imports from src, experiments, a numerical optimizer or a symbolic solver.
The mathematical reduction is documented in proofs/diagonal_capacity.md.
"""

from fractions import Fraction
from hashlib import sha256
from itertools import combinations_with_replacement
import json
from pathlib import Path
import sys


def require(condition, message):
    if not condition:
        raise ValueError(message)


def positive_integer(value):
    return type(value) is int and value > 0


def canonical_partitions(size, states):
    def extend(prefix):
        if len(prefix) == size:
            yield tuple(prefix)
            return
        for block in range(min(states, 2 + max(prefix, default=-1))):
            yield from extend(prefix + [block])
    return list(extend([]))


def verify(path):
    raw = Path(path).read_bytes()
    data = json.loads(raw)
    require(data["schema"] == "finite-causal-diagonal-capacity-v1", "wrong schema")
    n, m, horizon, full = (data[key] for key in
                          ("target_symbols", "states", "horizon", "full_labels"))
    require(all(positive_integer(value) for value in (n, m, horizon, full)), "invalid dimensions")
    require(horizon >= 2 and full < n, "invalid horizon or full-label count")
    require(isinstance(data["partial_requirement"], str), "rational requirement must be a string")
    partial = Fraction(data["partial_requirement"])
    require(0 < partial < 1, "partial requirement must be strictly between zero and one")
    size = full + 1
    parts = canonical_partitions(size, m)
    require(data["partitions"] == [list(part) for part in parts], "partition coverage is incomplete")
    expected = set()
    for schedule in combinations_with_replacement(range(len(parts)), horizon - 1):
        expected.add(tuple(schedule.count(index) for index in range(len(parts))))
    seen = set()
    requirements = [Fraction(1)] * full + [partial]
    for item in data["witnesses"]:
        counts = item["counts"]
        require(len(counts) == len(parts) and all(type(c) is int and c >= 0 for c in counts),
                "invalid histogram")
        key = tuple(counts)
        require(key in expected and key not in seen, "invalid or duplicate histogram")
        seen.add(key)
        weights = item["weight_numerators"]
        require(len(weights) == size and all(type(a) is int and a >= 0 for a in weights),
                "invalid dual weights")
        denominator = sum(weights)
        require(denominator > 0, "empty dual distribution")
        numerator = denominator ** denominator
        divisor = n ** denominator
        for a, d in zip(weights, requirements):
            numerator *= d.numerator ** a
            divisor *= d.denominator ** a
            if a:
                divisor *= a ** (horizon * a)
        for partition, count in zip(parts, counts):
            if count:
                for block in set(partition):
                    mass = sum(a for a, assigned in zip(weights, partition) if assigned == block)
                    if mass:
                        numerator *= mass ** (count * mass)
        require(numerator > divisor, "dual witness does not strictly exclude feasibility")
    require(seen == expected, "missing histogram witnesses")
    error = 1 - (full + partial) / n
    require(isinstance(data["strict_error_lower_bound"], str), "error bound must be rational string")
    require(Fraction(data["strict_error_lower_bound"]) == error, "incorrect TV conversion")
    return {"verified": True, "strict_error_lower_bound": str(error),
            "complete_partitions": len(parts), "complete_histograms": len(expected),
            "arithmetic": "integer powers and exact cross-multiplication only",
            "certificate_sha256": sha256(raw).hexdigest(),
            "scope": "global bound conditional on the analytically proved normal form and entropy dual"}


if __name__ == "__main__":
    print(json.dumps(verify(Path(sys.argv[1])), indent=2, sort_keys=True))
