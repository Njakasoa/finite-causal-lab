"""Independent exact informed-encoder certificate checker, without src imports.

Every complete word law is enumerated separately for every preparation. The
controlled ternary case also minimizes/maximizes the full controller tree.
"""

from fractions import Fraction as F
from hashlib import sha256
import json
from pathlib import Path
import sys


def require(condition, message):
    if not condition:
        raise ValueError(message)


def rational(value):
    require(type(value) is str and len(value) < 5000, "exact rational string required")
    try:
        result = F(value)
    except (ValueError, ZeroDivisionError):
        raise ValueError("invalid rational") from None
    require(str(result) == value, "noncanonical rational")
    return result


def check_model(data, expected):
    n, m, horizon = expected
    require(all(type(data[key]) is int and data[key] == value
                for key, value in zip(("labels", "states", "horizon"), expected)), "wrong model dimensions")
    require(data["actions"] == [0] and type(data["actions"][0]) is int, "wrong action interface")
    require(data["shared_kernels_for_all_preparations"] is True and data["external_clock"] is True,
            "wrong memory or common-model contract")
    require(data["preparations"] == list(range(n)) and all(type(i) is int for i in data["preparations"]),
            "missing preparation")
    encoder = [list(map(rational, row)) for row in data["encoder"]]
    require(len(encoder) == n and all(len(row) == m and min(row) >= 0 and sum(row) == 1 for row in encoder),
            "invalid encoder stochastic rows")
    parts = data["partitions"]
    require(len(parts) == horizon, "wrong partition horizon")
    assignments = []
    for part in parts:
        require(len(part) == m and all(block for block in part), "wrong partition state budget")
        flat = [i for block in part for i in block]
        require(all(type(i) is int for i in flat) and sorted(flat) == list(range(n)), "partition does not cover labels")
        assignments.append({label: state for state, block in enumerate(part) for label in block})
    for prep, row in enumerate(encoder):
        require(row == [F(state == assignments[0][prep]) for state in range(m)], "encoder disagrees with first partition")
    require(len(data["kernels"]) == horizon, "wrong kernel horizon")
    kernels = []
    for t, layer in enumerate(data["kernels"]):
        require(len(layer) == m, "wrong number of kernel rows")
        parsed = []
        for state, row in enumerate(layer):
            outcomes = []
            for entry in row:
                require(type(entry) is list and len(entry) == 3, "invalid sparse transition")
                label, dest = entry[:2]
                mass = rational(entry[2])
                require(type(label) is int and 0 <= label < n and type(dest) is int and 0 <= dest < m
                        and 0 < mass <= 1, "invalid sparse outcome")
                require(dest == (assignments[t+1][label] if t+1 < horizon else 0), "incorrect memory update")
                outcomes.append((label, dest, mass))
            require(sorted(label for label, _, _ in outcomes) == sorted(parts[t][state]), "row differs from partition block")
            require(sum(p for _, _, p in outcomes) == 1, "kernel row not normalized")
            parsed.append(outcomes)
        kernels.append(parsed)
    successes, distances, supports, digests = [], [], [], []
    for prep in range(n):
        law = {}

        def visit(word, state, mass):
            if len(word) == horizon:
                law[word] = law.get(word, F(0))+mass
                return
            for label, dest, probability in kernels[len(word)][state]:
                visit(word+(label,), dest, mass*probability)

        for state, mass in enumerate(encoder[prep]):
            if mass:
                visit((), state, mass)
        require(sum(law.values()) == 1, "complete word law not normalized")
        success = law.get((prep,)*horizon, F(0))
        distance = sum(abs(mass-F(word == (prep,)*horizon)) for word, mass in law.items())/2
        if (prep,)*horizon not in law:
            distance += F(1, 2)
        require(distance == 1-success, "direct L1 disagrees with preparation success")
        successes.append(success)
        distances.append(distance)
        supports.append(len(law))
        payload = [[list(word), str(mass)] for word, mass in sorted(law.items())]
        digests.append(sha256(json.dumps(payload, separators=(",", ":")).encode()).hexdigest())
    require(list(map(rational, data["successes"])) == successes
            and list(map(rational, data["preparation_distances"])) == distances,
            "wrong preparation-wise successes or distances")
    require(rational(data["robust_distance"]) == max(distances), "wrong worst-preparation distance")
    require(data["law_support_sizes"] == supports and all(type(v) is int for v in data["law_support_sizes"])
            and data["law_sha256"] == digests, "complete law provenance differs")
    return encoder, kernels, successes, supports


def controlled_extrema(encoder, kernels, preparation):
    nodes = 0

    def recurse(t, source_mass, simulator_masses):
        nonlocal nodes
        nodes += 1
        if t == len(kernels):
            distance = abs(source_mass-sum(simulator_masses))/2
            return distance, distance
        alternatives = []
        for action in range(3):
            minimum, maximum = F(0), F(0)
            for observation in range(3):
                proposal = (observation-action) % 3
                next_masses = [F(0)]*2
                for state, mass in enumerate(simulator_masses):
                    for label, dest, probability in kernels[t][state]:
                        if label == proposal:
                            next_masses[dest] += mass*probability
                next_source = source_mass if proposal == preparation else F(0)
                lo, hi = recurse(t+1, next_source, next_masses)
                minimum += lo
                maximum += hi
            alternatives.append((minimum, maximum))
        return min(lo for lo, _ in alternatives), max(hi for _, hi in alternatives)

    lo, hi = recurse(0, F(1), encoder[preparation])
    return lo, hi, nodes


def verify(path):
    raw = Path(path).read_bytes()
    require(len(raw) <= 2000000, "certificate too large")
    data = json.loads(raw)
    require(data["schema"] == "robust-informed-preparations-v1" and len(data["cyclic_cases"]) == 3,
            "wrong schema or missing cases")
    results = []
    for row, expected in zip(data["cyclic_cases"], ((4, 3, 2), (3, 2, 3), (5, 2, 5))):
        n, m, horizon = expected
        encoder, kernels, successes, supports = check_model(row, expected)
        q, r = divmod(n, m)
        large = r*(q+1)
        require((horizon*large) % n == 0, "divisibility condition fails")
        d = horizon*large//n
        require(row["arithmetic"] == {"q": q, "r": r, "L": large, "D": d}
                and all(type(v) is int for v in row["arithmetic"].values()), "wrong arithmetic data")
        counts = [0]*n
        for part, layer in zip(row["partitions"], kernels):
            require(sorted(map(len, part)) == [q]*(m-r)+[q+1]*r, "unbalanced partition sizes")
            for block, outcomes in zip(part, layer):
                require(all(p == F(1, len(block)) for _, _, p in outcomes), "nonuniform cyclic block")
                for label in block:
                    counts[label] += len(block) == q+1
        require(counts == [d]*n, "unequal large-block visits")
        bound = F(1, q**(horizon-d)*(q+1)**d)
        require(successes == [bound]*n and rational(row["entropy_bound_success"]) == bound,
                "cyclic success differs from entropy equality expression")
        summary = {"labels": n, "states": m, "horizon": horizon, "success": str(bound),
                   "robust_distance": str(1-bound), "law_support_sizes": supports}
        if expected == (3, 2, 3):
            control = row["controlled_lift"]
            require(control["actions"] == [0, 1, 2] and all(type(u) is int for u in control["actions"])
                    and control["output_rule"] == "(proposal+action)%labels"
                    and control["target_rule"] == "(preparation+action)%labels"
                    and control["action_before_observation"] is True
                    and control["policy_extrema_scope"] == "deterministic policies; randomized equality follows from causal path identity",
                    "wrong controlled lift")
            extrema = [controlled_extrema(encoder, kernels, prep) for prep in range(3)]
            require([lo for lo, _, _ in extrema] == list(map(rational, control["minimum_policy_distances"]))
                    == [F(3, 4)]*3, "wrong minimum over adaptive policies")
            require([hi for _, hi, _ in extrema] == list(map(rational, control["maximum_policy_distances"]))
                    == [F(3, 4)]*3, "wrong maximum over adaptive policies")
            summary["controlled_tree_nodes_per_preparation"] = [nodes for _, _, nodes in extrema]
        results.append(summary)
    crossing = data["nondivisible_case"]
    _, _, successes, _ = check_model(crossing, (3, 2, 2))
    require(successes == [F(3, 8), F(25, 64), F(3, 8)], "wrong crossed witness")
    require(rational(crossing["same_pair_success_upper_bound"]) == F(1, 4), "wrong identical-pair bound")
    lo, hi = map(rational, crossing["optimum_success_interval"])
    require(0 < lo < hi < F(1, 2) and hi-lo == F(1, 2**80)
            and lo*lo-3*lo+1 >= 0 >= hi*hi-3*hi+1, "invalid algebraic optimum bracket")
    require(hi**3 < F(1, 16), "strict entropy gap is not certified")
    return {"verified": True, "cyclic_cases": results,
            "nondivisible_case": {"rational_robust_distance": "5/8", "optimal_success_interval": [str(lo), str(hi)],
                                  "strict_entropy_gap": True},
            "preparation_laws_verified": 15, "controlled_extrema_verified": 3,
            "certificate_sha256": sha256(raw).hexdigest(),
            "scope": "finite laws, controller extrema and arithmetic; universal minimax optimality uses analytical partition and entropy proofs"}


def verify_shared_seed(path):
    raw = Path(path).read_bytes()
    require(len(raw) <= 100000, "shared-seed certificate too large")
    data = json.loads(raw)
    require(data["schema"] == "external-shared-seed-v1", "wrong shared-seed schema")
    require(all(type(data[key]) is int and data[key] == value for key, value in
                (("labels", 3), ("conditional_states", 2), ("horizon", 3), ("seed_values", 3))),
            "wrong external-seed dimensions")
    require(data["seed_independent_of_preparation"] is True
            and data["seed_persists_and_is_accessible"] is True
            and data["admissible_in_private_two_state_class"] is False, "external seed was misclassified")
    require(len(data["branches"]) == 3, "missing seed branch")
    laws = [dict() for _ in range(3)]
    for seed, branch in enumerate(data["branches"]):
        require(type(branch["seed"]) is int and branch["seed"] == seed and rational(branch["weight"]) == F(1, 3),
                "wrong preparation-independent seed law")
        kept = [(seed+1) % 3, (seed+2) % 3]
        require(branch["kept_labels"] == kept and all(type(i) is int for i in branch["kept_labels"]), "wrong rotation")
        encoder = [list(map(rational, row)) for row in branch["encoder"]]
        require(len(encoder) == 3 and all(len(row) == 2 and min(row) >= 0 and sum(row) == 1 for row in encoder),
                "conditional encoder is not normalized")
        for prep, row in enumerate(encoder):
            intended = kept.index(prep) if prep in kept else 0
            require(row == [F(state == intended) for state in range(2)], "wrong seed-conditioned initialization")
        require(len(branch["kernels"]) == 3, "wrong seed-conditioned horizon")
        for layer in branch["kernels"]:
            require(len(layer) == 2, "wrong conditional memory budget")
            for state, row in enumerate(layer):
                require(row == [[kept[state], state, "1"]]
                        and type(row[0][0]) is int and type(row[0][1]) is int, "wrong fixed conditional kernel")
        for prep in range(3):
            # Enumerate each conditional word law, then mix the laws with the
            # common seed weights. The seed is not retossed between emissions.
            active = {((), state): mass for state, mass in enumerate(encoder[prep]) if mass}
            for layer in branch["kernels"]:
                following = {}
                for (word, state), mass in active.items():
                    for label, dest, probability in layer[state]:
                        key = (word+(label,), dest)
                        following[key] = following.get(key, F(0))+mass*rational(probability)
                active = following
            require(sum(active.values()) == 1, "conditional complete law is not normalized")
            for (word, _state), mass in active.items():
                laws[prep][word] = laws[prep].get(word, F(0))+mass/F(3)
    successes = [law.get((prep,)*3, F(0)) for prep, law in enumerate(laws)]
    require(all(sum(law.values()) == 1 for law in laws) and successes == [F(2, 3)]*3,
            "shared seed mixture success differs")
    require(list(map(rational, data["successes"])) == successes and rational(data["robust_distance"]) == F(1, 3),
            "wrong external-seed distance")
    private = rational(data["private_two_state_optimal_success"])
    require(private == F(1, 4) and min(successes) > private, "wrong comparison with private benchmark")
    return {"verified": True, "shared_seed_counterexamples": 1, "successes": ["2/3"]*3,
            "robust_distance": "1/3", "seed_values": 3, "conditional_states": 2,
            "private_benchmark_success": "1/4", "certificate_sha256": sha256(raw).hexdigest(),
            "scope": "external persistent seed allowed; outside the private two-state class; private optimality is analytical"}


if __name__ == "__main__" and len(sys.argv) == 3 and sys.argv[1] == "--shared-seed":
    print(json.dumps(verify_shared_seed(Path(sys.argv[2])), indent=2))
elif __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) == 2 else Path(__file__).resolve().parents[1]/"experiments/round6/certificate.json"
    print(json.dumps(verify(path), indent=2))
