#!/usr/bin/env python3
"""Freeze G044 only after source and workflow reviews, before the replay."""
import json
from pathlib import Path
import generate_audit
from verify import HERE,REPO,FORMAL,STATUS,SCOPE_KEY,sha,read,hashes,write,preservation,POST_CERTIFICATE_EXCLUSIONS,is_post_certificate_evidence


def main():
    assert not (HERE/'scope.json').exists()
    preservation()
    inv=read(HERE/'reviewed_inventory.json')
    assert inv['status']=='ROOT_ACCEPTED_COMPILED_G044_INVENTORY'
    names,counts=generate_audit.declarations(inv['proof_modules'])
    assert inv['proof_modules']==['GeneralD6ClassConstant'] and len(names)==7
    assert names==inv['declarations'] and counts==inv['counts']
    assert inv['compiled_non_theorem_declarations']==1
    assert (FORMAL/'DegreeSix/GeneralD6ClassAudit.lean').read_text()==generate_audit.source_text()
    research=read(HERE/'independent_research_review.json')
    assert research['status']=='PASS_G044_INDEPENDENT_RESEARCH_REVIEW' and research['independent'] is True
    assert research['sources_sha256']==inv['sources_sha256'] and research['blocking_findings']==[]
    assert research['source_count']==1 and research['theorem_declarations_count']==7
    assert research['review_sha256']==sha(HERE/'reviews/luna_final_research_review.md')
    workflow=read(HERE/'independent_workflow_review.json')
    assert workflow['status']=='PASS_G044_INDEPENDENT_WORKFLOW_REVIEW' and workflow['independent'] is True
    assert workflow['blocking_findings']==[]
    hashes(workflow['scripts_sha256'])
    assert set(workflow['scripts_sha256'])=={str((HERE/n).relative_to(REPO)) for n in ('generate_audit.py','verify.py','integrate.py')}
    assert workflow['review_sha256']==sha(HERE/'reviews/luna_workflow_review.md')
    assert read(HERE/'goal_checkpoint.json')['goal']['status']=='active'
    assert (HERE/'next_goal_plan.md').read_text().strip()
    paths=[p for p in HERE.rglob('*') if p.is_file() and '__pycache__' not in p.parts and p.suffix!='.pyc'
           and not is_post_certificate_evidence(str(p.relative_to(HERE)))]
    paths += [REPO/relative for relative in inv['sources_sha256']]
    paths += [FORMAL/'DegreeSix/GeneralD6ClassAudit.lean']
    # These are point-in-time documentary reviews. Their JSON includes
    # pre-integration state hashes, which stay documentary, not live inputs.
    closure=REPO/'experiments/general_goal_closure_audit_20261014'
    paths += [closure/n for n in ('sol_scope_review.md','luna_requirements_review.md','luna_requirements_review.json')]
    frozen={str(p.relative_to(REPO)):sha(p) for p in paths}
    claims={'d6_class_constant_identification_formalized':True,
      'actual_general_variational_constant_identification_formalized':True,
      'same_class_d6_operational_deficit_constants_formalized':True,
      'degree_six_attached_to_general_class_value':True,
      'all_residue_class_constants_equal_established':False,
      'historical_ig1_ig2_witnesses_identified':False,
      'full_lab_solved':False,'goal_complete':False,
      'fcl073_full_claim_closed':False,'fcl075_full_claim_closed':False,
      'novelty_established':False,'external_publication':False}
    scope={'status':STATUS,'scope_key':SCOPE_KEY,'date':'2026-10-14','validation':'validation_044',
      'proof_modules':inv['proof_modules'],'audit_module':'GeneralD6ClassAudit','declarations':names,
      'required_public_declarations':names,'public_declarations':len(names),'public_declaration_count':len(names),
      'compiled_non_theorem_declarations':1,'inputs_sha256':frozen,'claims':claims,
      'domain':'The original fixed-format goal m,T>=2 and 0<r<m is audited against G034-G044. This new bridge specializes the true general tensor and modular causal problems to m=16,T=3,r=10. A physical real theta lies in the explicit isolating interval and satisfies thetaPoly. The terminal constructs D>=0, a uniform finite centered-profile family and one P>0 with recovery property from the existing general class theorem. For every s<P with a genuine arithmetic intersection witness q0%P=s and q0%45=7, it constructs a seeded feasible IG optimizer and identifies the actual EReal variational minimum to gamma*pencilEnergy(theta). The same data control all divergent scale sequences eventually in that general class: norm gap gamma*E and both actual modular causal deficits3gamma*E; the constant has algebraic degree six. No optimizer, period, class constant or limit is assumed by this terminal. Equality follows from true-minimum identities and uniqueness along q0+45P*n. No equality for incompatible classes, common value for arbitrary classes, minimal period or identification of particular historical IG.1/IG.2 witnesses is asserted. Interface and memory conventions are inherited unchanged from the compiled original modular contract; the new theorem adds no simulator or tester memory.',
      'remaining_obligations':[
        'Independently check the G044 global certificate before registry mutation and audit all original mathematical requirements against G034-G044',
        'Verify local registry/state/session integration and the complete physical preservation chain before updating the goal status',
        'Exact identities with historical IG.1/IG.2 witnesses remain unverified and distinct from the requested existential sufficient-period statement',
        'Broader lab obligations FCL-071 historical constants, NP53.2-NP53.6, height, Presburger, minimal field, weighted requirements and primary-source priority remain open',
        'Updated private memory, full seed x paths probability measure, T=0/1 spectral and other interfaces remain separate extensions',
        'The certified manuscript/PDF0.18 remains unchanged; a new local manuscript version and primary-source audit are future work, without publication'],
      'development_attempt_counts':read(HERE/'development_attempt_manifest.json')['counts'],
      'post_certificate_evidence_exclusions':sorted(POST_CERTIFICATE_EXCLUSIONS),'goal_status_at_freeze':'active'}
    write(HERE/'scope.json',scope)
    print(json.dumps({'status':'PASS_G044_SCOPE_FROZEN','modules':1,'new_theorems':7,
      'reviewed_inputs':len(frozen),'scope_sha256':sha(HERE/'scope.json')},ensure_ascii=False))


if __name__=='__main__':
    main()
