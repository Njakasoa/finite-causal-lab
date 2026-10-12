#!/usr/bin/env python3
"""Generate untrusted witnesses; Lean checks every displayed identity.

Standard library only. No result from this generator is an axiom or a Lean
oracle. Running it regenerates only FiniteCertificates.lean and Witnesses.lean.
"""
from fractions import Fraction as Q
from pathlib import Path
import json
import math
import sys

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parent.parent
DATA = json.loads((REPO / "experiments/round52_candidate/algebra.json").read_text())
THETA = DATA["theta_polynomial"]
ENERGY = [
    73821674313221642562491608268800,
    -471818937572760788107900984344576,
    418574427939738130337171260945920,
    -147840623414847073728108325193408,
    24231561261935204053996864502853,
    -1774771675370671945918090770162,
    47397302270585949821003906173,
]


def trim(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a or [0]


def add(a, b):
    return trim([(a[i] if i < len(a) else 0) +
                 (b[i] if i < len(b) else 0) for i in range(max(len(a), len(b)))])


def scale(a, c):
    return trim([c * x for x in a])


def sub(a, b):
    return add(a, scale(b, -1))


def mul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return trim(out)


def power(a, n):
    out = [1]
    for _ in range(n):
        out = mul(out, a)
    return out


def divmod_poly(a, b, prime=None):
    norm = (lambda x: x % prime) if prime else Q
    a, b = trim(map(norm, a)), trim(map(norm, b))
    out = [0] * max(1, len(a) - len(b) + 1)
    while a != [0] and len(a) >= len(b):
        k = len(a) - len(b)
        c = (a[-1] * pow(b[-1], -1, prime)) % prime if prime else a[-1] / b[-1]
        out[k] = c
        a = sub(a, [0] * k + scale(b, c))
        a = trim(map(norm, a))
    return trim(out), a


def bezout(a, b, prime):
    r0, r1, s0, s1, t0, t1 = a, b, [1], [0], [0], [1]
    norm = lambda a: trim(x % prime for x in a)
    while r1 != [0]:
        q, r = divmod_poly(r0, r1, prime)
        r0, r1 = r1, r
        s0, s1 = s1, norm(sub(s0, mul(q, s1)))
        t0, t1 = t1, norm(sub(t0, mul(q, t1)))
    assert len(r0) == 1 and r0[0]
    c = pow(r0[0], -1, prime)
    return norm(scale(s0, c)), norm(scale(t0, c))


def number(x):
    x = Q(x)
    if x.denominator == 1:
        return str(x.numerator) if x >= 0 else f"({x.numerator})"
    return f"({x.numerator} / {x.denominator})"


def poly(a, variable="X"):
    terms = []
    for i, c in enumerate(a):
        if c:
            base = "" if i == 0 else (f" * {variable}" if i == 1 else f" * {variable} ^ {i}")
            terms.append((variable if i == 1 else f"{variable} ^ {i}") if c == 1 and i > 0 else number(c) + base)
    return " + ".join(terms) or "0"


def mod_identity(lhs, rhs, diff, indent="    "):
    assert all(c % 53 == 0 for c in diff)
    h = [c // 53 for c in diff]
    return [f"{indent}calc", f"{indent}  ({lhs} : (ZMod 53)[X]) = {rhs} + 53 * ({poly(h)}) := by ring",
            f"{indent}  _ = {rhs} := by rw [char53]; ring"]


def finite_certificate(name, coeffs):
    f = [c % 53 for c in coeffs]
    lines = [f"def {name}53 : (ZMod 53)[X] := {poly(f)}", "",
             f"theorem {name}53_degree : {name}53.natDegree = 6 := by",
             f"  unfold {name}53", "  compute_degree!", ""]
    previous = [0, 1]
    previous_name = "X"
    previous_exp = 1
    for d in range(1, 4):
        values = {1: (previous, previous_name, f"h{d}_1")}
        body = []
        if d == 1:
            body += ["  have h1_1 : " + name + "53 ∣ X ^ 1 - X := by simp"]
        else:
            body += [f"  have h{d}_1 : {name}53 ∣ {previous_name} ^ 1 - {previous_name} := by simp"]
        definitions = []
        for k, l, r in [(2, 1, 1), (4, 2, 2), (8, 4, 4), (16, 8, 8),
                         (32, 16, 16), (48, 32, 16), (52, 48, 4), (53, 52, 1)]:
            av, an, ah = values[l]
            bv, bn, bh = values[r]
            q, c = divmod_poly(mul(av, bv), f, 53)
            cn = f"{name}53r{d}" if k == 53 else f"{name}53r{d}_{k}"
            definitions += [f"def {cn} : (ZMod 53)[X] := {poly(c)}"]
            ch = f"h{d}_{k}"
            body += [f"  have {ch} : {name}53 ∣ ({previous_name}) ^ {k} - {cn} := by",
                     f"    apply residue_mul (a := {l}) (b := {r}) {ah} {bh}", f"    refine ⟨{poly(q)}, ?_⟩",
                     f"    unfold {name}53 {an if an != 'X' else ''} {bn if bn not in ('X',an) else ''} {cn}"]
            lhs = f"({poly(av)}) * ({poly(bv)}) - ({poly(c)})"
            rhs = f"({poly(f)}) * ({poly(q)})"
            body += mod_identity(lhs, rhs, sub(sub(mul(av, bv), c), mul(f, q)))
            values[k] = c, cn, ch
        current, current_name, current_h = values[53]
        if d == 1:
            body += [f"  exact {current_h}"]
        else:
            body += [f"  have hh := lift_residue_pow {name}53_residue_{d-1} {current_h}",
                     "  rw [← pow_mul] at hh", "  norm_num only at hh", "  exact hh"]
        lines += definitions + ["", f"theorem {name}53_residue_{d} : {name}53 ∣",
                                f"    X ^ {53**d} - {current_name} := by"] + body + [""]
        rem = sub(current, [0, 1])
        a, b = bezout(f, rem, 53)
        lines += [f"theorem {name}53_coprime_{d} : IsCoprime {name}53 (X ^ (53 ^ {d}) - X) := by",
                  f"  have hc : IsCoprime {name}53 ({current_name} - X) := by",
                  f"    refine ⟨{poly(a)}, {poly(b)}, ?_⟩", f"    unfold {name}53 {current_name}"]
        lhs = f"({poly(a)}) * ({poly(f)}) + ({poly(b)}) * (({poly(current)}) - X)"
        lines += mod_identity(lhs, "1", sub(add(mul(a, f), mul(b, rem)), [1]))
        lines += ["  norm_num only", f"  exact coprime_of_residue {name}53_residue_{d} hc", ""]
        previous, previous_name, previous_exp = current, current_name, previous_exp * 53
    lines += [f"theorem {name}53_irreducible : Irreducible {name}53 := by",
              f"  apply irreducible_degree_six {name}53_degree", "  intro d hd1 hd3",
              "  interval_cases d", f"  · exact {name}53_coprime_1",
              f"  · exact {name}53_coprime_2", f"  · exact {name}53_coprime_3", ""]
    return lines


def emit(path, content):
    if "--check" in sys.argv:
        if path.read_text() != content:
            raise AssertionError(f"Generated certificate differs: {path}")
    else:
        path.write_text(content)


def main():
    header = ["import DegreeSix.Criteria", "import Mathlib.Tactic.LinearCombination", "",
              "/-! Generated untrusted witnesses. Every identity is checked by `ring`",
              "and the Lean kernel. No native_decide, external oracle, or new axiom. -/", "",
              "set_option autoImplicit false", "noncomputable section", "set_option maxHeartbeats 4000000", "set_option maxRecDepth 4096", "", "namespace DegreeSix", "open Polynomial", ""]
    finite = header + finite_certificate("theta", THETA) + finite_certificate("energy", ENERGY)
    emit(ROOT / "DegreeSix/FiniteCertificates.lean", "\n".join(finite + ["end DegreeSix", ""]))
    den = [Q(c) for c in DATA["determinant"]]
    num = [Q(c) for c in DATA["energy_numerator"]]
    common = math.lcm(*(x.denominator for x in den + num))
    d = [int(common * x) for x in den]
    n = [int(common * x) for x in num]
    identity = [0]
    for i, c in enumerate(ENERGY):
        identity = add(identity, scale(mul(power(n, i), power(d, 6-i)), c))
    quotient, rem = divmod_poly(identity, THETA)
    assert rem == [0]
    lines = header[:1] + ["", "set_option autoImplicit false", "noncomputable section", "set_option maxHeartbeats 4000000", "set_option maxRecDepth 4096", "", "namespace DegreeSix", "open Polynomial", ""]
    for name, p, typ in [("thetaZ", THETA, "ℤ"), ("energyZ", ENERGY, "ℤ"),
                         ("thetaPoly", THETA, "ℚ"), ("energyPoly", ENERGY, "ℚ"),
                         ("denPoly", d, "ℚ"), ("numPoly", n, "ℚ")]:
        lines += [f"def {name} : {typ}[X] := {poly(p)}", ""]
    lines += ["/-- Cleared-denominator elimination identity, verified as a polynomial identity. -/",
              "theorem elimination_identity :", "    " + " +\n    ".join(
                  f"({c} : ℚ[X]) * numPoly ^ {i} * denPoly ^ {6-i}" for i, c in enumerate(ENERGY)),
              "    = thetaPoly * (" + poly(quotient) + ") := by",
              "  unfold thetaPoly numPoly denPoly", "  ring", "", "end DegreeSix", ""]
    emit(ROOT / "DegreeSix/Witnesses.lean", "\n".join(lines))
    print(f"Generated exact witnesses; common denominator {common}; elimination degree {len(identity)-1}.")


if __name__ == "__main__":
    main()
