#!/usr/bin/env python3
"""Prepare G036 scope after the repository owner's explicit go-ahead."""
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
    "general_singular_ig_liminf_generator", SESSION / "generate_audit.py")
g = importlib.util.module_from_spec(spec)
spec.loader.exec_module(g)

NOTES = (
    "initial_singular_liminf_review.md",
    "finite_product_scope.md",
    "amplitude_raw_limit_scope.md",
    "amplitude_normalization_scope.md",
    "amplitude_normalized_limit_scope.md",
    "centering_and_coordinates_scope.md",
    "energy_scope.md",
    "singular_ig_liminf_scope.md",
    "gh_singular_bridge_review.md",
    "gh_amplitude_bridge_scope.md",
    "limit_tensor_data_scope.md",
    "limit_layer_data_scope.md",
    "gh_singular_ig_liminf_scope.md",
    "normalized_gh_independent_review.md",
    "sol_singular_liminf_review.md",
    "final_singular_liminf_review.md",
    "plan.md",
)
ALLOWED_ATTEMPT_MODULES = {"DegreeSix." + m for m in g.PROOFS} | {
    "DegreeSix." + g.AUDIT
}
REQUIRED_DECLARATIONS = {
    "DegreeSix.GeneralTensor.amplitude_normalized_scaled_limit",
    "DegreeSix.GeneralTensor.amplitude_energy_objective_physical",
    "DegreeSix.GeneralTensor.singular_ig_normalized_test_limit",
    "DegreeSix.GeneralTensor.singular_ig_test_dominated",
    "DegreeSix.GeneralTensor.singular_ig_finite_cluster_bound",
    "DegreeSix.GeneralTensor.singular_ig_infinite_energy_diverges",
}
# Public declarations forming the checked conditional GH bridge. The wrapper
# assumes a fixed orientation and cellwise/profile convergence; it does not
# prove existence of such limits or extract an orientation from arbitrary
# orientation-varying minimizer sequences.
GH_BRIDGE_REQUIRED_DECLARATIONS = {
    "DegreeSix.GeneralTensor.gh_limit_tensor_nonneg",
    "DegreeSix.GeneralTensor.gh_limit_tensor_margin_ratio",
    "DegreeSix.GeneralTensor.gh_limit_tensor_unit_margins",
    "DegreeSix.GeneralTensor.gh_limit_tensor_central_support",
    "DegreeSix.GeneralTensor.gh_limit_tensor_layer_ratio",
    "DegreeSix.GeneralTensor.gh_limit_profile_centered",
    "DegreeSix.GeneralTensor.gh_lower_mass_quotient_limit",
    "DegreeSix.GeneralTensor.gh_lower_degree_quotient_limit",
    "DegreeSix.GeneralTensor.gh_limit_tensor_lower_degrees",
    "DegreeSix.GeneralTensor.gh_limit_profile_centered_of_structure",
    "DegreeSix.GeneralTensor.gh_limit_tensor_mass",
    "DegreeSix.GeneralTensor.gh_amplitude_root_limit",
    "DegreeSix.GeneralTensor.gh_amplitude_denominator_limit",
    "DegreeSix.GeneralTensor.gh_amplitude_coordinate_power_limit",
    "DegreeSix.GeneralTensor.gh_amplitude_product_limit",
    "DegreeSix.GeneralTensor.gh_amplitude_high_group_mass",
    "DegreeSix.GeneralTensor.gh_amplitude_layer_masses",
    "DegreeSix.GeneralTensor.gh_amplitude_evaluate_exact",
    "DegreeSix.GeneralTensor.gh_amplitude_residual_exact",
    "DegreeSix.GeneralTensor.gh_amplitude_potential_mem",
    "DegreeSix.GeneralTensor.gh_amplitude_weighted_limit",
    "DegreeSix.GeneralTensor.gh_amplitude_value_limit",
    "DegreeSix.GeneralTensor.gh_amplitude_residual_limit",
    "DegreeSix.GeneralTensor.gh_singular_ig_finite_cluster_bound",
    "DegreeSix.GeneralTensor.gh_singular_ig_infinite_energy_diverges",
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
    assert len(prior["source_sha256"]) == base["previous_inputs"] == 695
    assert len(prior["builds"]) == base["preserved_compiled_modules"] == 381
    assert prior["audited_declarations"] == base["audited_declarations"] == 2456
    assert len(base["preserved_manuscript_artifacts"]) == 20

    required_modules = set(g.EXPECTED_PROOFS)
    missing_modules = [m for m in sorted(required_modules)
                       if not (ROOT / "DegreeSix" / (m + ".lean")).exists()]
    assert not missing_modules, ("G036 proof-source list is incomplete", missing_modules)
    required_paths = [ROOT / "DegreeSix" / (m + ".lean") for m in g.PROOFS]
    required_paths += [ROOT / "DegreeSix" / (g.AUDIT + ".lean")]
    notes = [SESSION / name for name in NOTES]
    required_paths += notes
    required_paths += [SESSION / "baseline.json", SESSION / "registry_before.json",
                       SESSION / "compile.py", SESSION / "generate_audit.py",
                       SESSION / "prepare_scope.py", SESSION / "verify.py"]
    missing = [str(p) for p in required_paths if not p.exists()]
    assert not missing, missing
    assert (ROOT / "DegreeSix" / (g.AUDIT + ".lean")).read_text() == g.source_text()

    declarations = set(g.names())
    assert REQUIRED_DECLARATIONS <= declarations, sorted(REQUIRED_DECLARATIONS - declarations)
    assert GH_BRIDGE_REQUIRED_DECLARATIONS <= declarations, sorted(
        GH_BRIDGE_REQUIRED_DECLARATIONS - declarations)
    gh_exact_raccord_completed = bool(
        GH_BRIDGE_REQUIRED_DECLARATIONS and
        GH_BRIDGE_REQUIRED_DECLARATIONS <= declarations)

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
    reviewed += sorted(p for p in SESSION.glob("*.md")
                       if p.name != "session.md" and p not in reviewed)
    scope = {
        "status": "SINGULAR_IG_LIMINF",
        "date": "2026-10-13",
        "proof_modules": list(g.PROOFS),
        "audit_module": g.AUDIT,
        "reviewed_source_sha256": {
            str(p.relative_to(REPO)): sha(p) for p in reviewed
        },
        "reviewed_notes": [str(p.relative_to(REPO)) for p in reviewed
                           if p.suffix == ".md"],
        "baseline": {
            "previous_validation": str(PRIOR_PATH.relative_to(REPO)),
            "previous_validation_sha256": sha(PRIOR_PATH),
            "previous_inputs_preserved": 695,
            "previous_compiled_modules_preserved": 381,
            "previous_audited_declarations": 2456,
            "manuscript_artifacts_preserved": 20,
            "registry_sha256": base["registry_sha256"],
        },
        "domain": "For fixed m>0, T≥2 and q→atTop, the abstract singular-IG theorems quantify over every A,y,B,delta,c and every fixed centered test u satisfying their displayed premises: eventual A≥0 and y∈unitDomain, q-scaled coordinate powers tending to 1/m, weightedTensor(A,y)/q tending cellwise to B/m, q times the residual tending to −c·delta/m, evaluate(A,y)/q tending to 1, and all one-index margins of B equal to 1. No strict cell positivity or connected support is assumed. The conditional GH wrapper fixes m,T,r and one orientation high with highSize r in every mode; it assumes eventual integer-domain membership, q/q+1 margins, support on the two adjacent GH layers, A/q→B cellwise, centered layer profile→delta, and q→atTop. It constructs the scalar root and reference potential, proves the exact evaluation/residual identities, and derives all abstract test premises. The separate GH layer-data theorem derives centeredness of delta and the limiting lower-degree constraints from the same structural and convergence assumptions, without imposing stationarity of B. The wrapper does not prove existence or compactness of such a sequence or its limits.",
        "quantifiers": "For every abstract sequence satisfying the theorem premises, the normalized-test limit holds for each fixed centered u. If q^3*(norm A−evaluate(A,y))→L along the chosen filter, then Φ(B,delta):=igProfileEnergyGeneral B delta c ≤ L; this is an upper bound on Φ by each finite gap limit. If Φ=+infinity, the same abstract scaled gap tends to atTop. In the GH wrapper evaluate(integerToReal A,y_GH)=relaxedMinimum eventually, so the corresponding cluster gap is exactly q^3*(norm(integerToReal A)−relaxedMinimum). The GH statements are conditional on a fixed orientation and the explicit structural/convergence premises above. No finite-energy upper bound or full finite-energy convergence is asserted.",
        "abstract_gap": "q^3*(norm A - evaluate A y)",
        "gh_gap": "q^3*(norm (integerToReal A) - relaxedMinimum m T q r), equal eventually to q^3*(norm (integerToReal A) - evaluate (integerToReal A) y_GH)",
        "cluster_conclusion": "Phi(B,delta)=igProfileEnergyGeneral B delta (scalarRootSlope m T r) ≤ L",
        "universal_normalized_test_limit": True,
        "finite_cluster_lower_bound": True,
        "infinite_energy_divergence": True,
        "gh_exact_raccord_completed": gh_exact_raccord_completed,
        "gh_bridge_required_declarations": sorted(GH_BRIDGE_REQUIRED_DECLARATIONS),
        "gh_raccord_scope": "Exact conditional transport for a fixed orientation with explicit eventual GH structure, cellwise tensor convergence and centered-profile convergence; no existence, compactness or orientation-extraction theorem for arbitrary minimizer sequences is asserted.",
        "finite_energy_upper_bound": False,
        "full_singular_limit": False,
        "fcl073_full_claim_closed": False,
        "fcl075_full_claim_closed": False,
        "general_singular_tangent_and_liminf": "closed only for the universal normalized-test limit, finite-cluster lower bound, and +infinity divergence theorem at their stated hypotheses; no unrestricted finite-energy upper bound is inferred",
        "general_causal_operational_bridge": "open; no causal normal form, spectral/calendar identification or robust-success conclusion is added here",
        "remaining_obligations": ([
            "Finite-energy upper bound and full singular energy limit",
            "Existence/compactness of GH tensor and profile cluster limits, and extraction of a constant orientation from arbitrary orientation-varying minimizer sequences",
            "Universal singular tangent expansion and singular liminf bounds for arbitrary tensor limits",
            "Unconditional existence of a natural seed A0 for every realizable IG profile",
            "Unconditional existence of a natural seed for every realizable IG class",
            "Transport of canonical references to arbitrary high-label configurations and rational density in general constrained feasible classes",
            "Regularization and rational-density transport in general constrained feasible classes",
            "Orientation-independent IG transport and all-class canonical period/increment realization",
            "Recovery-class realization for arbitrary IG profiles and orientations",
            "General energy and integer-minimum limits beyond the exact conditional arithmetic ray",
            "Attainment of the global minimum and existence of finite-energy minimizing profiles",
            "Limsup/recovery and full-class convergence for finite-energy profiles",
            "FCL-073 general causal normal form, spectral/calendar attainment and identification with robust operational success",
            "D6/general causal consequences not covered by this conditional limit",
            "FCL-071 historical EC.1 constants and threshold correspondence",
            "NP53.2–6, height/Presburger/minimal-field/weighted-normalization and historical obligations",
            "Full FCL-073 and FCL-075 claims and their remaining universal-class obligations",
            "Earlier arithmetic, rigidity, Presburger, minimal-field, weighted-normalization and historical obligations",
            "External primary-literature audit and novelty assessment",
        ] + ([] if gh_exact_raccord_completed else [
            "Conditional GH wrapper with exact evaluation/residual identification",
        ])),
        "new_primary_literature_audit": False,
        "implementation_and_review": "local Lean implementation with independent scope review",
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

