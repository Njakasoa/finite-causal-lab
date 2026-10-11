"""Recheck targeted source provenance and the lab's finite transfer guards."""
from pathlib import Path
from hashlib import sha256
import json,signal,subprocess,sys,tempfile,time
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
PUBLIC=ROOT/'experiments/round73_sources/openai-math'

def frozen():
    data=json.loads((HERE/'manifest.json').read_text())
    assert data['status']=='FROZEN_TARGETED_SOURCE_AUDIT_NO_GLOBAL_THEOREM_IMPORT'
    for name,digest in data['sha256'].items():assert sha256((ROOT/name).read_bytes()).hexdigest()==digest,name
    return data['sha256']

def main():
    signal.alarm(540);start=time.monotonic();before=frozen()
    sources=json.loads((ROOT/'experiments/round73_sources/source_manifest.json').read_text())
    commit=subprocess.check_output(['git','-C',str(PUBLIC),'rev-parse','HEAD'],text=True).strip()
    assert commit==sources['commit']=='fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb'
    for name,digest in sources['sha256'].items():assert sha256((PUBLIC/name).read_bytes()).hexdigest()==digest,name
    # Local-context hashes in the memory review refer to the recorded J72 snapshot.
    memory=json.loads((ROOT/'experiments/round73_memory/source_hashes.json').read_text())
    base=json.loads((HERE/'baseline.json').read_text())['base_commit']
    for row in memory['sources']:
        if row['path'] in ('README.md','STATE.md','RESEARCH_QUESTION.md'):
            content=subprocess.check_output(['git','show',base+':'+row['path']],cwd=ROOT)
        else:content=(ROOT/row['path']).read_bytes()
        assert sha256(content).hexdigest()==row['sha256'],row['path']
    transport=json.loads((ROOT/'experiments/round73_transport/source_hashes.json').read_text())
    for row in transport['files']:assert sha256((PUBLIC/row['path']).read_bytes()).hexdigest()==row['sha256'],row['path']
    for row in json.loads((HERE/'root_sources.json').read_text())['sources']:
        assert sha256((PUBLIC/row['path']).read_bytes()).hexdigest()==row['sha256'],row['path']
    with tempfile.TemporaryDirectory(prefix='finite-causal-round73-') as folder:
        output=Path(folder)/'guards.json'
        subprocess.run([sys.executable,'-B','-m','experiments.round73.check_transfer_guards','--output',str(output)],
                       cwd=ROOT,check=True,capture_output=True,text=True,timeout=60)
        guards=json.loads(output.read_text());assert guards==json.loads((HERE/'transfer_guards.json').read_text())
    claude=ROOT/'experiments/round73_claude'
    review=json.loads((claude/'final_review.json').read_text())
    provenance=json.loads((claude/'public_provenance.json').read_text())
    prompt_digest=sha256((claude/'prompt_prepared.md').read_bytes()).hexdigest()
    assert prompt_digest==review['prompt_sha256']==provenance['prompt_sha256']
    for row in provenance['sources']:
        assert sha256((PUBLIC/row['public_path']).read_bytes()).hexdigest()==row['sha256']
    for folder,returncode,cap in ((claude,1,16000),(claude/'retry_128k',0,128000)):
        run=json.loads((folder/'run.json').read_text());command=json.loads((folder/'command.json').read_text())
        assert run['status']=='TERMINAL' and run['returncode']==returncode and run['timed_out'] is False
        assert run['timeout_seconds']==command['timeout_seconds']==3600
        assert command['max_output_tokens']==cap and command['prompt_sha256']==prompt_digest
        assert command['tools_enabled'] is False and command['cwd']=='/tmp'
        assert sha256((folder/'result.json').read_bytes()).hexdigest()==run['result_sha256']
        argv=command['argv'];assert argv[argv.index('--model')+1]=='claude-opus-5-5'
        assert argv[argv.index('--effort')+1]=='high' and argv[argv.index('--tools')+1]==''
    raw=json.loads((claude/'retry_128k/result.json').read_text())
    assert raw['is_error'] is False and raw['terminal_reason']=='completed' and raw['result']
    assert raw['modelUsage']['claude-opus-5-5']['canonicalModel']=='claude-opus-5-5'
    assert review['terminal'] is True and review['sole_retry']['returncode']==0
    assert review['first_attempt_failed_without_review'] is True
    assert review['scientific_result_imported_as_proof'] is False
    assert review['private_lab_content_transmitted'] is False
    assert frozen()==before
    out={'status':'PASS','public_commit':commit,'luna_agents':2,'luna_setting':'Luna Max',
         'materialized_public_files_verified':len(sources['sha256']),
         'memory_read_source_hashes_verified':len(memory['sources']),
         'transport_read_source_hashes_verified':len(transport['files']),
         'finite_transfer_guards_replayed':3,'imported_global_theorems':0,'lean_compiled':False,
         'claude_review_status':review['status'],'claude_model':'claude-opus-5-5','claude_effort':'high',
         'claude_timeout_seconds':3600,'claude_public_content_only':True,
         'remaining_mixed_labels':30,'remaining_outside_alignment_mixed_labels':26,
         'universal_alignment_proved':False,'major_breakthrough_established':False,
         'sha256':before,'elapsed_seconds':time.monotonic()-start}
    print(json.dumps(out,indent=2,sort_keys=True))
if __name__=='__main__':main()
