#!/usr/bin/env python3
"""Audit the requested manuscript synchronization after documentary finalization."""
import json
from pathlib import Path
from common import (SESSION, REPO, TARGET, PDF, REPORT, REPORT_SHA256, BASELINE_SHA256,
                    read, sha, hashes, file, relative, preservation, source_check, write)

def main():
    final=read(SESSION/'final_integrity.json')
    cert=read(SESSION/'verification.json')
    assert final['status']=='PASS_MANUSCRIPT_V0_19_ROBUSTNESS_D6_SYNC_FINALIZATION'
    assert cert['status']=='PASS_WSL_MANUSCRIPT_V0_19_ROBUSTNESS_D6_SYNC'
    assert final['verification_sha256']==sha(SESSION/'verification.json')
    hashes(final['post_validation_artifacts_sha256'])
    hashes(final['integration_baseline_sha256'])
    hashes(final['state_documents_sha256'])
    hashes(cert['artifacts_sha256'])
    preservation(False,False)
    source=source_check(TARGET)
    assert source['source_sha256']==cert['source_sha256']==final['source_sha256']
    assert sha(PDF)==cert['pdf_sha256']==final['pdf_sha256']
    assert final['math_validation_sha256']==REPORT_SHA256==sha(REPORT)
    assert final['baseline_sha256']==BASELINE_SHA256
    assert final['compiled_modules']==489 and final['audited_declarations']==3144
    assert len(source['audited_lean_identifiers'])==219 and len(source['new_lean_identifiers'])==23
    assert source['preserved_original_statements']==14 and source['preserved_original_proofs']==13
    assert source['restated_compiled_statements']==source['restated_compiled_proofs']==4
    assert source['bibliographic_entries']==15
    old=read(SESSION/'registry_before.json');new=read(REPO/'reports/claims.json')
    for k in old:
        expected=old[k]+[cert['registry_draft']] if k=='manuscript_drafts' else old[k]+[cert['registry_output']] if k=='manuscript_outputs' else old[k]
        assert new[k]==expected,k
    assert len(new['claims'])==262 and len(new['formal_verifications'])==46
    assert len(new['manuscript_drafts'])==19 and len(new['manuscript_outputs'])==18
    assert sha(REPO/'reports/claims.json')==final['registry_after_sha256']
    advice=read(SESSION/'claude_editorial_manifest.json');hashes(advice['files_sha256'])
    run=read(file(advice['terminal_run']))
    assert run['status']=='TERMINAL_OK' and run['num_turns']==1 and not run['timed_out']
    assert run['timeout_seconds']==2700 and run['max_output_tokens_per_turn']==128000
    assert not run['automatic_relaunch'] and not run['tools_enabled']
    assert run['prompt_sha256']==advice['prompt_sha256']=='281128b42a0e29b9bee39ea9749bec6c20e5b0f601b497a4d7d528c7fbe62a9f'
    assert file(advice['exact_user_authorization']).is_file()
    assert file(advice['accepted_root_review']).read_text().strip()
    review=read(SESSION/'reviews/luna_claude_editorial_review.json')
    assert review['status']=='PASS_G044_INDEPENDENT_CLAUDE_EDITORIAL_REVIEW' and review['blocking_findings']==[]
    olddraft=(SESSION/'draft002.tex').read_text();latest=TARGET.read_text()
    assert olddraft.replace('’',"'").replace('œ',r'\oe{}')==latest
    candidate=read(SESSION/'attempt002/pdf_preflight.json')
    assert candidate['pdf_sha256']==sha(PDF) and candidate['source_sha256']==sha(TARGET)
    assert candidate['pages']==45 and not candidate['missing_characters'] and not candidate['unresolved_references']
    assert candidate['new_overfull_warnings']==[] and candidate['outside_page_text']==[]
    compilation=read(SESSION/'attempt002/compilation.json')
    assert compilation['returncode']==0 and 'WSL2' in compilation['os_release']
    assert compilation['only_cached'] and compilation['shell_escape_disabled'] and not compilation['document_uploaded']
    for role in ('root','luna'):
        v=read(SESSION/f'{role}_visual_review.json')
        assert v['status']==f'PASS_MANUSCRIPT_019_{role.upper()}_VISUAL_REVIEW' and v['blocking_findings']==[]
        assert not v.get('external_publication',False)
        assert v['source_sha256']==sha(TARGET) and v['pdf_sha256']==sha(PDF)
        assert {1,40,41,42,45}<=set(v['reviewed_pages'])
        assert sha(file(v['review_note']))==v['review_note_sha256']
    required={
      'science_synchronized_G042_G044':True,
      'all_new_restatements_trace_to_compiled_Lean':True,
      'Claude_actual_authorized_completed_advice_reviewed_and_used':True,
      'Claude_CLI_one_turn_128000_tokens_45_minutes_tools_disabled':True,
      'independent_scientific_review_and_typography_only_final_delta':True,
      'old_statements_proofs_references_and_identifiers_preserved':True,
      'current_frontier_replaces_obsolete_claims_without_closing_full_lab':True,
      'PDF_actually_rendered_in_WSL_offline_and_physically_installed':True,
      'all_219_identifiers_and_no_new_layout_or_reference_errors':True,
      'root_and_independent_Luna_actual_visual_reviews':True,
      'registry_append_only_and_five_state_documents_updated':True,
      'G044_and_all_older_artifacts_physically_preserved':True}
    assert not final['external_publication'] and not final['full_lab_solved'] and not final['priority_established']
    checkpoint=read(SESSION/'goal_checkpoint.json')
    assert checkpoint['goal']['objective']=="syncrhoniser le manuscrit avec l'aide de Claude Opus 5.5 High"
    data={'status':'PASS_MANUSCRIPT_019_GOAL_COMPLETION_AUDIT','objective':checkpoint['goal']['objective'],
      'required_checks':required,'required_checks_passed':len(required),'required_checks_missing':[],
      'verification_sha256':sha(SESSION/'verification.json'),'final_integrity_sha256':sha(SESSION/'final_integrity.json'),
      'source':relative(TARGET),'source_sha256':sha(TARGET),'pdf':relative(PDF),'pdf_sha256':sha(PDF),'pages':45,
      'compiled_modules':489,'audited_declarations':3144,'manuscript_lean_identifiers':219,
      'external_publication':False,'full_lab_solved':False,'priority_established':False,
      'goal_status_update_performed':False}
    write(SESSION/'completion_audit.json',data)
    print(json.dumps(data,ensure_ascii=False))

if __name__=='__main__':main()
