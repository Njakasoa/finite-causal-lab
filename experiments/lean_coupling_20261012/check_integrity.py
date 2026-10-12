#!/usr/bin/env python3
"""Verify conservation of the pre-session work and final compiled source fingerprints."""
from pathlib import Path
import hashlib,json,subprocess
ROOT=Path(__file__).resolve().parents[2]
SESSION=Path(__file__).resolve().parent
ALLOWED={'README.md','STATE.md','RESEARCH_QUESTION.md','manuscripts/degree_six/README.md','formal/degree_six/README.md','reports/claims.json'}
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()

def main():
 baseline=json.loads((SESSION/'baseline_sha256.json').read_text());changed=[]
 for name,expected in baseline['files'].items():
  p=ROOT/name;assert p.is_file(),name
  if sha(p)!=expected:changed.append(name)
 assert set(changed)==ALLOWED,changed
 old=json.loads(subprocess.check_output(['git','show',baseline['head']+':reports/claims.json'],cwd=ROOT))
 new=json.loads((ROOT/'reports/claims.json').read_text())
 for key,value in old.items():
  if key=='formal_verifications':assert new[key][:len(value)]==value
  else:assert new[key]==value,key
 assert len(new['formal_verifications'])==len(old['formal_verifications'])+1
 assert new['formal_verifications'][-1]['id']=='LEAN-D6-COUPLING-20261012'
 latest=sorted(SESSION.glob('validation_[0-9][0-9][0-9]/verification.json'))[-1]
 validation=json.loads(latest.read_text())
 assert validation['status']=='PASS_LEAN_D6_COUPLING_FEASIBILITY_AND_FIXED_PROFILE_OPTIMALITY'
 for name,h in validation['source_sha256'].items():assert sha(ROOT/name)==h,name
 assert new['formal_verifications'][-1]['verification_sha256']==sha(latest)
 # Inventory all additions in this local milestone, before or after its commit.
 additions=set(subprocess.check_output(['git','ls-files','-z'],cwd=ROOT).decode().split('\0'))
 additions.update(subprocess.check_output(['git','ls-files','--others','--exclude-standard','-z'],cwd=ROOT).decode().split('\0'))
 additions-=set(baseline['files']);additions.discard('')
 this=str((SESSION/'final_integrity.json').relative_to(ROOT));additions.discard(this)
 assert all(n.startswith(('experiments/lean_coupling_20261012/','formal/degree_six/DegreeSix/Coupling')) for n in additions)
 report={'status':'PASS_PRESERVATION_AND_COMPILED_SOURCE_HASHES','baseline_head':baseline['head'],'baseline_files':len(baseline['files']),'unchanged_baseline_files':len(baseline['files'])-len(changed),'missing_baseline_files':[],'allowed_modified_files':sorted(changed),'all_previous_registry_entries_preserved':True,'old_registry_counts':{k:len(v) for k,v in old.items() if isinstance(v,list)},'previous_scientific_lean_sources_preserved':True,'validation':str(latest.relative_to(ROOT)),'validation_sha256':sha(latest),'compiled_source_sha256_match':True,'historical_manuscript_sha256':{n:sha(ROOT/n) for n in ['manuscripts/degree_six/main.tex','manuscripts/degree_six/main.pdf']},'new_file_count_excluding_this_report':len(additions),'new_file_sha256':{n:sha(ROOT/n) for n in sorted(additions)},'modified_file_sha256':{n:sha(ROOT/n) for n in sorted(changed)},'inventory_exclusions':['this report itself','Git-ignored toolchain, dependencies and build products'],'push':False,'external_publication':False,'new_research_license':False}
 (SESSION/'final_integrity.json').write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n')
 print(json.dumps({k:report[k] for k in ['status','baseline_files','unchanged_baseline_files','new_file_count_excluding_this_report']},ensure_ascii=False))

if __name__=='__main__':main()
