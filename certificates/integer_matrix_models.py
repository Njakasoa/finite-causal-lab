"""Independent complete-law checks for the round-seven rational witnesses.

Imports only previously audited certificate helpers, never the builders or src.
This checker does not claim to prove global optimality of an incidence matrix.
"""

from fractions import Fraction as F
from hashlib import sha256
import json
from pathlib import Path
import sys

try:
    from .robust_spectral import check_case
    from .robust_preparations import rational, require
except ImportError:
    from robust_spectral import check_case
    from robust_preparations import rational, require


def verify(path):
    raw = Path(path).read_bytes()
    require(len(raw) < 1000000, "oversized operational certificate")
    data = json.loads(raw)
    require(data["schema"] == "integer-matrix-operational-v1", "wrong operational schema")
    expected = (
        ("seven_multiple", 7, [[0, 0, 2], [0, 1, 1], [2, 1, 0]]),
        ("eight_simple", 8, [[0, 1, 1], [1, 1, 1], [1, 1, 1]]),
        ("eight_multiple", 8, [[0, 1, 1], [1, 0, 2], [1, 2, 0]]),
    )
    require(len(data["cases"]) == len(expected), "missing operational case")
    report = []
    for case, (name, n, reference) in zip(data["cases"], expected):
        require(case["name"] == name and type(case["labels"]) is int
                and case["labels"] == n, "wrong operational instance")
        matrix, gram, vector, gv, successes, supports = check_case(case, n, 3)
        require(matrix == reference, "wrong extremal incidence matrix")
        success = min(successes)
        require(success == min(v/g for v, g in zip(vector, gv))
                == rational(case["witness_minimum_success"]), "wrong witness minimum")
        require(rational(case["static_success"]) == F(1, 9) < success,
                "no certified improvement over the static benchmark")
        if n == 7:
            require(success > F(173, 1000), "witness does not cross the binary separation threshold")
            # The exhaustive spectral checker separately establishes that the
            # binary optimum is 3 + 2 sqrt(2). This is just a rational comparison.
            z = F(1000, 173)-3
            require(0 < z and z*z < 8, "invalid comparison to the binary spectral optimum")
        report.append({"name": name, "preparation_laws": n,
                       "minimum_success": str(success), "robust_distance": str(1-success),
                       "complete_law_support_sizes": supports})
    return {"verified": True, "models": 3, "preparation_laws_verified": 23,
            "cases": report, "certificate_sha256": sha256(raw).hexdigest(),
            "scope": "complete conditional word laws and rational comparisons; global extrema use the separate exhaustive spectral checker"}


if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) == 2 else Path(__file__).resolve().parents[1]/"experiments/round7/operational_certificate.json"
    print(json.dumps(verify(path), indent=2))
