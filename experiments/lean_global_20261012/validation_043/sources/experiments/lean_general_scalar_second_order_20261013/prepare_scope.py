#!/usr/bin/env python3
"""Freeze the reviewed second-order and conditional IG extension."""
from pathlib import Path
import hashlib
import importlib.util
import json

SESSION = Path(__file__).resolve().parent
REPO = SESSION.parents[1]
ROOT = REPO / "formal/degree_six"
GLOBAL = REPO / "experiments/lean_global_20261012"
BASE_PATH = SESSION / "baseline.json"
PRIOR_PATH = REPO / json.loads(BASE_PATH.read_text())["previous_validation"]
SCOPE_PATH = SESSION / "scope.json"
MANIFEST_PATH = SESSION / "development_attempt_manifest.json"
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
read = lambda p: json.loads(p.read_text())
write = lambda p, d: p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n")

spec = importlib.util.spec_from_file_location(
    "general_scalar_second_order_generator", SESSION / "generate_audit.py")
g = importlib.util.module_from_spec(spec)
spec.loader.exec_module(g)

NOTES = (
    "initial_second_order_review.md",
    "root_rate_scope.md",
    "cubic_remainder_scope.md",
    "scalar_second_order_scope.md",
    "scalar_completion_scope.md",
    "ig_canonical_increment_scope.md",
    "ig_rational_recovery_scope.md",
    "integer_second_order_scope.md",
    "sol_second_order_review.md",
    "final_second_order_review.md",
    "plan.md",
)
ALLOWED_ATTEMPT_MODULES = {"DegreeSix." + m for m in g.PROOFS} | {
    "DegreeSix." + g.AUDIT
}
REQUIRED_DECLARATIONS = {
    "DegreeSix.GeneralTensor.scalar_cubic_remainder_bound",
    "DegreeSix.GeneralTensor.finite_gh_root_scaled_error_bound",
    "DegreeSix.GeneralTensor.finite_gh_positive_root_scaled_error_bound",
    "DegreeSix.GeneralTensor.finite_gh_relaxed_second_order_bound",
    "DegreeSix.GeneralTensor.finite_gh_relaxed_second_order_center_bound",
    "DegreeSix.GeneralTensor.finite_gh_relaxed_second_order_scaled_limit",
    "DegreeSix.GeneralTensor.finite_gh_integer_second_order_scaled_limit",
    "DegreeSix.GeneralTensor.finite_gh_eventual_integer_second_order_bound",
    "DegreeSix.GeneralTensor.ig_canonical_increment_data",
    "DegreeSix.GeneralTensor.ig_canonical_reference_data",
    "DegreeSix.GeneralTensor.ig_canonical_reference_rational",
    "DegreeSix.GeneralTensor.ig_canonical_seed_ray",
    "DegreeSix.GeneralTensor.ig_recovery_from_rational_reference",
}


def check_attempts():
    attempts = sorted(SESSION.glob("*_attempt_[0-9]*.json"))
    stems = {p.with_suffix("") for p in attempts}
    for suffix in (".lean", ".log"):
        companions = set(SESSION.glob(f"*_attempt_[0-9]*{suffix}"))
        assert companions == {p.with_suffix(suffix) for p in stems}, suffix
    files = {}
    latest = {}
    successes = 0
    for p in attempts:
        d = read(p)
        stem = p.with_suffix("")
        source = stem.with_suffix(".lean")
        log = stem.with_suffix(".log")
        assert source.exists() and log.exists(), p.name
        assert sha(source) == d["source_sha256"], p.name
        assert sha(log) == d["log_sha256"], p.name
        assert d.get("source_unchanged_during_compilation") is True, p.name
        assert d["timeout_seconds"] == 540 and d["elapsed_seconds"] < 550, p.name
        assert d["module"] in ALLOWED_ATTEMPT_MODULES, (p.name, d.get("module"))
        snapshot = REPO / d["source_snapshot"]
        assert snapshot.resolve() == source.resolve(), p.name
        successes += d["returncode"] == 0
        for f in (p, source, log):
            files[str(f.relative_to(REPO))] = sha(f)
        module = d["module"]
        active = ROOT / (module.replace(".", "/") + ".lean")
        if d["returncode"] == 0 and sha(active) == d["source_sha256"]:
            latest[module] = (p, d)
    required = {"DegreeSix." + m for m in g.PROOFS}
    assert set(latest) >= required, sorted(required - set(latest))
    for module in required:
        p, d = latest[module]
        log = p.with_suffix(".log").read_text()
        assert d["source_unchanged_during_compilation"] is True
        assert d["returncode"] == 0
        assert "warning:" not in log and "error:" not in log, module
    return {
        "attempts": attempts,
        "files": files,
        "successes": successes,
        "latest": latest,
    }


def main():
    base = read(BASE_PATH)
    prior = read(PRIOR_PATH)
    assert sha(PRIOR_PATH) == base["previous_validation_sha256"]
    assert sha(SESSION / "registry_before.json") == base["registry_sha256"]
    assert (REPO / "reports/claims.json").read_bytes() == (SESSION / "registry_before.json").read_bytes()
    assert len(prior["source_sha256"]) == base["previous_inputs"] == 666
    assert len(prior["builds"]) == base["preserved_compiled_modules"] == 373
    assert prior["audited_declarations"] == base["audited_declarations"] == 2414
    assert len(base["preserved_manuscript_artifacts"]) == 18

    required_paths = [ROOT / "DegreeSix" / (m + ".lean") for m in g.PROOFS]
    required_paths += [ROOT / "DegreeSix" / (g.AUDIT + ".lean")]
    required_paths += [SESSION / name for name in NOTES]
    required_paths += [SESSION / "baseline.json", SESSION / "registry_before.json",
                       SESSION / "compile.py", SESSION / "generate_audit.py",
                       SESSION / "prepare_scope.py", SESSION / "verify.py"]
    missing = [str(p) for p in required_paths if not p.exists()]
    assert not missing, missing
    assert (ROOT / "DegreeSix" / (g.AUDIT + ".lean")).read_text() == g.source_text()

    declarations = set(g.names())
    assert REQUIRED_DECLARATIONS <= declarations, sorted(REQUIRED_DECLARATIONS - declarations)

    archive = check_attempts()
    attempt_records = []
    for p in archive["attempts"]:
        d = read(p)
        attempt_records.append({
            "file": str(p.relative_to(REPO)),
            "module": d["module"],
            "returncode": d["returncode"],
            "elapsed_seconds": d["elapsed_seconds"],
            "timeout_seconds": d["timeout_seconds"],
            "source_sha256": d["source_sha256"],
            "source_snapshot": d["source_snapshot"],
            "source_unchanged_during_compilation": d["source_unchanged_during_compilation"],
            "log_sha256": d["log_sha256"],
        })
    write(MANIFEST_PATH, {
        "status": "ALL_LOCAL_ATTEMPTS_ARCHIVED_SOURCE_UNCHANGED",
        "counts": {
            "attempts": len(archive["attempts"]),
            "successes": archive["successes"],
            "failed_or_timed_out_attempts": len(archive["attempts"]) - archive["successes"],
            "files": len(archive["files"]),
        },
        "attempts": attempt_records,
        "files_sha256": archive["files"],
    })

    reviewed = required_paths[:]
    scope = {
        "status": "SECOND_ORDER_AND_IG_RECOVERY",
        "date": "2026-10-13",
        "proof_modules": list(g.PROOFS),
        "audit_module": g.AUDIT,
        "reviewed_source_sha256": {
            str(p.relative_to(REPO)): sha(p) for p in reviewed
        },
        "baseline": {
            "previous_validation": str(PRIOR_PATH.relative_to(REPO)),
            "previous_validation_sha256": sha(PRIOR_PATH),
            "previous_inputs_preserved": 666,
            "previous_compiled_modules_preserved": 373,
            "previous_audited_declarations": 2414,
            "manuscript_artifacts_preserved": 18,
            "registry_sha256": base["registry_sha256"],
        },
        "domain": "For fixed m,T>=2 and 0<r<m, integerMinimum ranges over every A : (Fin T -> Fin m) -> Nat with sum_e A(e)=m*q+r. relaxedMinimum ranges over every real tensor A with A(e)>=0, the same total mass, and each one-index margin margin(A,t,i) an integer in [0,m*q+r]. The objective norm is the genuine supremum of the multilinear form over T independent nonnegative l_T-unit vectors (sum_i x_t(i)^T=1 for each mode t), including boundary vectors. Neither domain imposes balanced margins, central support, connectivity, or stationarity on competitors. Scalar bounds use q>=2*m*T; the canonical IG construction uses one common high-label set across modes",
        "quantifiers": "for fixed m,T,r, the scalar root and relaxed-value bounds hold for every natural q>=2*m*T; the eventual integer-minimum bound holds for every q>=Q, where Q is the maximum of the G033 eventual upper threshold and 2*m*T; conditional rational IG recovery holds for every n on q0+P*n",
        "root_rate": "for the true positive finite GH root, stationarity and equality to the true relaxed minimum are explicit; q*(z-1) has a controlled O(1/q) error to scalarRootSlope",
        "scalar_relaxed_second_order": "centered numerator identity and cubic remainder yield the true relaxed minimum expansion with coefficient scalarMeanCorrection and the stated 19*m^2*T^8*4^T/q^2 error",
        "scalar_integer_second_order": "integer-minimum comparison is recorded only at the exact theorem scope of GeneralTensorGHIntegerSecondOrderBound; no implication for other classes is inferred",
        "canonical_ig_increment": "the finite two-layer reference has nonnegative entries, exact mass m and unit margins; P clears both layer denominators and H=P*B0 is a literal natural tensor, including zero-remainder cases",
        "rational_ig_recovery": "given the stated feasible integer seed and a cellwise rational feasible B with nonnegative entries, common high labels, two-layer support and exact lower-degree constraint, P,H,M,K are constructed and recovery/convergence is proved on q0+P*n",
        "fcl073_controlled_second_order_scalar_closed": True,
        "fcl073_full_claim_closed": False,
        "fcl075_conditional_rational_recovery_closed": True,
        "fcl075_full_claim_closed": False,
        "general_singular_tangent_and_liminf": "open; no universal singular Taylor or lower-limit statement follows from this finite-format scalar expansion",
        "general_causal_operational_bridge": "open; no causal normal form, spectral/calendar identification or robust-success conclusion is added here",
        "ig_seed_existence": "open; the seed A0 remains an explicit premise",
        "ig_rational_reference_existence": "a canonical rational feasible reference B0 is constructed for each fixed format and common high-label set; existence or rational density for arbitrary noncanonical IG classes is not asserted",
        "ig_orientation_independence": "open; high labels are common across modes",
        "ig_energy_limit": "open; no energy-limit or full-class minimum limit is asserted",
        "remaining_obligations": [
            "FCL-073 general causal normal form, spectral/calendar attainment and identification with robust operational success",
            "Universal singular tangent expansion and singular liminf bounds for arbitrary tensor limits",
            "Unconditional existence of a natural seed A0 for every realizable IG profile",
            "Transport of canonical references to arbitrary high-label configurations and rational density in general constrained feasible classes",
            "Orientation-independent IG transport and all-class canonical period/increment realization",
            "General energy and integer-minimum limits beyond the exact conditional arithmetic ray",
            "FCL-071 historical EC.1 constants and threshold correspondence",
            "Earlier arithmetic, rigidity, Presburger, minimal-field, weighted-normalization and historical obligations",
            "External primary-literature audit and novelty assessment",
        ],
        "new_primary_literature_audit": False,
        "claude_consultation": "archived bounded consultation; not a proof or verification dependency",
        "implementation_and_review": "Sol/root implementation with independent Luna review",
        "goal_active_at_launch": True,
        "goal_complete": False,
        "novelty_established": False,
        "external_publication": False,
    }
    write(SCOPE_PATH, scope)
    print(json.dumps({
        "status": scope["status"],
        "proof_modules": len(g.PROOFS),
        "reviewed_files": len(reviewed),
        "attempts": len(archive["attempts"]),
        "new_theorems": len(declarations),
    }))


if __name__ == "__main__":
    main()

