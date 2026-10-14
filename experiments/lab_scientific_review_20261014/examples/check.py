#!/usr/bin/env python3
"""Exact, finite checks for the four manuscript applications.

This script verifies rational rows and finitely many genuine transcript/state
laws. Universal minimax, GH classification, and TV-stability are cited theorems,
not claims established by this finite calculation.
"""

from __future__ import annotations

from collections import defaultdict
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
import json
import sys

HERE = Path(__file__).resolve().parent
LABELS = range(3)
STATES = range(2)
ACTIONS = range(3)
OBSERVATIONS = range(3)
T = 3
BITS = ((1, 1, 0), (1, 0, 1), (0, 1, 1))
ZERO = Fraction(0)
ONE = Fraction(1)


def fs(x: Fraction | int) -> str:
    x = Fraction(x)
    return f"{x.numerator}/{x.denominator}"


def ceil_div(a: int, b: int) -> int:
    assert b > 0
    return (a + b - 1) // b


def tv(p: dict, q: dict) -> Fraction:
    return sum((abs(p.get(x, ZERO) - q.get(x, ZERO)) for x in p.keys() | q.keys()), ZERO) / 2


def policy(name: str, h: tuple[tuple[int, int], ...]) -> int:
    t = len(h)
    assert t < T
    if name == "P0":
        return 0 if t == 0 else (h[-1][1] + t - 1) % 3
    if name == "P1":
        return 1 if t == 0 else ((h[0][1] + 1) if t == 1 else (h[0][1] + h[1][1])) % 3
    if name == "P2":
        return 2 if t == 0 else ((2 * h[0][1]) if t == 1 else (h[0][1] + 2 * h[1][1] + 1)) % 3
    if name == "P3":
        return 0 if t == 0 else ((h[0][1] + h[0][0] + 1) if t == 1 else (h[-1][1] + h[0][1] + h[-1][0])) % 3
    raise ValueError(name)


POLICIES = ("P0", "P1", "P2", "P3")
PREPARATIONS = {
    "dirac_0": (ONE, ZERO, ZERO),
    "dirac_2": (ZERO, ZERO, ONE),
    "uniform": (Fraction(1, 3), Fraction(1, 3), Fraction(1, 3)),
    "skew": (Fraction(1, 2), Fraction(1, 3), Fraction(1, 6)),
}


def example_encoder(i: int) -> dict[int, Fraction]:
    return {s: ONE if s == BITS[i][0] else ZERO for s in STATES}


def example_kernel(t: int, s: int, a: int) -> dict[tuple[int, int], Fraction]:
    block = tuple(j for j in LABELS if BITS[j][t] == s)
    assert block
    out = defaultdict(Fraction)
    for j in block:
        y = (j + a) % 3
        next_s = BITS[j][t + 1] if t + 1 < T else 0
        out[(y, next_s)] += Fraction(1, len(block))
    return dict(out)


def rounding_encoder(i: int, perturbed: bool) -> dict[int, Fraction]:
    assert i in LABELS
    p0 = Fraction(501, 1000) if perturbed else Fraction(1, 2)
    return {0: p0, 1: ONE - p0}


def rounding_kernel(t: int, s: int, a: int, perturbed: bool) -> dict[tuple[int, int], Fraction]:
    assert 0 <= t < T and s in STATES and a in ACTIONS
    if s == 0:
        p0 = (Fraction(1, 2), Fraction(1, 4), Fraction(3, 4))[a]
        if perturbed:
            p0 += Fraction(1, 5000)
    else:
        p0 = (Fraction(1, 3), Fraction(2, 3), Fraction(1, 2))[a]
    return {(0, 0): p0, (1, 1): ONE - p0}


def transcript_state_law(i: int, policy_name: str, encoder, kernel) -> dict[tuple, Fraction]:
    """Actual DP over full action/observation history and persistent state."""
    d = {((), s): mass for s, mass in encoder(i).items() if mass}
    assert sum(d.values(), ZERO) == ONE
    for t in range(T):
        nxt = defaultdict(Fraction)
        for (history, s), old_mass in d.items():
            a = policy(policy_name, history)
            for (y, next_s), row_mass in kernel(t, s, a).items():
                nxt[(history + ((a, y),), next_s)] += old_mass * row_mass
        d = dict(nxt)
        assert sum(d.values(), ZERO) == ONE
        assert all(mass >= 0 for mass in d.values())
    return d


def marginal_transcript(law: dict[tuple, Fraction]) -> dict[tuple, Fraction]:
    out = defaultdict(Fraction)
    for (history, _s), mass in law.items():
        out[history] += mass
    return dict(out)


def ideal_history(i: int, policy_name: str) -> tuple:
    history = ()
    for _ in range(T):
        a = policy(policy_name, history)
        history += ((a, (i + a) % 3),)
    return history


def mixture_law(preparation: tuple[Fraction, ...], conditional: dict[int, dict]) -> dict:
    out = defaultdict(Fraction)
    for i, prep_mass in enumerate(preparation):
        for history, mass in conditional[i].items():
            out[history] += prep_mass * mass
    return dict(out)


def tensor_data(q: int) -> dict:
    m, t, r = 2, 3, 1
    n = m * q + r
    k = t * r * (q + 1) // n
    b = t * r * (q + 1) - n * k
    a = n - b
    high_div = (k * a) % (t * r) == 0
    low_div = ((t - k) * a) % (t * (m - r)) == 0
    return {"q": q, "n": n, "k": k, "a": a, "b": b,
            "Tr_divides_ka": high_div,
            "Tlow_divides_complement": low_div,
            "GH_integer_attainment": high_div and low_div}


def tensor_summary(entries: dict[tuple[int, int, int], int]) -> dict:
    mass = sum(entries.values())
    margins = [[sum(v for e, v in entries.items() if e[t] == s) for s in STATES] for t in range(T)]
    layers = [sum(v for e, v in entries.items() if sum(e) == j) for j in range(T + 1)]
    return {"mass": mass, "margins": margins, "layer_masses": layers,
            "entries": {"".join(str(bit) for bit in e): v for e, v in sorted(entries.items())}}


def check_small_machine() -> dict:
    tensor = {BITS[i]: 1 for i in LABELS}
    ts = tensor_summary(tensor)
    assert ts["mass"] == 3 and ts["margins"] == [[1, 2]] * T
    assert ts["layer_masses"] == [0, 0, 3, 0]
    gh = tensor_data(1)
    assert gh["GH_integer_attainment"] and (gh["n"], gh["k"], gh["a"], gh["b"]) == (3, 2, 3, 0)
    row_count = 0
    for i in LABELS:
        row = example_encoder(i)
        assert sum(row.values(), ZERO) == ONE and all(v >= 0 for v in row.values())
    for t in range(T):
        for s in STATES:
            for a in ACTIONS:
                row = example_kernel(t, s, a)
                assert sum(row.values(), ZERO) == ONE and all(v >= 0 for v in row.values())
                assert all(y in OBSERVATIONS and nxt in STATES for y, nxt in row)
                row_count += 1
    cases = []
    conditional_success = []
    for name in POLICIES:
        conditional = {}
        for i in LABELS:
            joint = transcript_state_law(i, name, example_encoder, example_kernel)
            law = marginal_transcript(joint)
            assert sum(law.values(), ZERO) == ONE
            ideal = ideal_history(i, name)
            assert law.get(ideal, ZERO) == Fraction(1, 4)
            conditional[i] = law
            conditional_success.append({"policy": name, "label": i, "ideal_transcript_mass": fs(law[ideal]),
                                        "terminal_joint_atoms": len(joint)})
        for prep_name, prep in PREPARATIONS.items():
            sim = mixture_law(prep, conditional)
            ideal = defaultdict(Fraction)
            for i, p in enumerate(prep):
                ideal[ideal_history(i, name)] += p
            value = tv(sim, ideal)
            assert value <= Fraction(3, 4)
            if prep_name.startswith("dirac_"):
                assert value == Fraction(3, 4)
            cases.append({"policy": name, "preparation": prep_name, "tv": fs(value),
                          "simulated_transcripts": len(sim), "ideal_transcripts": len(ideal)})
    assert len(cases) == 16 and len(conditional_success) == 12
    return {"labels_to_cells": {str(i): "".join(str(x) for x in BITS[i]) for i in LABELS},
            "tensor": ts, "gh_parameters": gh, "norm_cubed_from_GH": 4,
            "optimal_success_from_GH_G041": fs(Fraction(1, 4)),
            "optimal_error_from_G041": fs(Fraction(3, 4)),
            "normalized_transition_rows_checked": row_count,
            "conditional_success": conditional_success, "policy_preparation_cases": cases}


def check_gh_pair() -> dict:
    q4 = tensor_data(4)
    q5 = tensor_data(5)
    assert (q4["n"], q4["k"], q4["a"], q4["b"]) == (9, 1, 3, 6)
    assert (q5["n"], q5["k"], q5["a"], q5["b"]) == (11, 1, 4, 7)
    assert q4["GH_integer_attainment"] and not q5["GH_integer_attainment"]
    q4_entries = {(1, 0, 0): 1, (0, 1, 0): 1, (0, 0, 1): 1,
                  (1, 1, 0): 2, (1, 0, 1): 2, (0, 1, 1): 2}
    ts = tensor_summary(q4_entries)
    assert ts["mass"] == 9 and ts["margins"] == [[4, 5]] * T
    assert ts["layer_masses"] == [0, 3, 6, 0]
    return {"q4": q4, "q4_witness": ts, "q5": q5,
            "conclusion_source": "Lean G032 finite_gh_integer_minimum_eq_iff / finite_gh_integer_gap_pos_iff"}


def check_sizing() -> dict:
    n, t, tolerance = 12, 3, Fraction(1, 2)
    K = 2  # sigma_2=1/2, sigma_3<1/2 by the analytic monotone path formula.
    minimum_states = ceil_div((t - 1) * n + ceil_div(n, K), t)
    assert minimum_states == 10
    cases = []
    for m, L, sigma in ((10, 2, Fraction(1, 2)), (9, 4, Fraction(1, 3))):
        D = t * (n - m)
        computed_L = ceil_div(n, n - D)
        assert computed_L == L
        assert (sigma >= ONE - tolerance) == (m == 10)
        cases.append({"states": m, "D": D, "L": L, "success_from_FCL054": fs(sigma),
                      "error_from_FCL054": fs(ONE - sigma)})
    static_success = ONE / ceil_div(n, 10) ** t
    assert static_success == Fraction(1, 8)
    return {"n": n, "T": t, "error_tolerance": fs(tolerance), "K_from_FCL054": K,
            "minimum_states_from_FCL054": minimum_states, "cases": cases,
            "static_success_at_m10_from_FCL033": fs(static_success),
            "static_error_at_m10": fs(ONE - static_success),
            "proof_level": "Exact rational arithmetic conditional on analytic FCL-054 and FCL-033; no new Lean instance theorem"}


def check_rounding() -> dict:
    alpha, beta = Fraction(1, 1000), Fraction(1, 5000)
    bound = alpha + T * beta
    assert bound == Fraction(1, 625)
    encoder_rows = []
    transition_rows = []
    for i in LABELS:
        base = rounding_encoder(i, False)
        pert = rounding_encoder(i, True)
        assert sum(base.values(), ZERO) == sum(pert.values(), ZERO) == ONE
        assert tv(base, pert) == alpha
        encoder_rows.append({"label": i, "base": [fs(base[s]) for s in STATES],
                             "perturbed": [fs(pert[s]) for s in STATES], "tv": fs(tv(base, pert))})
    outcome_space = {(o, s) for o in OBSERVATIONS for s in STATES}
    for t in range(T):
        for s in STATES:
            for a in ACTIONS:
                base = rounding_kernel(t, s, a, False)
                pert = rounding_kernel(t, s, a, True)
                assert sum(base.values(), ZERO) == sum(pert.values(), ZERO) == ONE
                assert all(base.get(x, ZERO) >= 0 and pert.get(x, ZERO) >= 0 for x in outcome_space)
                assert all(base.get(x, ZERO) != 0 or pert.get(x, ZERO) == 0 for x in outcome_space)  # zeros stay zero
                distance = tv(base, pert)
                assert distance <= beta
                transition_rows.append({"round": t, "state": s, "action": a,
                                        "base_diag": [fs(base[(0, 0)]), fs(base[(1, 1)])],
                                        "perturbed_diag": [fs(pert[(0, 0)]), fs(pert[(1, 1)])],
                                        "joint_row_tv": fs(distance)})
    assert rounding_kernel(0, 0, 0, False)[(0, 0)] == Fraction(1, 2)
    assert rounding_kernel(0, 0, 0, True)[(0, 0)] == Fraction(2501, 5000)
    cases = []
    for name in POLICIES:
        conditional_base = {i: marginal_transcript(transcript_state_law(
            i, name, lambda j: rounding_encoder(j, False),
            lambda t, s, a: rounding_kernel(t, s, a, False))) for i in LABELS}
        conditional_pert = {i: marginal_transcript(transcript_state_law(
            i, name, lambda j: rounding_encoder(j, True),
            lambda t, s, a: rounding_kernel(t, s, a, True))) for i in LABELS}
        for prep_name, prep in PREPARATIONS.items():
            base = mixture_law(prep, conditional_base)
            pert = mixture_law(prep, conditional_pert)
            distance = tv(base, pert)
            assert distance <= bound
            cases.append({"policy": name, "preparation": prep_name, "transcript_tv": fs(distance)})
    assert len(cases) == 16
    return {"alpha": fs(alpha), "beta": fs(beta), "horizon": T, "alpha_plus_T_beta": fs(bound),
            "encoder_rows": encoder_rows, "transition_rows": transition_rows,
            "zero_joint_coordinates_preserved": True,
            "policy_preparation_cases": cases,
            "max_checked_transcript_tv": fs(max(Fraction(x["transcript_tv"]) for x in cases))}


def digest(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def build_certificate() -> dict:
    assert len(PREPARATIONS) == 4 and all(sum(p, ZERO) == ONE for p in PREPARATIONS.values())
    body = {
        "status": "PASS_EXACT_FINITE_CHECKS",
        "scope": "Four application examples; Python Fraction certifies finite instances only",
        "source_statements": ["FCL-033", "FCL-053", "FCL-054", "G030", "G032", "G041", "G042", "G043"],
        "commands": ["python3 -B experiments/lab_scientific_review_20261014/examples/check.py --write",
                     "python3 -B experiments/lab_scientific_review_20261014/examples/check.py --verify"],
        "policies": list(POLICIES),
        "preparations": {k: [fs(x) for x in v] for k, v in PREPARATIONS.items()},
        "three_label_machine": check_small_machine(),
        "nine_vs_eleven_labels": check_gh_pair(),
        "twelve_label_sizing": check_sizing(),
        "joint_kernel_rounding": check_rounding(),
        "universal_theorems_not_reproved_by_script": True,
    }
    body["artifact_sha256"] = {p.name: digest(p) for p in
                                (HERE / "check.py", HERE / "applications.tex", HERE / "applications.md")}
    return body


def main() -> int:
    if len(sys.argv) != 2 or sys.argv[1] not in ("--write", "--verify"):
        print("Usage: python3 -B check.py --write|--verify", file=sys.stderr)
        return 2
    data = build_certificate()
    certificate = HERE / "certificate.json"
    canonical = json.dumps(data, ensure_ascii=False, sort_keys=True, indent=2) + "\n"
    if sys.argv[1] == "--write":
        certificate.write_text(canonical)
    else:
        if certificate.read_text() != canonical:
            print("FAIL: certificate differs from exact recomputation", file=sys.stderr)
            return 1
    print(json.dumps({"status": data["status"],
                      "three_label_cases": len(data["three_label_machine"]["policy_preparation_cases"]),
                      "rounding_cases": len(data["joint_kernel_rounding"]["policy_preparation_cases"]),
                      "q4_attains_GH": data["nine_vs_eleven_labels"]["q4"]["GH_integer_attainment"],
                      "q5_attains_GH": data["nine_vs_eleven_labels"]["q5"]["GH_integer_attainment"],
                      "sizing_minimum_states_from_FCL054": data["twelve_label_sizing"]["minimum_states_from_FCL054"],
                      "rounding_bound": data["joint_kernel_rounding"]["alpha_plus_T_beta"]},
                     ensure_ascii=False, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
