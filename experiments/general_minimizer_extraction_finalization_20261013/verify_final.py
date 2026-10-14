#!/usr/bin/env python3
"""Read-only integrity audit of G037, manuscript 0.14 and the full open goal."""
from pathlib import Path
import hashlib,json,subprocess
HERE=Path(__file__).resolve().parent;REPO=HERE.parents[1]
read=lambda p:json.loads(p.read_text());sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
lot=REPO/'experiments/lean_general_minimizer_extraction_20261013';base=read(lot/'baseline.json')
math=REPO/'experiments/lean_global_20261012/validation_037/verification.json';r=read(math)
mc=REPO/'experiments/manuscript_general_minimizer_extraction_sync_20261013/verification.json';m=read(mc)
assert r['status']=='PASS_LEAN_GENERAL_MINIMIZER_EXTRACTION_AND_CLASS_LOWER'
assert m['status']=='PASS_WSL_MANUSCRIPT_V0_14_GENERAL_MINIMIZER_LIMINF_SYNC'
assert m['lean_validation_sha256']==sha(math)
assert sha(REPO/base['previous_validation'])==base['previous_validation_sha256']
assert sha(REPO/base['previous_final_integrity'])==base['previous_final_integrity_sha256']
for p,h in r['source_sha256'].items():
 assert sha(REPO/p)==h and sha(math.parent/'sources'/p)==h,p
for module,d in r['builds'].items():
 rel=module.replace('.','/')+'.olean';assert d['returncode']==0
 assert sha(REPO/'formal/degree_six/.lake/build/lib/lean'/rel)==d['olean_sha256'],module
 assert sha(math.parent/'compiled'/rel)==d['olean_sha256'],module
 log=math.parent/(module.replace('.','_')+'.log')
 assert sha(log)==d['log_sha256'] and 'warning:' not in log.read_text() and 'error:' not in log.read_text(),module
attempt_files={}
for rel in r['source_sha256']:
 if Path(rel).name=='development_attempt_manifest.json':
  manifest=read(REPO/rel)
  for file,digest in manifest['files_sha256'].items():
   assert sha(REPO/file)==digest,file
   if file in attempt_files:assert attempt_files[file]==digest,file
   attempt_files[file]=digest
current_attempts=read(lot/'development_attempt_manifest.json')
assert current_attempts['counts']==r['development_attempts']
assert len(current_attempts['files_sha256'])==78
for name,d in r['generation'].items():
 assert d['returncode']==0 and sha(math.parent/(name+'.log'))==d['log_sha256'],name
assert len(r['builds'])==410 and r['audited_declarations']==2576
assert r['new_audited_declarations']==38 and r['freshly_recompiled_modules']==15
assert r['preserved_compiled_modules']==395 and r['previous_milestone_inputs_preserved']==735
assert len(r['generation'])==44 and len(r['dependencies'])==9
assert all(set(a)<= {'propext','Classical.choice','Quot.sound'} for a in r['axiom_audit'].values())
for pkg in read(REPO/'formal/degree_six/lake-manifest.json')['packages']:
 commit=subprocess.check_output(['git','-C',str(REPO/'formal/degree_six/.lake/packages'/pkg['name']),'rev-parse','HEAD'],text=True).strip()
 assert commit==pkg['rev']==r['dependencies'][pkg['name']]
exceptions={'AGENTS.md','README.md','STATE.md','RESEARCH_QUESTION.md','formal/degree_six/README.md','manuscripts/degree_six/README.md','reports/claims.json'}
protected={p:h for p,h in read(REPO/'experiments/lean_global_20261012/baseline_sha256.json')['files'].items() if p not in exceptions}
assert len(protected)==4976
for p,h in protected.items():assert sha(REPO/p)==h,p
for key in ['preserved_manuscript_artifacts','preserved_manuscript_verification_artifacts']:
 for p,h in base[key].items():assert sha(REPO/p)==h,p
for key in ['artifacts_sha256','frozen_previous_manuscript_artifacts_sha256',
 'frozen_previous_verification_artifacts_sha256','frozen_v0_12_verification_artifacts_sha256',
 'frozen_v0_11_verification_artifacts_sha256','frozen_v0_10_verification_artifacts_sha256']:
 for p,h in m[key].items():assert sha(REPO/p)==h,p
activeprior=read(REPO/base['previous_final_integrity'])
scopeprior=REPO/'experiments/general_singular_liminf_finalization_20261013/manuscript_scope_final_integrity.json'
assert sha(scopeprior)==activeprior['scope_final_integrity_sha256']
originalprior=REPO/'experiments/general_singular_liminf_finalization_20261013/final_integrity.json'
assert sha(originalprior)==read(scopeprior)['previous_g036_final_integrity_sha256']
oldfinal=read(originalprior)
for key in ['independent_reviews_sha256','abstract_consultation_sha256']:
 for p,h in oldfinal[key].items():assert sha(REPO/p)==h,p
registry=read(REPO/'reports/claims.json');prior=read(lot/'registry_before.json')
assert len(registry['claims'])==262 and len(registry['formal_verifications'])==39
changed=[a['id'] for a,b in zip(prior['claims'],registry['claims']) if a!=b];assert changed==['FCL-075']
assert registry['formal_verifications'][:-1]==prior['formal_verifications']
assert registry['manuscript_drafts'][:-1]==prior['manuscript_drafts']
assert registry['manuscript_outputs'][:-1]==prior['manuscript_outputs']
assert registry['formal_verifications'][-1]['verification_sha256']==sha(math)
assert registry['manuscript_drafts'][-1]==m['registry_draft'] and registry['manuscript_outputs'][-1]==m['registry_output']
for key in prior:
 if key not in {'audit_date','note','claims','formal_verifications','manuscript_drafts','manuscript_outputs'}:assert prior[key]==registry[key],key
assert subprocess.check_output(['git','rev-parse','HEAD'],cwd=REPO,text=True).strip()==base['base_commit']
scope=r['general_minimizer_extraction_scope']
assert scope['global_D_chosen_before_residue_quantifiers'] and scope['seed_need_not_be_minimizer']
assert scope['class_minimum_finite'] and scope['class_minimum_attained']
assert scope['class_liminf_for_every_divergent_sequence_eventually_in_class']
assert not scope['classwise_limsup_recovery'] and not scope['full_classwise_limit']
assert not scope['fcl073_full_claim_closed'] and not scope['fcl075_full_claim_closed']
assert not r['goal_complete'] and not m['goal_complete']
checkpoint=read(HERE/'goal_checkpoint.json');assert checkpoint['goal']['status']=='active'
reviews=[HERE/'math_independent_review.md',HERE/'manuscript_independent_review.md',HERE/'review_finalization_scripts.md']
assert all(p.exists() for p in reviews)
consult=REPO/'experiments/claude_general_singular_limsup_abstract_20261013';run=read(consult/'run.json')
assert run['max_agentic_turns']==1 and run['timeout_seconds']==2700 and run['max_output_tokens_per_turn']==128000
assert run['tools_enabled'] is False and run['automatic_relaunch'] is False
assert run['cwd']=='/tmp' and run['authorization']=='Conserver le CLI et la limite stricte de 45 minutes'
argv=run['argv'];assert argv[argv.index('--model')+1]=='claude-opus-5-5' and argv[argv.index('--effort')+1]=='high'
assert argv[argv.index('--max-turns')+1]=='1' and argv[argv.index('--tools')+1]==''
assert run['status']=='TERMINAL_OK' and run['returncode']==0 and run['num_turns']==1
assert run['usage']['output_tokens']==91662 and run['usage']['output_tokens_details']['thinking_tokens']==77762
assert not run['timed_out'] and not run['interrupted'] and not run['cleanup_reap_pending']
assert sha(REPO/'experiments/claude_cli_policy_20261013/policy.json')==run['policy_sha256']
assert sha(REPO/'experiments/claude_cli_policy_20261013/run.py')==run['runner_sha256']
assert (consult/'sol_analytic_review.md').exists() and (consult/'luna_consultation_review.md').exists()
assert read(consult/'exceptional_kernel_counterexample.json')['status']=='PASS_EXACT_RATIONAL_EXCEPTIONAL_KERNEL_COUNTEREXAMPLE'
assert read(consult/'exceptional_kernel_counterexample.json')['all_naturals_formalized_in_lean'] is False
assert read(consult/'exceptional_kernel_counterexample.json')['claude_universal_finiteness_claim_accepted'] is False
assert run['status'].startswith('TERMINAL'), 'Do not freeze consultation while running'
assert run['elapsed_seconds']<=2700
assert sha(consult/'prompt.txt')==run['prompt_sha256']
assert sha(consult/'result.json')==run['result_sha256'] and sha(consult/'stderr.log')==run['stderr_sha256']
assert (consult/'response.md').read_text()==read(consult/'result.json')['result']+'\n', 'Raw Claude response must remain exact'
abstract=dict(oldfinal['abstract_consultation_sha256'])
for p in consult.iterdir():
 if p.is_file():abstract[str(p.relative_to(REPO))]=sha(p)
result={
 'status':'PASS_GENERAL_MINIMIZER_EXTRACTION_CLASS_LOWER_FINALIZATION',
 'math_validation_sha256':sha(math),'manuscript_validation_sha256':sha(mc),
 'previous_integrity_chain_sha256':{str(p.relative_to(REPO)):sha(p) for p in [REPO/base['previous_final_integrity'],scopeprior,originalprior]},
 'frozen_inputs_preserved':len(r['source_sha256']),'compiled_modules_preserved':len(r['builds']),
 'archived_development_attempt_files_verified':len(attempt_files),'current_attempt_files_verified':78,
 'protected_historical_files_preserved':len(protected),'old_manuscript_artifacts_preserved':24,
 'old_manuscript_verification_artifacts_preserved':110,'new_manuscript_artifacts_verified':len(m['artifacts_sha256']),
 'registry_claims':262,'registry_formal_verifications':39,'registry_sha256':sha(REPO/'reports/claims.json'),
 'source_sha256':m['registry_draft']['source_sha256'],'pdf_sha256':m['registry_output']['sha256'],
 'independent_reviews_sha256':{str(p.relative_to(REPO)):sha(p) for p in reviews},
 'abstract_consultation_sha256':abstract,'claude_limsup_consultation_status':run['status'],
 'private_source_files_transmitted_in_consultation':0,'base_commit':base['base_commit'],
 'state_documents_sha256':{str(p.relative_to(REPO)):sha(p) for p in [REPO/n for n in ['README.md','STATE.md','RESEARCH_QUESTION.md','formal/degree_six/README.md','manuscripts/degree_six/README.md']]},
 'finalization_scripts_sha256':{str(p.relative_to(REPO)):sha(p) for p in HERE.glob('*.py')},
 'next_work_plan_sha256':sha(HERE/'next_goal_plan.md'),'goal_checkpoint_sha256':sha(HERE/'goal_checkpoint.json'),
 'session_notes_sha256':sha(lot/'notes/session.md'),
 'claude_universal_exceptional_finiteness_claim_rejected':True,'counterexample_lean_formalization':'open',
 'goal_status':'active','goal_complete':False,'fcl073_full_claim_closed':False,'fcl075_full_claim_closed':False,
 'class_liminf_closed':True,'class_limsup_closed':False,'external_publication':False,'novelty_established':False}
path=HERE/'final_integrity.json';assert not path.exists(),'Final integrity report is immutable'
path.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'status':result['status'],'sha256':sha(path),'modules':len(r['builds']),'goal_complete':False}))
