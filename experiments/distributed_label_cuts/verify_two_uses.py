"""Exact attaining law and polynomial certificates for the two-use switched path."""

from collections import defaultdict
from fractions import Fraction as F
from itertools import product
import json
from math import comb


def local_inputs(mode, bit):
    """The mode is public. Only the two incident sites receive the bit."""
    return ((mode, bit if mode == "L" else None),
            (mode, bit),
            (mode, bit if mode == "R" else None))


def output_row(site, first, second, bias):
    modes = first[0] + second[0]
    if modes != "LR":
        label = {"LL": 0, "RR": 1, "RL": 2}[modes]
        return tuple(F(i == label) for i in range(3))
    if site == 1:
        primary = F((first[1], second[1]) != (1, 1))
    else:
        bit = first[1] if site == 0 else second[1]
        assert bit in (0, 1)
        primary = F(1) if bit == 0 else bias
    return (primary, 1 - primary, F(0))


def replay(bias):
    """Enumerate the 16 equally weighted inputs and all 27 joint outputs."""
    inputs = list(product("LR", (0, 1)))
    outputs = list(product(range(3), repeat=3))
    conditional = defaultdict(lambda: dict.fromkeys(outputs, F(0)))
    for (mode1, bit1), (mode2, bit2) in product(inputs, repeat=2):
        left, right = local_inputs(mode1, bit1), local_inputs(mode2, bit2)
        rows = [output_row(s, left[s], right[s], bias) for s in range(3)]
        assert all(min(row) >= 0 and sum(row) == 1 for row in rows)
        law = conditional[mode1 + mode2]
        for a, b, c in outputs:
            law[a, b, c] += rows[0][a] * rows[1][b] * rows[2][c] / 4
    assert len(conditional) == 4 and all(sum(law.values()) == 1 for law in conditional.values())
    joint = {z: sum(law[z] for law in conditional.values()) / 4 for z in outputs}
    assert sum(joint.values()) == 1
    wanted = {z: F(1, 3) if z[0] == z[1] == z[2] else F(0) for z in outputs}
    distance = sum(abs(joint[z] - wanted[z]) for z in outputs) / 2
    return conditional, joint, distance


def bernstein_check(polynomial, coefficients, left=F(0), right=F(1)):
    """Given the stated degree bound, agreement at d+1 points is an identity.

    The Bernstein basis is nonnegative on the interval. Nonnegative coefficients
    certify a continuum of parameters by rational arithmetic.
    """
    degree = len(coefficients) - 1
    assert min(coefficients) >= 0
    for i in range(degree + 1):
        x = F(i, degree)
        value = sum(c * comb(degree, j) * x**j * (1 - x)**(degree-j)
                    for j, c in enumerate(coefficients))
        assert value == polynomial(left + (right - left)*x)
    return list(map(str, coefficients))


def deterministic_check():
    """Combine all attainable diagonal counts, retaining no duplicate profiles."""
    totals = {(0, 0, 0)}
    profile_counts = {}
    for first, second in product("LR", repeat=2):
        inputs = [list(zip(local_inputs(first, x), local_inputs(second, y)))
                  for x, y in product(range(2), repeat=2)]
        # Index exactly the registers that are distinguishable at each site.
        registers = [list(dict.fromkeys(atom[s] for atom in inputs)) for s in range(3)]
        indices = [tuple(registers[s].index(atom[s]) for s in range(3)) for atom in inputs]
        rules = [list(product(range(3), repeat=len(r))) for r in registers]
        profiles = set()
        for a, b, c in product(*rules):
            counts = [0, 0, 0]
            for i, j, k in indices:
                if a[i] == b[j] == c[k]:
                    counts[a[i]] += 1
            profiles.add(tuple(counts))
        # The public mode pair lets the three sites choose its local rules independently
        # of their rules in the other mode pairs.
        totals = {tuple(x+y for x, y in zip(previous, current))
                  for previous in totals for current in profiles}
        profile_counts[first+second] = len(profiles)
    maximum = max(sum(min(16, 3*n) for n in profile) for profile in totals)
    assert F(1) - F(maximum, 48) == F(1, 8)
    return {"per_mode_diagonal_profiles": profile_counts, "combined_profiles": len(totals)}


def verify():
    conditional, joint, distance = replay(F(1, 6))
    diagonal = [joint[i, i, i] for i in range(3)]
    assert diagonal == [F(n, 576) for n in (192, 169, 144)]
    assert [conditional["LR"][i, i, i] for i in range(3)] == [F(1, 3), F(25, 144), 0]
    assert distance == 1 - sum(diagonal) == F(71, 576)

    # Endpoints in h of the affine expression 4[25(1-A)-96B] for a mixed mode.
    certificates = {
        "mixed_h0": bernstein_check(lambda t: 25*(3-2*t) - 96*(1-t)**2,
                                    [0, F(275, 6), 25], F(1, 6)),
        "mixed_h1": bernstein_check(lambda t: 25*(3-2*t-t*t),
                                    [F(2375, 36), F(125, 3), 0], F(1, 6)),
    }
    # In the same-mode branch the threshold B <= 1/6 is a quartic in t.
    for k, coefficients in [(2, [0, 1, 1, F(3, 2), 1]), (3, [1, F(7, 2), 5, 7, 8])]:
        def threshold(t):
            return 2*(k+t*t) - (4-k-2*t+t*t)*(3*k+3*t*t-4)
        certificates[f"same_k{k}"] = bernstein_check(threshold, coefficients)

    cap, slope = F(4, 3), F(25, 96)
    low_mode_bound = 3 + F(73, 144)
    # The bound for the two repeated primaries is piecewise affine in their
    # total mass x on [0,2]. These are its only endpoints and breakpoint.
    high_mode_bound = max(2 + min(cap, x) + slope*(2-x) for x in (0, cap, 2))
    assert low_mode_bound == high_mode_bound == F(505, 144)
    assert 1 - high_mode_bound/4 == distance

    _, deterministic_joint, deterministic_distance = replay(F(0))
    assert [deterministic_joint[i, i, i] for i in range(3)] == [F(n, 16) for n in (5, 5, 4)]
    assert F(5, 48) < distance <= deterministic_distance == F(6, 48)
    return {
        "status": "PASS", "inputs": 16, "outputs": len(joint),
        "nonzero_output_masses": {"".join(map(str, z)): str(p) for z, p in joint.items() if p},
        "conditional_LR_diagonal": [str(conditional["LR"][i, i, i]) for i in range(3)],
        "overlap_upper_bound": str(high_mode_bound/4), "attained_tv": str(distance),
        "deterministic_minimum_tv": str(deterministic_distance),
        "deterministic_enumeration": deterministic_check(),
        "bernstein_coefficients": certificates,
    }


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so that certificate checks are enabled.")
    print(json.dumps(verify(), indent=2, sort_keys=True))
