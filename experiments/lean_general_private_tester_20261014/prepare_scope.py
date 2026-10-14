#!/usr/bin/env python3
"""Freeze the independently accepted G043 scope before the global replay."""
from pathlib import Path
import json
import generate_audit
from verify import HERE,REPO,FORMAL,STATUS,SCOPE_KEY,sha,read,hashes,write,preservation


def main():
    assert not (HERE/'scope.json').exists(), 'The accepted scope is immutable'
    preservation()
    inv=read(HERE/'reviewed_inventory.json')
    assert inv['status']=='ROOT_ACCEPTED_COMPILED_G043_INVENTORY'
    names,counts=generate_audit.declarations(inv['proof_modules'])
    assert names==inv['declarations'] and counts==inv['counts'] and len(names)==71
    assert len(inv['proof_modules'])==8 and inv['compiled_non_theorem_declarations']==36
    assert sum(inv['non_theorem_counts_by_module'].values())==36
    assert (FORMAL/'DegreeSix/GeneralPrivateTesterAudit.lean').read_text()==generate_audit.source_text()
    research=read(HERE/'independent_research_review.json')
    assert research['status']=='PASS_G043_INDEPENDENT_RESEARCH_REVIEW' and research['independent'] is True
    assert research['sources_sha256']==inv['sources_sha256'] and research['blocking_findings']==[]
    workflow=read(HERE/'independent_workflow_review.json')
    assert workflow['status']=='PASS_G043_INDEPENDENT_WORKFLOW_REVIEW' and workflow['independent'] is True
    assert workflow['blocking_findings']==[]
    hashes(workflow['scripts_sha256'])
    assert set(workflow['scripts_sha256'])=={str((HERE/n).relative_to(REPO)) for n in ('verify.py','generate_audit.py','integrate.py')}
    assert research['review_sha256']==sha(HERE/'reviews/luna_final_research_review.md')
    assert workflow['review_sha256']==sha(HERE/'reviews/luna_workflow_review.md')
    assert read(HERE/'goal_checkpoint.json')['goal']['status']=='active'
    assert (HERE/'next_goal_plan.md').read_text().strip()
    consultation=REPO/'experiments/claude_private_tester_seed_abstract_20261014'
    assert read(consultation/'run.json')['status']=='TERMINAL_OK'
    assert {'prompt.txt','prepared_command.json','result.json','response.md','stderr.log','run.json','root_review.md','luna_review.md'} <= {p.name for p in consultation.iterdir() if p.is_file()}
    # Session notes are deliberately finalized after the replay. Every other
    # existing pre-certificate file is frozen, including failed attempts and
    # initial/corrected workflow-review snapshots. Future receipts are excluded.
    post={'scope.json','notes/session.md','independent_check.json','independent_global_review.json',
          'reviews/luna_global_review.md','integration.json','final_integrity.json'}
    paths=[p for p in HERE.rglob('*') if p.is_file() and '__pycache__' not in p.parts
           and str(p.relative_to(HERE)) not in post and p.suffix!='.pyc']
    paths += [REPO/relative for relative in inv['sources_sha256']]
    paths += [FORMAL/'DegreeSix/GeneralPrivateTesterAudit.lean']
    paths += [p for p in consultation.rglob('*') if p.is_file()]
    frozen={str(p.relative_to(REPO)):sha(p) for p in paths}
    claims={
      'state_budget_padding_formalized':True,
      'at_most_state_minimax_equality_and_attainment_formalized':True,
      'joint_history_state_stability_uniform_formalized':True,
      'general_kernel_rationalization_closed':True,
      'rational_support_preservation_formalized':True,
      'rational_minimax_and_success_values_equal_real':True,
      'rational_attainment_established':False,
      'finite_initial_private_seed_minimax_formalized':True,
      'universal_behavioral_realization_formalized':True,
      'behavioral_product_table_representation_formalized':True,
      'arbitrary_measurable_seed_pushforward_formalized':True,
      'arbitrary_measurable_table_seed_pushforward_formalized':True,
      'measurable_table_seed_minimax_formalized':True,
      'joint_rational_budget_measurable_table_terminal_formalized':True,
      'private_updated_memory_representation_formalized':False,
      'full_seed_path_joint_measure_constructed':False,
      'general_private_seed_reduction_closed':False,
      'general_history_and_antecedence_obligations_closed':False,
      'full_historical_arithmetic_claims_closed':False,
      'fcl073_full_claim_closed':False,'fcl075_full_claim_closed':False,
      'goal_complete':False,'novelty_established':False,'external_publication':False}
    scope={'status':STATUS,'scope_key':SCOPE_KEY,'date':'2026-10-14','validation':'validation_043',
      'proof_modules':inv['proof_modules'],'audit_module':'GeneralPrivateTesterAudit',
      'declarations':names,'required_public_declarations':names,'public_declarations':len(names),
      'public_declaration_count':len(names),'compiled_non_theorem_declarations':36,
      'inputs_sha256':frozen,'claims':claims,
      'domain':'Finite causal machines use an external clock, full histories of past actions and observations, and action before a joint observation/state transition. The simulator retains only its explicit finite state, without a shared persistent seed. Factorization and table realization cover every natural horizon and every finite observation type, possibly empty. A normalized finite table distribution yields one behavioral policy before all machines, labels and preparations; a fallback action a0 is explicit on zero-weight histories. Conversely the normalized independent product of all contingent decisions realizes every behavioral policy, including zero coordinates. For an arbitrary probability space and coordinate-measurable contingent decisions, the finite table pushforward and integrals of actual conditional causal laws are constructed, with integrability, positivity and normalization derived. The seed is private and independent of label, machine and preparation. The genuine supremum ranges over all seed types in Type u, their measurable spaces and probability laws, measurable decisions and preparations in that universe. The real-machine infimum is selected before this supremum. The spectral and joint rational-budget terminal requires m>0, T>=2, finite nonempty labels L with card L=m*q+r, observations L and a neutral ideal action. Rationality constrains every already normalized encoder/transition row; the domain is the union k<=m, and one rational epsilon-machine is selected before all measurable seeds and preparations. Rational attainment, a full joint measure on seed x paths, and representation of arbitrary updated private memory are not asserted.',
      'remaining_obligations':[
        'Audit closure of the originally requested FCL-073/075 scope against actual compiled statements, distinguishing essential obligations from extra lab variants',
        'Historical D6/general energy, centered-profile and arithmetic-class constant correspondences require a precise separate correspondence audit',
        'Representation of arbitrary private memory updated by general kernels remains uncompiled; determine whether it is required by the original interface',
        'The full probability measure on seed x paths is not constructed; G043 proves actual integrated prefix/state and observable laws',
        'Spectral T=0/1 identities, other interfaces, non-label observations and no neutral action remain separate variants',
        'FCL-071 historical constants, NP53.2-NP53.6, height, Presburger, minimal field and weighted requirements remain open in the larger lab',
        'Primary-source priority audit remains open; historical references in the Claude consultation were not verified',
        'Manuscript 0.18 remains certified and unchanged; G042/G043 synchronization requires a new local version'],
      'development_attempt_counts':read(HERE/'development_attempt_manifest.json')['counts'],
      'post_certificate_evidence_exclusions':sorted(post),'goal_status':'active'}
    write(HERE/'scope.json',scope)
    print(json.dumps({'status':'PASS_G043_SCOPE_FROZEN','proof_modules':8,'public_theorems':71,
      'compiled_non_theorems':36,'reviewed_inputs':len(frozen),'scope_sha256':sha(HERE/'scope.json')},ensure_ascii=False))


if __name__=='__main__':
    main()
