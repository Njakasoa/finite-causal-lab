#!/usr/bin/env python3
"""Replay the complete local Lean certificate, sequentially, without network.

The scientific proof is the Lean kernel check. The Python checks below audit
transcription, pinned versions, source preservation, and the resulting axiom list.
"""
from fractions import Fraction as Q
from pathlib import Path
import ast
import hashlib
import json
import os
import re
import signal
import subprocess
import time

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parent.parent
SESSION = REPO / "experiments/lean_degree_six_20261012"
MODULES = ["DegreeSix.Criteria", "DegreeSix.FiniteCertificates", "DegreeSix.Witnesses",
           "DegreeSix.Algebra", "DegreeSix.RealRoot", "DegreeSix.Pencil",
           "DegreeSix.Main", "DegreeSix", "DegreeSix.Audit"]
ALLOWED_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def poly_add(a, b):
    return [(a[i] if i < len(a) else Q(0)) + (b[i] if i < len(b) else Q(0))
            for i in range(max(len(a), len(b)))]


def poly_mul(a, b):
    out = [Q(0)] * (len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    return out


def parse_poly(text):
    """Parse only rational polynomial arithmetic, never eval or execute text."""
    def parse(node):
        if isinstance(node, ast.Constant) and type(node.value) is int:
            return [Q(node.value)]
        if isinstance(node, ast.Name) and node.id == "t":
            return [Q(0), Q(1)]
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
            return [-x for x in parse(node.operand)]
        if isinstance(node, ast.BinOp):
            left, right = parse(node.left), parse(node.right)
            if isinstance(node.op, ast.Add):
                return poly_add(left, right)
            if isinstance(node.op, ast.Sub):
                return poly_add(left, [-x for x in right])
            if isinstance(node.op, ast.Mult):
                return poly_mul(left, right)
            if isinstance(node.op, ast.Div) and len(right) == 1 and right[0]:
                return [x/right[0] for x in left]
            if isinstance(node.op, ast.Pow) and len(right) == 1 and right[0].denominator == 1:
                exponent = int(right[0])
                assert 0 <= exponent <= 6
                out = [Q(1)]
                for _ in range(exponent):
                    out = poly_mul(out, left)
                return out
        raise ValueError(f"Unsupported syntax: {ast.dump(node)}")
    out = parse(ast.parse(text.strip().replace("^", "**"), mode="eval").body)
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def check_transcription():
    data = json.loads((REPO / "experiments/round52_candidate/algebra.json").read_text())
    source = (ROOT / "DegreeSix/Pencil.lean").read_text()
    literal = re.search(r"!!\[(.*?)\]", source, re.S).group(1)
    matrix = [[parse_poly(c) for c in row.split(",")] for row in literal.split(";")]
    indices = [0, 2, 3, 4]
    expected = [[[Q(c) for c in data["M0"][i][j]] for j in indices] for i in indices]
    assert matrix == expected
    charge = re.search(r"def chargeVector.*?!\[(.*?)\]", source, re.S).group(1)
    assert [parse_poly(c)[0] for c in charge.split(",")] == [Q(data["b"][i]) for i in indices]
    vector = re.search(r"def clearedNumeratorVector.*?!\[(.*?)\]", source, re.S).group(1)
    actual = [parse_poly(c) for c in vector.split(",")]
    assert actual == [[4100625 * Q(c) for c in data["potential_numerators"][i]] for i in indices]
    historical = ast.parse((REPO / "experiments/round52_candidate_review/check.py").read_text())
    historical_energy = next(ast.literal_eval(n.value) for n in historical.body
                             if isinstance(n, ast.Assign) and
                             any(isinstance(t, ast.Name) and t.id == "ENERGY_POLYNOMIAL"
                                 for t in n.targets))
    generator = ast.parse((ROOT / "generate_certificates.py").read_text())
    new_energy = next(ast.literal_eval(n.value) for n in generator.body
                      if isinstance(n, ast.Assign) and
                      any(isinstance(t, ast.Name) and t.id == "ENERGY" for t in n.targets))
    assert list(historical_energy) == new_energy
    real = (ROOT / "DegreeSix/RealRoot.lean").read_text()
    assert re.search(r"def lower : ℝ := 2651617505 / 100000000000", real)
    assert re.search(r"def upper : ℝ := 2651617507 / 100000000000", real)
    return {"pencil_entries": 16, "charge_entries": 4, "cramer_numerators": 4,
            "energy_coefficients": 7, "rational_interval_bounds": 2,
            "historical_data_sha256": digest(REPO / "experiments/round52_candidate/algebra.json")}


def run(cmd, env, folder, name):
    log = folder / (name + ".log")
    start = time.monotonic()
    with log.open("w") as f:
        proc = subprocess.Popen(cmd, cwd=ROOT, env=env, stdout=f,
                                stderr=subprocess.STDOUT, start_new_session=True)
        try:
            code = proc.wait(timeout=540)
        except subprocess.TimeoutExpired:
            os.killpg(proc.pid, signal.SIGTERM)
            try:
                proc.wait(timeout=5)
            except subprocess.TimeoutExpired:
                os.killpg(proc.pid, signal.SIGKILL)
                proc.wait()
            code = 124
    result = {"command": cmd, "returncode": code, "elapsed_seconds": time.monotonic()-start,
              "timeout_seconds": 540, "log_sha256": digest(log)}
    (folder / (name + ".json")).write_text(json.dumps(result, indent=2)+"\n")
    if code:
        raise RuntimeError(f"Command failed; see {log}")
    return result


def main():
    folders = list(SESSION.glob("validation_[0-9][0-9][0-9]"))
    folder = SESSION / f"validation_{len(folders)+1:03d}"
    folder.mkdir()
    start = time.monotonic()
    inputs = list(ROOT.glob("*.py")) + list(ROOT.glob("*.toml")) + [ROOT / "lean-toolchain",
              ROOT / "lake-manifest.json", ROOT / "DegreeSix.lean"] + list((ROOT / "DegreeSix").glob("*.lean"))
    before = {str(p.relative_to(ROOT)): digest(p) for p in inputs}
    for path in inputs:
        destination = folder / "sources" / path.relative_to(ROOT)
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(path.read_bytes())
    for path in (ROOT / "DegreeSix").glob("*.lean"):
        text = path.read_text()
        assert "set_option autoImplicit false" in text
        uncommented = re.sub(r"/\*.*?\*/|/-.*?-/|--[^\n]*", "", text, flags=re.S)
        assert not re.search(r"\b(sorry|admit|axiom|native_decide|unsafe)\b", uncommented)
    env = os.environ.copy()
    env["PATH"] = str(ROOT / ".tools/lean-4.34.1-linux/bin")+":"+env["PATH"]
    env["LEAN_NUM_THREADS"] = "2"
    version = subprocess.check_output(["lean", "--version"], env=env, text=True).strip()
    assert "version 4.34.1," in version
    pinned = json.loads((ROOT / "lake-manifest.json").read_text())["packages"]
    dependencies = {}
    for package in pinned:
        path = ROOT / ".lake/packages" / package["name"]
        commit = subprocess.check_output(["git", "-C", str(path), "rev-parse", "HEAD"], text=True).strip()
        assert commit == package["rev"]
        dependencies[package["name"]] = commit
    assert dependencies["mathlib"] == "d13f23b723b8a846827a245b89c10fc7d3f11612"
    transcription = check_transcription()
    run(["python3", "-B", "generate_certificates.py", "--check"], env, folder, "generation_check")
    builds = {}
    for module in MODULES:
        path = ROOT / (module.replace(".", "/")+".lean")
        output = ROOT / ".lake/build/lib/lean" / (module.replace(".", "/")+".olean")
        output.parent.mkdir(parents=True, exist_ok=True)
        builds[module] = run(["lake", "env", "lean", "-j2", "-T4000000", "-o", str(output), str(path)],
                             env, folder, module.replace(".", "_"))
        builds[module]["olean_sha256"] = digest(output)
        text = (folder / (module.replace(".", "_")+".log")).read_text()
        assert "warning:" not in text and "error:" not in text
        print(f"PASS {module}: {builds[module]['elapsed_seconds']:.3f}s", flush=True)
    audit = (folder / "DegreeSix_Audit.log").read_text()
    entries = re.findall(r"'([^']+)' depends on axioms: \[([^\]]*)\]", audit)
    assert entries
    for name, names in entries:
        assert set(n.strip() for n in names.split(",") if n.strip()) <= ALLOWED_AXIOMS, (name, names)
    audited_names = re.findall(r"#print axioms (DegreeSix\.\w+)", (ROOT / "DegreeSix/Audit.lean").read_text())
    assert {n for n, _ in entries} == set(audited_names)
    assert all(digest(ROOT / p) == h for p, h in before.items())
    report = {"status": "PASS_LEAN_ALGEBRAIC_D6", "lean": version, "dependencies": dependencies,
              "transcription": transcription, "builds": builds, "audited_declarations": len(entries),
              "allowed_logical_axioms": sorted(ALLOWED_AXIOMS), "source_sha256": before,
              "source_preservation": True, "maximum_simultaneous_lean_processes": 1,
              "lean_threads": 2, "elapsed_seconds": time.monotonic()-start,
              "scope": "Algebraic certificate, real root, matrix energy and degree six only",
              "optimization_formalized": False, "asymptotic_bridge_formalized": False,
              "external_publication": False}
    (folder / "verification.json").write_text(json.dumps(report, indent=2)+"\n")
    print(json.dumps({k: report[k] for k in ["status", "audited_declarations", "elapsed_seconds"]}), flush=True)


if __name__ == "__main__":
    main()
