#!/usr/bin/env python3
"""Freeze the accepted scientific inventory and complete pre-replay evidence."""
import json
from pathlib import Path
import generate_audit
from verify import HERE,REPO,FORMAL,STATUS,SCOPE_KEY,sha,read,hashes,write,preservation


def main():
    assert not (HERE/"scope.json").exists(), "The accepted scope is immutable"
    preservation()
    inv=read(HERE/"reviewed_inventory.json")
    names,counts=generate_audit.declarations(inv["proof_modules"])
    assert names==inv["declarations"] and counts==inv["counts"] and len(names)==70
    assert inv["compiled_public_definitions"]==22
    assert (FORMAL/"DegreeSix/GeneralCausalRobustnessAudit.lean").read_text()==generate_audit.source_text()
    research=read(HERE/"independent_research_review.json")
    assert research["status"]=="PASS_G042_INDEPENDENT_RESEARCH_REVIEW" and research["independent"] is True
    assert research["sources_sha256"]==inv["sources_sha256"] and research["blocking_findings"]==[]
    workflow=read(HERE/"independent_workflow_review.json")
    assert workflow["status"]=="PASS_G042_INDEPENDENT_WORKFLOW_REVIEW" and workflow["independent"] is True
    assert workflow["blocking_findings"]==[]
    hashes(workflow["scripts_sha256"])
    assert set(workflow["scripts_sha256"])=={str((HERE/name).relative_to(REPO)) for name in ("verify.py","generate_audit.py","integrate.py")}
    assert research["review_sha256"]==sha(HERE/"reviews/luna_final_research_review.md")
    assert workflow["review_sha256"]==sha(HERE/"reviews/luna_workflow_review.md")
    assert read(HERE/"goal_checkpoint.json")["goal"]["status"]=="active"
    assert (HERE/"next_goal_plan.md").read_text().strip()
    consultation=REPO/"experiments/claude_private_tester_seed_abstract_20261014"
    assert read(consultation/"run.json")["status"]=="TERMINAL_OK"
    assert {"prompt.txt","prepared_command.json","result.json","response.md","stderr.log","run.json","root_review.md","luna_review.md"} <= {p.name for p in consultation.iterdir() if p.is_file()}
    paths=[p for p in HERE.rglob("*") if p.is_file() and "__pycache__" not in p.parts
           and p!=HERE/"notes/session.md" and p.suffix!=".pyc"]
    paths += [REPO/relative for relative in inv["sources_sha256"]]
    paths += [FORMAL/"DegreeSix/GeneralCausalRobustnessAudit.lean"]
    paths += [p for p in consultation.rglob("*") if p.is_file()]
    frozen={str(p.relative_to(REPO)):sha(p) for p in paths}
    claims={
      "state_budget_padding_formalized":True,
      "at_most_state_minimax_equality_and_attainment_formalized":True,
      "joint_history_state_stability_uniform_formalized":True,
      "general_kernel_rationalization_closed":True,
      "rational_support_preservation_formalized":True,
      "rational_minimax_and_success_values_equal_real":True,
      "rational_attainment_established":False,
      "finite_initial_private_seed_minimax_formalized":True,
      "universal_behavioral_realization_formalized":False,
      "arbitrary_measurable_seed_pushforward_formalized":False,
      "private_updated_memory_representation_formalized":False,
      "general_private_seed_reduction_closed":False,
      "general_history_and_antecedence_obligations_closed":False,
      "full_historical_arithmetic_claims_closed":False,
      "fcl073_full_claim_closed":False,"fcl075_full_claim_closed":False,
      "goal_complete":False,"novelty_established":False,"external_publication":False}
    scope={"status":STATUS,"scope_key":SCOPE_KEY,"date":"2026-10-14","validation":"validation_042",
      "proof_modules":inv["proof_modules"],"audit_module":"GeneralCausalRobustnessAudit",
      "declarations":names,"required_public_declarations":names,"public_declarations":len(names),
      "public_declaration_count":len(names),"compiled_public_definitions":22,
      "inputs_sha256":frozen,"claims":claims,
      "domain":"Finite causal machines: action before joint observation/state update; external clock; simulator state is its only persistent memory, no shared persistent seed. Transport, prefix stability and rational density cover every natural horizon and finite observation space. The terminal minimax/success identities require m>0, T>=2, nonempty finite labels L with card L=m*q+r, observations L and a neutral ideal action. The true domain k<=m is distinct from exact m and is proved equivalent by one fixed padded machine. Rational machines have exactly normalized rational rows; one epsilon-approximation precedes all real preparations and behavioral adaptive policies, preserving every zero row coordinate. No rational optimizer is asserted. Independent finite initial tester seeds are retained privately in an actual joint recursion, with arbitrary conditional behavioral policies and a supremum over all finite seed sizes; this is not yet universal behavioral realization or arbitrary measurable-seed reduction.",
      "remaining_obligations":[
        "Universal behavioral realization of finite table mixtures and converse product-table representation remain uncompiled",
        "Arbitrary measurable independent private seeds and updated private tester memory representations remain uncompiled",
        "Joint terminals combining all budget/rational/private-seed constraints and class consequences remain to be compiled explicitly",
        "Historical D6/general energy, centered-profile and arithmetic-class constant correspondences remain distinct obligations",
        "Terminal spectral T=0/1 identities, other interfaces, non-label observations or no neutral action remain separate lab variants",
        "FCL-071 historical constants, NP53.2-NP53.6, height, Presburger, minimal field and weighted requirements remain open",
        "Primary-source priority audit remains open; Claude historical references were not verified",
        "Manuscript 0.18 remains certified and unchanged; G042 synchronization is pending a new local version"],
      "development_attempt_counts":read(HERE/"development_attempt_manifest.json")["counts"],
      "goal_status":"active"}
    write(HERE/"scope.json",scope)
    print(json.dumps({"status":"PASS_G042_SCOPE_FROZEN","proof_modules":len(inv["proof_modules"]),
       "public_theorems":len(names),"compiled_definitions":22,"reviewed_inputs":len(frozen),
       "scope_sha256":sha(HERE/"scope.json")},ensure_ascii=False))


if __name__=="__main__":
    main()
