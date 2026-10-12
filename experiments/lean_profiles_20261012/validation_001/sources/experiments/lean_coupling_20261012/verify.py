#!/usr/bin/env python3
"""Offline replay of the entire algebraic and fixed-profile coupling proof chain."""
from pathlib import Path
from fractions import Fraction as Q
from itertools import product
import hashlib,importlib.util,json,os,re,subprocess,time
SESSION=Path(__file__).resolve().parent
REPO=SESSION.parents[1]
ROOT=REPO/'formal/degree_six'
spec=importlib.util.spec_from_file_location('frozen_algebra_replay',ROOT/'verify.py')
algebra=importlib.util.module_from_spec(spec);spec.loader.exec_module(algebra)
NEW=['DegreeSix.CouplingModel','DegreeSix.CouplingData','DegreeSix.CouplingSigns','DegreeSix.CouplingLift','DegreeSix.CouplingStationarity','DegreeSix.CouplingDual','DegreeSix.CouplingMain','DegreeSix.CouplingAudit']
MODULES=algebra.MODULES+NEW
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()

def main():
 ids=[int(p.name.split('_')[1]) for p in SESSION.glob('validation_[0-9][0-9][0-9]')]
 folder=SESSION/f'validation_{max(ids,default=0)+1:03d}';folder.mkdir()
 start=time.monotonic()
 inputs=list((ROOT/'DegreeSix').glob('*.lean'))+[ROOT/'DegreeSix.lean',ROOT/'lakefile.toml',ROOT/'lake-manifest.json',ROOT/'lean-toolchain']+list(ROOT.glob('*.py'))+list(SESSION.glob('*.py'))+[SESSION/'stationarity_coefficients.json']
 before={str(p.relative_to(REPO)):sha(p) for p in inputs}
 for p in inputs:
  dest=folder/'sources'/p.relative_to(REPO);dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(p.read_bytes())
 for p in (ROOT/'DegreeSix').glob('*.lean'):
  s=p.read_text();assert 'set_option autoImplicit false' in s
  clean=re.sub(r'/-.*?-/|--[^\n]*','',s,flags=re.S)
  assert not re.search(r'\b(sorry|admit|axiom|native_decide|unsafe)\b',clean),p
 env=os.environ.copy();env['PATH']=str(ROOT/'.tools/lean-4.34.1-linux/bin')+':'+env['PATH'];env['LEAN_NUM_THREADS']='2'
 version=subprocess.check_output(['lean','--version'],cwd=ROOT,env=env,text=True).strip();assert 'version 4.34.1,' in version
 deps={}
 for package in json.loads((ROOT/'lake-manifest.json').read_text())['packages']:
  commit=subprocess.check_output(['git','-C',str(ROOT/'.lake/packages'/package['name']),'rev-parse','HEAD'],text=True).strip();assert commit==package['rev'];deps[package['name']]=commit
 assert deps['mathlib']=='d13f23b723b8a846827a245b89c10fc7d3f11612'
 generation={}
 for p in [ROOT/'generate_certificates.py']+[SESSION/f'generate_{name}.py' for name in ['data','signs','stationarity','dual','audit']]:
  generation[p.name]=algebra.run(['python3','-B',str(p),'--check'],env,folder,p.stem+'_check')
 transcription=algebra.check_transcription()
 # The generator comparison above checks every rational orbit mass/normalizer/category entry.
 # These cardinalities are explanatory finite counts, not premises of the Lean proof.
 pops=[[3,3,9,1],[3,3,9,1],[4,2,8,2]]
 assert all(sum(row)==16 for row in pops)
 independent=REPO/'experiments/round52_candidate_review/independent.py'
 import sys
 sys.path.insert(0,str(independent.parent))
 from independent import orbits,counts
 active=set()
 for l,kind,ix,mass in orbits():
  cnt=counts(l,kind,ix);aa=[c for c,n in enumerate(cnt[:4]) for _ in range(n)];sc=next(c for c,n in enumerate(cnt[4:]) if n)
  active.add((l-1,aa[0],aa[1],sc));active.add((l-1,aa[1],aa[0],sc))
 allowed=[(l,i,j,k) for l,i,j,k in product(range(2),range(4),range(4),range(4)) if i//2+j//2+k//2==l+1]
 assert active<=set(allowed)
 count=lambda rows:sum(pops[0][i]*pops[1][j]*pops[2][k] for l,i,j,k in rows)
 assert len(active)==25 and count(active)==2136 and len(allowed)==48 and count(allowed)==2880
 builds={}
 for module in MODULES:
  p=ROOT/(module.replace('.','/')+'.lean');output=ROOT/'.lake/build/lib/lean'/(module.replace('.','/')+'.olean');output.parent.mkdir(parents=True,exist_ok=True)
  name=module.replace('.','_')
  builds[module]=algebra.run(['lake','env','lean','-j2','-T4000000','-o',str(output),str(p)],env,folder,name)
  builds[module]['olean_sha256']=sha(output)
  log=(folder/(name+'.log')).read_text();assert 'warning:' not in log and 'error:' not in log
  print(f'PASS {module}: {builds[module]["elapsed_seconds"]:.3f}s',flush=True)
 audited={}
 for name in ['DegreeSix_Audit','DegreeSix_CouplingAudit']:
  entries=re.findall(r"'([^']+)' depends on axioms: \[([^\]]*)\]",(folder/(name+'.log')).read_text());assert entries
  source=ROOT/'DegreeSix'/('Audit.lean' if name=='DegreeSix_Audit' else 'CouplingAudit.lean')
  expected=set(re.findall(r'#print axioms (\S+)',source.read_text()))
  assert {n for n,a in entries}==expected
  for n,a in entries:
   axioms=set(v.strip() for v in a.split(',') if v.strip());assert axioms<=algebra.ALLOWED_AXIOMS,(n,axioms);audited[n]=sorted(axioms)
 assert all(sha(REPO/p)==h for p,h in before.items())
 baseline=json.loads((SESSION/'baseline_sha256.json').read_text())
 preserved_sources=[p for p in baseline['files'] if p.startswith('formal/degree_six/') and p!='formal/degree_six/README.md']
 assert all(sha(REPO/p)==baseline['files'][p] for p in preserved_sources)
 report={'status':'PASS_LEAN_D6_COUPLING_FEASIBILITY_AND_FIXED_PROFILE_OPTIMALITY','lean':version,'dependencies':deps,'source_sha256':before,'source_preservation':True,'previous_formal_inputs_preserved':True,'historical_algebra_transcription':transcription,'orbit_transcription':{'orbit_masses':14,'positive_ordered_category_cells':25,'allowed_ordered_category_cells':48,'labeled_vertices':48,'labeled_layer_margins':96,'allowed_labeled_cells':2880,'positive_labeled_cells':2136,'old_independent_source_sha256':sha(independent)},'generation':generation,'builds':builds,'audited_declarations':len(audited),'new_audited_declarations':sum(n.startswith('DegreeSix.Coupling.') for n in audited),'axiom_audit':audited,'allowed_logical_axioms':sorted(algebra.ALLOWED_AXIOMS),'source_snapshots':'sources/','maximum_simultaneous_lean_processes':1,'lean_threads':2,'per_command_timeout_seconds':540,'elapsed_seconds':time.monotonic()-start,'scope':'Feasibility and complete labeled optimum for the fixed D6 charge profile; extended energies include singular competitors','symmetry_required_for_competitors':False,'invertibility_required_for_competitors':False,'profile_balancing_formalized':False,'integer_realization_formalized':False,'asymptotic_bridge_formalized':False,'novelty_established':False,'external_publication':False}
 (folder/'verification.json').write_text(json.dumps(report,indent=2)+'\n')
 print(json.dumps({k:report[k] for k in ['status','audited_declarations','new_audited_declarations','elapsed_seconds']}),flush=True)

if __name__=='__main__':main()
