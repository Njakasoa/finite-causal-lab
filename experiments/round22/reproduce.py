"""Bounded exact reproduction of BR, FA compression and MF closure."""
from copy import deepcopy
from hashlib import sha256
from pathlib import Path
import argparse,json,signal,subprocess,sys,tempfile,time
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))


def inventory():
 paths=[]
 for name in ('round22','round22_claude','round22_minimal'):
  paths.extend(p for p in (ROOT/'experiments'/name).iterdir() if p.is_file() and p.name!='reproduction.json')
 paths.extend(ROOT/p for p in ('proofs/block_profile_reduction.md','proofs/fixed_horizon_algebraicity.md','proofs/minimal_profile_face.md','certificates/block_balancing.py','certificates/category_compression.py','tests/test_block_compression.py','literature/round22.md'))
 return {str(p.relative_to(ROOT)):sha256(p.read_bytes()).hexdigest() for p in sorted(paths)}


def run(report=None):
 start=time.monotonic();before=inventory()
 if report is None:
  assert before==json.loads((ROOT/'experiments/round22/reproduction.json').read_text())['sha256'],'provenance changed'
 manifest=json.loads((ROOT/'experiments/round22_minimal/manifest.json').read_text())
 for entry in manifest['files']:
  assert sha256((ROOT/entry['path']).read_bytes()).hexdigest()==entry['sha256'],entry['path']
 meta=json.loads((ROOT/'experiments/round22_claude/metadata.json').read_text())
 for path,digest in meta['sha256'].items():assert sha256((ROOT/'experiments/round22_claude'/path).read_bytes()).hexdigest()==digest
 from certificates.block_balancing import verify as balance
 from certificates.category_compression import verify as compress
 from experiments.round22_minimal.verify_closure import check
 with tempfile.TemporaryDirectory(prefix='finite-causal-round22-') as tmp:
  for generator,archive,extra in [('experiments/round22/build_balancing.py','experiments/round22/balancing.json',[]),('experiments/round22/build_compression.py','experiments/round22/compression.json',[]),('experiments/round22_minimal/close_circuits.py','experiments/round22_minimal/closure_exact.json',['experiments/round22_minimal/proper_extended.jsonl'])]:
   p=Path(tmp)/Path(archive).name
   subprocess.run([sys.executable,'-B',generator,*extra,str(p)],cwd=ROOT,capture_output=True,check=True,timeout=580)
   assert p.read_bytes()==(ROOT/archive).read_bytes(),'certificate bytes changed: '+archive
  b=balance(json.loads((Path(tmp)/'balancing.json').read_text()))
  c=compress(json.loads((Path(tmp)/'compression.json').read_text()))
  cert=json.loads((Path(tmp)/'closure_exact.json').read_text())['certificates'][0];mf=check(cert)
  rejected=[]
  for field in ('energy','potential','variance_dual','global_dual','factor','missing_orbit','profile','face'):
   bad=deepcopy(cert)
   if field=='energy':bad['energy']='999'
   elif field in ('potential','variance_dual','global_dual'):bad[field][0]='999'
   elif field=='factor':bad['circuits'][0]['scale']='999'
   elif field=='missing_orbit':bad['instance']['orbits'].pop()
   elif field=='profile':bad['instance']['delta'][0]='999'
   elif field=='face':bad['face_ids'].pop()
   try:check(bad)
   except (AssertionError,ValueError,IndexError):rejected.append(field)
  assert len(rejected)==8,'mutation survived'
 assert inventory()==before,'files changed during check'
 result=dict(status='PASS',balancing=b,compression=c,closure=mf,closure_mutations_rejected=rejected,certificates_regenerated=3,all_certificate_bytes_identical=True,sha256=before,max_simultaneous_computations=1,process_limit_seconds=590,elapsed_seconds=time.monotonic()-start)
 if report:
  with report.open('x') as f:f.write(json.dumps(result,sort_keys=True,indent=2)+'\n')
 return result

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--report',type=Path);args=p.parse_args();signal.alarm(590)
 print(json.dumps(run(args.report),sort_keys=True,indent=2))
