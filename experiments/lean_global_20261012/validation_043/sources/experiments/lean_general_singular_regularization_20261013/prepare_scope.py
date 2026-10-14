#!/usr/bin/env python3
"""Prepare G038 scope after the repository owner's internal go-ahead.

This records the internal review gate for freeze/replay; it does not require
additional user approval. Do not call it until all final modules and notes are
present and the owner signals preparation.
"""
from pathlib import Path
import hashlib
import importlib.util
import json
import re

SESSION = Path(__file__).resolve().parent
REPO = SESSION.parents[1]
ROOT = REPO / "formal/degree_six"
GLOBAL = REPO / "experiments/lean_global_20261012"
BASE_PATH = SESSION / "baseline.json"
BASE = json.loads(BASE_PATH.read_text())
EXPECTED_BASELINE_SHA256 = "6798de8bd836ed9c9e3e4b5019a55879b7fae5a721236b4cca199295bcc36887"
EXPECTED_REGISTRY_SHA256 = "0d076bb99508de0492512a3d4792fff12bc19f126462adb79d51c90b7e6fc4a1"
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
    "general_singular_regularization_generator", SESSION / "generate_audit.py"
)
g = importlib.util.module_from_spec(spec)
spec.loader.exec_module(g)

NOTES = (
    "initial_regularization_review.md",
    "feasible_mix_scope.md",
    "domination_scope.md",
    "singular_regularization_scope.md",
    "exceptional_kernel_integration_scope.md",
    "canonical_kernel_scope.md",
    "orientation_scope.md",
    "orientation_summary.json",
    "canonical_orientation_scope.md",
    "oriented_increment_scope.md",
    "oriented_recovery_scope.md",
    "energy_regularization_independent_review.md",
    "orientation_recovery_independent_review.md",
    "final_regularization_review.md",
)

ALLOWED_ATTEMPT_MODULES = {"DegreeSix." + module for module in g.PROOFS} | {
    "DegreeSix." + g.AUDIT
}
REQUIRED_PUBLIC_DECLARATIONS = {
    "DegreeSix.GeneralTensor.gh_ig_limit_feasible_mix",
    "DegreeSix.GeneralTensor.ig_mix_tensor_tendsto",
    "DegreeSix.GeneralTensor.ig_energy_mix_bound",
    "DegreeSix.GeneralTensor.ig_objective_quadratic_domination",
    "DegreeSix.GeneralTensor.ig_energy_quadratic_domination_bound",
    "DegreeSix.GeneralTensor.ig_energy_mix_tendsto_finite",
    "DegreeSix.GeneralTensor.ig_energy_mix_tendsto_top",
    "DegreeSix.GeneralTensor.ig_energy_mix_tendsto",
    "DegreeSix.GeneralTensor.gh_ig_feasible_regularization",
    "DegreeSix.GeneralTensor.ExceptionalKernel.exceptional_finiteness_counterexample",
    "DegreeSix.GeneralTensor.ExceptionalKernel.canonical_exceptional_kernel_witness",
    "DegreeSix.GeneralTensor.gh_ig_limit_feasible_permute_iff",
    "DegreeSix.GeneralTensor.ig_profile_energy_permute",
    "DegreeSix.GeneralTensor.gh_class_seed_profile_permute_iff",
    "DegreeSix.GeneralTensor.exists_canonical_orientation",
    "DegreeSix.GeneralTensor.ig_oriented_canonical_increment_exists",
    "DegreeSix.GeneralTensor.ig_high_set_exists",
    "DegreeSix.GeneralTensor.ig_oriented_rational_recovery_class",
    "DegreeSix.GeneralTensor.ig_uniform_oriented_rational_recovery",
}
PB_KEY = "lean_global_20261012_generate_general_pb_return_audit"
PB_PRIOR_PATH = GLOBAL / "validation_028/verification.json"
PB_SNAPSHOT = (
    GLOBAL / "validation_028/sources/experiments/lean_global_20261012/"
    "generate_general_pb_return_audit.py"
)


def load_module(name, path):
    module_spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(module_spec)
    module_spec.loader.exec_module(module)
    return module


def axioms(log):
    items = re.findall(r"'([^']+)' depends on axioms: \[([^\]]*)\]", log)
    items += [(name, "") for name in
              re.findall(r"'([^']+)' does not depend on any axioms", log)]
    return {
        name: sorted(axiom.strip() for axiom in used.split(",") if axiom.strip())
        for name, used in items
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
        for artifact in (path, source, log):
            files[str(artifact.relative_to(REPO))] = sha(artifact)
        attempt_records.append({
            "file": str(path.relative_to(REPO)),
            "module": data["module"],
            "returncode": data["returncode"],
            "elapsed_seconds": data["elapsed_seconds"],
            "timeout_seconds": data["timeout_seconds"],
            "source_sha256": data["source_sha256"],
            "source_snapshot": data["source_snapshot"],
            "source_unchanged_during_compilation":
                data["source_unchanged_during_compilation"],
            "log_sha256": data["log_sha256"],
        })
        active = ROOT / (data["module"].replace(".", "/") + ".lean")
        if data["returncode"] == 0 and sha(active) == data["source_sha256"]:
            latest[data["module"]] = (path, data)

    assert set(latest) >= ALLOWED_ATTEMPT_MODULES, sorted(
        ALLOWED_ATTEMPT_MODULES - set(latest)
    )
    for module in ALLOWED_ATTEMPT_MODULES:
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
    assert base["previous_inputs"] == 905
    assert base["preserved_compiled_modules"] == 410
    assert base["audited_declarations"] == 2576
    assert base["prior_generators"] == 44
    assert sha(PRIOR_PATH) == base["previous_validation_sha256"]
    assert sha(INTEGRITY_PATH) == base["previous_final_integrity_sha256"]
    assert sha(INTEGRITY_PATH) == base["scratch_final_integrity_sha256"]
    assert integrity["math_validation_sha256"] == sha(PRIOR_PATH)
    assert integrity["goal_status"] == "active" and integrity["goal_complete"] is False
    assert integrity["frozen_G037_inputs_preserved"] == 905
    assert integrity["global_compiled_modules_preserved"] == 410
    assert integrity["global_audited_declarations"] == 2576
    assert integrity["local_scratch_included_in_global_G037"] is False
    assert integrity["fcl073_full_claim_closed"] is False
    assert integrity["fcl075_full_claim_closed"] is False
    assert sha(SESSION / "registry_before.json") == base["registry_sha256"]
    assert (REPO / "reports/claims.json").read_bytes() == (
        SESSION / "registry_before.json"
    ).read_bytes()
    assert len(prior["source_sha256"]) == base["previous_inputs"] == 905
    assert len(prior["builds"]) == base["preserved_compiled_modules"] == 410
    assert prior["audited_declarations"] == base["audited_declarations"] == 2576
    assert len(prior["generation"]) == base["prior_generators"] == 44
    assert len(base["preserved_manuscript_artifacts"]) == 26
    assert len(base["preserved_manuscript_verification_artifacts"]) == 128
    assert len(base["preserved_scratch_artifacts"]) == 63
    assert integrity["artifacts_sha256"] == base["preserved_scratch_artifacts"]
    for path, digest in prior["source_sha256"].items():
        assert sha(REPO / path) == digest, path
        assert sha(PRIOR_PATH.parent / "sources" / path) == digest, path
    for path, digest in base["preserved_manuscript_artifacts"].items():
        assert sha(REPO / path) == digest, path
    for path, digest in base["preserved_manuscript_verification_artifacts"].items():
        assert sha(REPO / path) == digest, path
    for path, digest in base["preserved_scratch_artifacts"].items():
        assert sha(REPO / path) == digest, path

    missing_modules = [
        module for module in g.EXPECTED_PROOFS
        if not (ROOT / "DegreeSix" / (module + ".lean")).exists()
    ]
    assert not missing_modules, ("G038 proof-source list is incomplete", missing_modules)
    required_paths = [ROOT / "DegreeSix" / (module + ".lean") for module in g.PROOFS]
    required_paths += [ROOT / "DegreeSix" / (g.AUDIT + ".lean")]
    required_paths += [SESSION / name for name in NOTES]
    required_paths += [
        SESSION / "baseline.json",
        SESSION / "registry_before.json",
        SESSION / "compile.py",
        SESSION / "generate_audit.py",
        SESSION / "prepare_scope.py",
        SESSION / "verify.py",
        PRIOR_PATH,
        INTEGRITY_PATH,
        PB_PRIOR_PATH,
        PB_SNAPSHOT,
    ]
    missing = [str(path) for path in required_paths if not path.exists()]
    assert not missing, missing
    assert (ROOT / "DegreeSix" / (g.AUDIT + ".lean")).read_text() == g.source_text()

    declarations = set(g.names())
    assert len(g.PROOFS) == 10
    assert len(declarations) == 105, len(declarations)
    assert REQUIRED_PUBLIC_DECLARATIONS <= declarations, sorted(
        REQUIRED_PUBLIC_DECLARATIONS - declarations
    )
    archive = check_attempts()
    reviewed = required_paths[:]
    reviewed += sorted(
        path for path in SESSION.glob("*.md")
        if path.name != "session.md" and path not in reviewed
    )

    scope = {
        "status": "PASS_LEAN_GENERAL_SINGULAR_REGULARIZATION_AND_ORIENTED_RECOVERY",
        "date": "2026-10-13",
        "proof_modules": list(g.PROOFS),
        "audit_module": g.AUDIT,
        "required_public_declarations": sorted(REQUIRED_PUBLIC_DECLARATIONS),
        "reviewed_source_sha256": {
            str(path.relative_to(REPO)): sha(path) for path in reviewed
        },
        "reviewed_notes": [
            str(path.relative_to(REPO)) for path in reviewed
            if path.suffix in {".md", ".json"}
        ],
        "baseline": {
            "previous_validation": str(PRIOR_PATH.relative_to(REPO)),
            "previous_validation_sha256": sha(PRIOR_PATH),
            "previous_final_integrity": str(INTEGRITY_PATH.relative_to(REPO)),
            "previous_final_integrity_sha256": sha(INTEGRITY_PATH),
            "scratch_final_integrity_sha256": sha(INTEGRITY_PATH),
            "previous_inputs_preserved": 905,
            "previous_compiled_modules_preserved": 410,
            "previous_audited_declarations": 2576,
            "manuscript_artifacts_preserved": 26,
            "manuscript_verification_artifacts_preserved": 128,
            "scratch_artifacts_preserved": 63,
            "prior_generator_count": 44,
            "registry_sha256": base["registry_sha256"],
        },
        "domain": (
            "For each fixed m,T>0, profile delta and coefficient c, the extended "
            "energy is the supremum over all centered real potentials. For every "
            "filter, tensors B,B0 and eta tending to zero, eta eventually in "
            "[0,1), and cellwise nonnegative B0, the energy of the convex mixture "
            "converges in EReal: to the same finite value at a finite-energy B, "
            "and to +infinity at an infinite-energy B. If B and B0 lie in the "
            "same fixed (m,T,r,high) closed feasible IG fiber, the mixture is "
            "eventually feasible and converges to B. A separate quadratic "
            "domination theorem transfers a real upper bound L to L/a whenever "
            "a>0 and a*Q_B(x)<=Q_C(x) for every centered test. An exact "
            "exceptional witness is confined to T=2,m=4,r=2,q=16. Independent "
            "modewise permutations transport the fixed-orientation objects and "
            "any already existing natural structured seed; they do not create "
            "seeds for arbitrary feasible profiles. For every m,T>=2 and "
            "0<r<m, one positive period P is built from a canonical high set "
            "of size r before q0, the independent high labels, the seed tensor, "
            "or the target coupling are chosen. Given any q0>=2*m*T, any "
            "orientation with r high labels in every mode, an integer seed in "
            "integerDomain with ghMinimizerStructure, and any rational "
            "ghIGLimitFeasible target B, the theorem constructs a ray at "
            "q_n=igRecoveryIndex q0 P n. Every term remains in the natural "
            "domain, has the exact seed centered-layer profile and structural "
            "GH margins/support, and converges cellwise after normalization "
            "to B. A finite C bounds |A_n(e)-q_n*B(e)| for every n and cell; "
            "every q>=q0 in the same residue class also has such a tensor. "
            "This gives no seed existence for an unseeded profile, no claim "
            "that the structural predicate is actual energy minimality, and "
            "no rational density or recovery theorem for irrational targets."
        ),
        "quantifiers": (
            "For all natural m,T with m>0 and T>0, all B,B0, delta and real c, "
            "every filter l, and every eta with Tendsto eta l (nhds 0) and "
            "eventually 0<=eta<1, if B0 is cellwise nonnegative then "
            "igProfileEnergyGeneral (mixTensor (eta n) B B0) delta c tends in "
            "EReal to igProfileEnergyGeneral B delta c. No energy finiteness "
            "assumption is made in the extended-real statement. If B and B0 "
            "are feasible for the same m,T,r,high, the mixtures are eventually "
            "feasible in that fiber. Separately, for all a>0 and all centered "
            "x, a*Q_B(x)<=Q_C(x), together with the real upper bound "
            "igProfileEnergyGeneral B delta c<=L, gives "
            "igProfileEnergyGeneral C delta c<=L/a. The exceptional theorem "
            "asserts one exact feasible witness and one natural structured seed "
            "at q=16, not a family over q. Separately, for all natural "
            "m,T>=2 and 0<r<m, a single P>0 is constructed before all later "
            "inputs. For every q0>=2*m*T, every modewise high pattern with "
            "highSize(high t)=r, every A0 in integerDomain m T q0 r with "
            "ghMinimizerStructure, and every cellwise-rational B satisfying "
            "ghIGLimitFeasible for that same orientation, there are R and C>=0 "
            "such that for each n, R n is in integerDomain at "
            "q_n=igRecoveryIndex q0 P n, has ghMinimizerStructure and exactly "
            "the centeredLayerDeviation profile of A0; for every cell e, "
            "(R n e)/q_n tends to B e and |R n e-q_n*B e|<=C for all n,e. "
            "Every q>=q0 with q mod P=q0 mod P is covered by one such tensor. "
            "These conclusions are conditional on the supplied structural "
            "seed and rational target; they do not assert target density or "
            "identify structural witnesses with energy minimizers."
        ),
        "extended_energy_mixture_converges_at_all_ereal_values": True,
        "finite_energy_mixture_converges_to_same_value": True,
        "infinite_energy_mixture_converges_to_top": True,
        "same_fiber_feasibility_eventual": True,
        "quadratic_domination_requires_explicit_real_bound": True,
        "exceptional_counterexample_exact_seed_q16": True,
        "exceptional_seed_minimizer_claim": False,
        "orientation_permutation_covariance": True,
        "canonical_high_set_constructed_from_r": True,
        "orientation_independent_positive_period": True,
        "period_chosen_before_q0_orientation_seed_target": True,
        "oriented_increment_constructed_for_each_orientation": True,
        "oriented_recovery_requires_existing_natural_seed": True,
        "rational_feasible_target_recovery": True,
        "cellwise_target_convergence": True,
        "uniform_cell_offset_over_ray_and_cells": True,
        "whole_eventual_residue_class_covered": True,
        "rational_density_proved": False,
        "irrational_target_recovery_proved": False,
        "structural_seed_is_actual_energy_minimizer_proved": False,
        "all_abstract_profiles_seeded": False,
        "full_ig_limsup_or_limit": False,
        "full_ig_recovery": False,
        "exceptional_mixture_is_coercive": False,
        "fcl073_full_claim_closed": False,
        "fcl075_full_claim_closed": False,
        "general_causal_operational_bridge": "open",
        "remaining_obligations": [
            "Full IG limsup/recovery and equality or convergence of the complete integer minimum sequence",
            "Exact rational density of feasible IG targets and recovery for arbitrary, possibly irrational, targets; continuous EReal energy regularization by convex mixtures is already proved but does not provide this density or recovery",
            "A general full-kernel criterion for finite IG energy; the exceptional disconnected example shows that coarse-kernel orthogonality alone need not imply finiteness",
            "Characterize which structurally seeded profiles are actually optimal and establish the asymptotic values of the true integer minimum",
            "A finite norm upper bound sufficient to recover the finite variational minimum of a seeded class, including irrational optimizers via rational approximation; this is not universal finiteness of energy for every feasible B and profile",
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
