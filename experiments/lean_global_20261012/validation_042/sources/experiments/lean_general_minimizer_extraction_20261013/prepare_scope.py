#!/usr/bin/env python3
"""Prepare the G037 scope after the repository owner's explicit go-ahead."""
from pathlib import Path
import hashlib
import importlib.util
import json

SESSION = Path(__file__).resolve().parent
REPO = SESSION.parents[1]
ROOT = REPO / "formal/degree_six"
GLOBAL = REPO / "experiments/lean_global_20261012"
BASE_PATH = SESSION / "baseline.json"
BASE = json.loads(BASE_PATH.read_text())
EXPECTED_BASELINE_SHA256 = "594aa0289047fcb50c90636dee6a13675329dbe97089ba79a9a5cd5c5351e97c"
EXPECTED_REGISTRY_SHA256 = "839299226220706b14b31afa7bca54694390623722f7c8cd1eba82cb9d34c27e"
PRIOR_PATH = REPO / BASE["previous_validation"]
INTEGRITY_PATH = REPO / BASE["previous_final_integrity"]
SCOPE_PATH = SESSION / "scope.json"
MANIFEST_PATH = SESSION / "development_attempt_manifest.json"
sha = lambda path: hashlib.sha256(path.read_bytes()).hexdigest()
read = lambda path: json.loads(path.read_text())
write = lambda path, data: path.write_text(
    json.dumps(data, ensure_ascii=False, indent=2) + "\n"
)

spec = importlib.util.spec_from_file_location(
    "general_minimizer_extraction_generator", SESSION / "generate_audit.py"
)
g = importlib.util.module_from_spec(spec)
spec.loader.exec_module(g)

NOTES = (
    "initial_minimizer_extraction_review.md",
    "bounded_cluster_lower_scope.md",
    "class_seed_cluster_scope.md",
    "global_class_lower_scope.md",
    "ig_cluster_scope.md",
    "joint_extraction_scope.md",
    "minimizer_compactness_scope.md",
    "minimizer_orientation_scope.md",
    "uniform_extraction_scope.md",
    "uniform_ig_cluster_scope.md",
    "variational_class_scope_review.md",
    "variational_compactness_scope.md",
    "class_variational_data_scope.md",
    "class_liminf_scope.md",
    "class_energy_attainment_scope.md",
    "extraction_data_scope.md",
    "final_minimizer_extraction_review.md",
    "sol_variational_liminf_review.md",
    "notes/global_class_lower_plan.md",
    "plan.md",
)

ALLOWED_ATTEMPT_MODULES = {"DegreeSix." + module for module in g.PROOFS} | {
    "DegreeSix." + g.AUDIT
}
REQUIRED_DECLARATIONS = {
    "DegreeSix.GeneralTensor.gh_integer_minimizer_compact_subsequence",
    "DegreeSix.GeneralTensor.gh_minimizer_eventual_orientation_profile",
    "DegreeSix.GeneralTensor.gh_integer_minimizer_joint_cluster",
    "DegreeSix.GeneralTensor.gh_integer_minimizer_joint_cluster_of_family",
    "DegreeSix.GeneralTensor.gh_class_seed_of_fixed_minimizer_subsequence",
    "DegreeSix.GeneralTensor.gh_integer_minimizer_class_seed_cluster",
    "DegreeSix.GeneralTensor.gh_class_seed_feasible_energy_bounded_on_ray",
    "DegreeSix.GeneralTensor.gh_ig_limit_feasible_compact",
    "DegreeSix.GeneralTensor.gh_ig_energy_minimizer_exists",
    "DegreeSix.GeneralTensor.gh_class_variational_minimum_attained",
    "DegreeSix.GeneralTensor.gh_class_variational_finite_minimum_attained",
    "DegreeSix.GeneralTensor.gh_class_variational_le_liminf",
    "DegreeSix.GeneralTensor.gh_class_variational_eventual_lower",
    "DegreeSix.GeneralTensor.gh_global_class_variational_lower",
}


def check_attempts():
    attempts = sorted(SESSION.glob("*_attempt_[0-9]*.json"))
    stems = {path.with_suffix("") for path in attempts}
    for suffix in (".lean", ".log"):
        companions = set(SESSION.glob(f"*_attempt_[0-9]*{suffix}"))
        assert companions == {path.with_suffix(suffix) for path in stems}, suffix

    files = {}
    latest = {}
    successes = 0
    attempt_records = []
    for path in attempts:
        data = read(path)
        stem = path.with_suffix("")
        source = stem.with_suffix(".lean")
        log = stem.with_suffix(".log")
        assert source.exists() and log.exists(), path.name
        assert sha(source) == data["source_sha256"], path.name
        assert sha(log) == data["log_sha256"], path.name
        assert data.get("source_unchanged_during_compilation") is True, path.name
        assert data["timeout_seconds"] == 540 and data["elapsed_seconds"] < 550, path.name
        assert data["module"] in ALLOWED_ATTEMPT_MODULES, (path.name, data.get("module"))
        snapshot = REPO / data["source_snapshot"]
        assert snapshot.resolve() == source.resolve(), path.name
        successes += data["returncode"] == 0
        for file in (path, source, log):
            files[str(file.relative_to(REPO))] = sha(file)
        attempt_records.append({
            "file": str(path.relative_to(REPO)),
            "module": data["module"],
            "returncode": data["returncode"],
            "elapsed_seconds": data["elapsed_seconds"],
            "timeout_seconds": data["timeout_seconds"],
            "source_sha256": data["source_sha256"],
            "source_snapshot": data["source_snapshot"],
            "source_unchanged_during_compilation": data[
                "source_unchanged_during_compilation"
            ],
            "log_sha256": data["log_sha256"],
        })
        module = data["module"]
        active = ROOT / (module.replace(".", "/") + ".lean")
        if data["returncode"] == 0 and sha(active) == data["source_sha256"]:
            latest[module] = (path, data)

    required = ALLOWED_ATTEMPT_MODULES
    assert set(latest) >= required, sorted(required - set(latest))
    for module in required:
        path, data = latest[module]
        log = path.with_suffix(".log").read_text()
        assert data["source_unchanged_during_compilation"] is True
        assert data["returncode"] == 0
        assert "warning:" not in log and "error:" not in log, module

    manifest = {
        "status": "ALL_LOCAL_ATTEMPTS_ARCHIVED_SOURCE_UNCHANGED",
        "counts": {
            "attempts": len(attempts),
            "successes": successes,
            "failed_or_timed_out_attempts": len(attempts) - successes,
            "files": len(files),
        },
        "attempts": attempt_records,
        "files_sha256": files,
    }
    write(MANIFEST_PATH, manifest)
    return {"attempts": attempts, "files": files, "successes": successes}


def main():
    base = read(BASE_PATH)
    prior = read(PRIOR_PATH)
    integrity = read(INTEGRITY_PATH)
    assert sha(BASE_PATH) == EXPECTED_BASELINE_SHA256
    assert base["registry_sha256"] == EXPECTED_REGISTRY_SHA256
    assert sha(PRIOR_PATH) == base["previous_validation_sha256"]
    assert sha(INTEGRITY_PATH) == base["previous_final_integrity_sha256"]
    assert integrity["math_validation_sha256"] == sha(PRIOR_PATH)
    assert integrity["goal_status"] == "active" and integrity["goal_complete"] is False
    assert sha(SESSION / "registry_before.json") == base["registry_sha256"]
    assert (REPO / "reports/claims.json").read_bytes() == (
        SESSION / "registry_before.json"
    ).read_bytes()
    assert len(prior["source_sha256"]) == base["previous_inputs"] == 735
    assert len(prior["builds"]) == base["preserved_compiled_modules"] == 395
    assert prior["audited_declarations"] == base["audited_declarations"] == 2538
    assert len(prior["generation"]) == 43
    assert len(base["preserved_manuscript_artifacts"]) == 24
    assert len(base["preserved_manuscript_verification_artifacts"]) == 110

    missing_modules = [
        module for module in g.EXPECTED_PROOFS
        if not (ROOT / "DegreeSix" / (module + ".lean")).exists()
    ]
    assert not missing_modules, ("G037 proof-source list is incomplete", missing_modules)
    required_paths = [ROOT / "DegreeSix" / (module + ".lean") for module in g.PROOFS]
    required_paths += [ROOT / "DegreeSix" / (g.AUDIT + ".lean")]
    notes = [SESSION / name for name in NOTES]
    required_paths += notes
    required_paths += [
        SESSION / "baseline.json",
        SESSION / "registry_before.json",
        SESSION / "compile.py",
        SESSION / "generate_audit.py",
        SESSION / "prepare_scope.py",
        SESSION / "verify.py",
        PRIOR_PATH,
        INTEGRITY_PATH,
    ]
    missing = [str(path) for path in required_paths if not path.exists()]
    assert not missing, missing
    assert (ROOT / "DegreeSix" / (g.AUDIT + ".lean")).read_text() == g.source_text()

    declarations = set(g.names())
    assert REQUIRED_DECLARATIONS <= declarations, sorted(
        REQUIRED_DECLARATIONS - declarations
    )
    archive = check_attempts()

    reviewed = required_paths[:]
    reviewed += sorted(
        path for path in SESSION.glob("*.md")
        if path.name != "session.md" and path not in reviewed
    )
    scope = {
        "status": "MINIMIZER_EXTRACTION_AND_CLASS_VARIATIONAL_LOWER",
        "date": "2026-10-13",
        "proof_modules": list(g.PROOFS),
        "audit_module": g.AUDIT,
        "required_public_declarations": sorted(REQUIRED_DECLARATIONS),
        "reviewed_source_sha256": {
            str(path.relative_to(REPO)): sha(path) for path in reviewed
        },
        "reviewed_notes": [
            str(path.relative_to(REPO)) for path in reviewed if path.suffix == ".md"
        ],
        "baseline": {
            "previous_validation": str(PRIOR_PATH.relative_to(REPO)),
            "previous_validation_sha256": sha(PRIOR_PATH),
            "previous_final_integrity": str(INTEGRITY_PATH.relative_to(REPO)),
            "previous_final_integrity_sha256": sha(INTEGRITY_PATH),
            "previous_inputs_preserved": 735,
            "previous_compiled_modules_preserved": 395,
            "previous_audited_declarations": 2538,
            "manuscript_artifacts_preserved": 24,
            "manuscript_verification_artifacts_preserved": 110,
            "prior_generator_count": 43,
            "registry_sha256": base["registry_sha256"],
        },
        "domain": (
            "For fixed m,T≥2 and 0<r<m, true integer-minimizer sequences are "
            "considered along arbitrary natural size sequences q_n→∞, with each "
            "tensor eventually in integerDomain(m,T,q_n,r) and attaining the "
            "integer minimum. A single D≥0 and its finite centered profile family "
            "are chosen uniformly before any residue period P, residue s, or "
            "minimizer sequence. Uniform orientation/profile stabilization and "
            "finite-dimensional compactness yield a strict subsequence with a "
            "fixed orientation, a profile in that family, a feasible GH/IG tensor, "
            "and a finite scaled-gap cluster bounded above by C. For each P>0 and "
            "s<P, extraction from true minimizers in that residue proves class "
            "nonemptiness and supplies a finite-energy candidate. The seed "
            "predicate itself requires an actual natural GH-structured tensor "
            "with the prescribed centered profile, but does not require that "
            "witness to minimize. The class variational minimum ranges only over "
            "such actually seeded profiles and their feasible limit tensors."
        ),
        "quantifiers": (
            "There exists one D≥0, chosen before ∀P>0, ∀s<P and before all "
            "minimizer sequences. For every such P,s, the seeded finite profile "
            "class is nonempty and has a feasible finite-energy candidate. Its "
            "extended-real variational minimum is attained by a seeded pair and "
            "a feasible tensor, is finite, and lies in [0,L] for some finite real "
            "L. For every q:ℕ→ℕ with q_n→∞ and q_n≡s (mod P) eventually, the "
            "class minimum is at most the EReal liminf of the true scaled integer "
            "minimum gap; equivalently every real b below the class minimum "
            "eventually bounds the scaled gap from below. No limsup or equality "
            "of limits is proved."
        ),
        "global_D_chosen_before_residue_quantifiers": True,
        "all_positive_period_residue_classes_have_finite_attained_seeded_minimum": True,
        "class_minimum_attained": True,
        "class_minimum_finite": True,
        "class_minimum_nonnegative": True,
        "class_minimum_bounded_by_a_finite_real": True,
        "class_liminf_for_every_divergent_sequence_eventually_in_class": True,
        "minimum_scope": (
            "The minimum is over the finite set of orientation/profile pairs "
            "that have an actual natural GH-structured tensor seed in the fixed D-family "
            "and over feasible GH/IG tensors for that pair. It is not a minimum "
            "over every abstract or merely feasible profile. A seed witness need "
            "not itself be an integer minimizer; minimizers prove nonemptiness "
            "and provide the finite-energy candidate for each class."
        ),
        "actual_seed_required": True,
        "seed_need_not_be_minimizer": True,
        "finite_seeded_profile_family": True,
        "all_abstract_profiles_seeded": False,
        "classwise_limsup_recovery": False,
        "full_classwise_limit": False,
        "true_minimizer_extraction": True,
        "fcl073_full_claim_closed": False,
        "fcl075_full_claim_closed": False,
        "general_causal_operational_bridge": "open",
        "remaining_obligations": [
            "Classwise limsup/recovery and full classwise convergence, including recovery for all profiles and orientations",
            "Unconditional natural structured-seed existence for every abstract or realizable feasible IG profile; class nonemptiness and a finite-energy candidate are currently constructed from true minimizer sequences",
            "Rational density and regularization transport for general constrained feasible classes",
            "Orientation-independent canonical IG transport and all-class period/increment realization",
            "Global finite-energy upper bounds and energy limits beyond the proved seeded classwise liminf",
            "General positivity and obstructive-profile classification, periodicity and D6 consequences",
            "FCL-073 causal normal form, spectral/calendar attainment and robust operational-success identification",
            "FCL-071 historical EC.1 constants and threshold correspondence",
            "NP53.2–6 and height/Presburger/minimal-field/weighted-history obligations",
            "Full FCL-073 and FCL-075 claims and all remaining universal-class obligations",
            "External primary-literature audit and novelty assessment",
        ],
        "new_primary_literature_audit": False,
        "implementation_and_review": "local Lean formalization with independent mathematical review",
        "goal_active_at_launch": True,
        "goal_complete": False,
        "novelty_established": False,
        "external_publication": False,
        "development_attempt_counts": {
            "attempts": len(archive["attempts"]),
            "successes": archive["successes"],
            "failed_or_timed_out_attempts": len(archive["attempts"]) - archive["successes"],
            "files": len(archive["files"]),
        },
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
