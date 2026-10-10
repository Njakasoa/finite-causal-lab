"""Independent rational spectral and word-law checks for two informed rounds.

The shared helper is another independent checker; no generator or src import.
The global graph optimization lemma is not mechanically proved here.
"""

from fractions import Fraction as F
from hashlib import sha256
import json
from pathlib import Path
import sys

try:
    from .robust_preparations import check_model, rational, require
except ImportError:
    from robust_preparations import check_model, rational, require


def check_case(data, n, m):
    encoder, kernels, successes, supports = check_model(data["model"], (n, m, 2))
    assignments = [{label: state for state, block in enumerate(part) for label in block}
                   for part in data["model"]["partitions"]]
    matrix = [[0]*m for _ in range(m)]
    for label in range(n):
        matrix[assignments[0][label]][assignments[1][label]] += 1
    require(data["incidence_matrix"] == matrix
            and all(type(a) is int for row in data["incidence_matrix"] for a in row), "wrong incidence matrix")
    gram = [[sum(matrix[a][i]*matrix[a][j] for a in range(m)) for j in range(m)] for i in range(m)]
    require(data["gram_matrix"] == gram and all(type(a) is int for row in data["gram_matrix"] for a in row),
            "wrong A-transpose-A matrix")
    vector = list(map(rational, data["right_vector"]))
    require(len(vector) == m and min(vector) > 0, "right vector must be strictly positive")
    av = [sum(a*v for a, v in zip(row, vector)) for row in matrix]
    gv = [sum(a*v for a, v in zip(row, vector)) for row in gram]
    require(list(map(rational, data["matrix_times_vector"])) == av
            and list(map(rational, data["gram_times_vector"])) == gv, "wrong matrix/vector products")
    require(min(av) > 0 and min(gv) > 0, "invalid emission normalization factors")
    for state, row in enumerate(kernels[0]):
        for label, dest, probability in row:
            require(probability == vector[assignments[1][label]]/av[state], "wrong first spectral emission")
    for state, row in enumerate(kernels[1]):
        for label, dest, probability in row:
            require(probability == av[assignments[0][label]]/gv[state], "wrong second spectral emission")
    return matrix, gram, vector, gv, successes, supports


def determinant3(matrix):
    a, b, c = matrix[0]
    d, e, f = matrix[1]
    g, h, i = matrix[2]
    return a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)


def verify(path):
    raw = Path(path).read_bytes()
    require(len(raw) <= 1000000, "spectral certificate too large")
    data = json.loads(raw)
    require(data["schema"] == "robust-two-round-spectrum-v1", "wrong spectral schema")
    primary = data["primary"]
    matrix, gram, v, gv, successes, supports = check_case(primary, 8, 5)
    expected_matrix = [[1, 0, 0, 0, 0], [1, 1, 0, 0, 0], [0, 1, 0, 0, 0],
                       [0, 0, 1, 1, 0], [0, 0, 0, 1, 1]]
    require(matrix == expected_matrix and primary["path_edge_counts"] == [4, 4]
            and all(type(k) is int for k in primary["path_edge_counts"]), "wrong two-path construction")
    require(gv == [3*x for x in v] and rational(primary["operator_norm_squared"]) == 3,
            "positive Gram eigenvector does not certify eigenvalue three")
    # diag(v)^(-1) G diag(v) has row sums exactly 3, bounding every eigenvalue
    # in modulus by 3; Gv=3v attains this bound. This is matrix arithmetic,
    # not a proof that no other bipartite graph can have smaller norm.
    require(successes == [F(1, 3)]*8 and rational(primary["optimal_success_for_partition"]) == F(1, 3),
            "wrong primary successes")
    static = F(1, ((8+5-1)//5)**2)
    require(rational(primary["static_success_benchmark"]) == static == F(1, 4), "wrong static arithmetic benchmark")
    bonus = data["bonus"]
    b, g, bv, bgv, bs, bsupports = check_case(bonus, 5, 3)
    require(b == [[1, 0, 0], [1, 1, 0], [0, 1, 1]], "wrong five-edge path")
    trace = sum(g[i][i] for i in range(3))
    minors = sum(g[i][i]*g[j][j]-g[i][j]*g[j][i] for i in range(3) for j in range(i+1, 3))
    polynomial = [-determinant3(g), minors, -trace, 1]
    require(polynomial == [-1, 6, -5, 1] == bonus["characteristic_polynomial_ascending"]
            and all(type(c) is int for c in bonus["characteristic_polynomial_ascending"]), "wrong Gram characteristic polynomial")
    lo, hi = map(rational, bonus["largest_eigenvalue_interval"])
    evaluate = lambda z: z**3-5*z**2+6*z-1
    require(3 < lo < hi < 4 and hi-lo == F(1, 2**80) and evaluate(lo) <= 0 <= evaluate(hi),
            "invalid eigenvalue bracket")
    require(3*lo**2-10*lo+6 > 0 and 6*lo-10 > 0, "polynomial monotonicity not checked")
    # The largest Gram eigenvalue lies in [3,4]: ones has Rayleigh quotient
    # 3, while the largest row sum is 4. The polynomial has only one zero
    # there by the preceding derivative checks and positivity for z>=hi.
    require(F(sum(map(sum, g)), 3) == 3 and max(map(sum, g)) == 4, "wrong spectral localization")
    require(list(map(rational, bonus["optimal_partition_success_interval"])) == [1/hi, 1/lo],
            "wrong reciprocal success enclosure")
    require(min(bs) == rational(bonus["rational_witness_minimum_success"]) == F(1000, 3247),
            "wrong rational bonus witness")
    return {"verified": True, "spectral_models": 2, "preparation_laws_verified": 13,
            "primary_success": "1/3", "primary_robust_distance": "2/3", "primary_law_support_sizes": supports,
            "static_success_benchmark": "1/4", "bonus_rational_success": "1000/3247",
            "bonus_optimal_partition_success_interval": [str(1/hi), str(1/lo)],
            "certificate_sha256": sha256(raw).hexdigest(),
            "scope": "word laws and matrix certificates; global graph optimum and fixed-partition spectral formula remain analytical"}


if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) == 2 else Path(__file__).resolve().parents[1]/"experiments/round6/spectral_certificate.json"
    print(json.dumps(verify(path), indent=2))
