"""One-process exact reproduction; discovery logs are hashed, not rerun."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory
import hashlib,importlib.util,json,signal,sys,time
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent;sys.path.insert(0,str(ROOT))

def module(name,file):
 spec=importlib.util.spec_from_file_location(name,file);obj=importlib.util.module_from_spec(spec);spec.loader.exec_module(obj);return obj

def main():
 start=time.monotonic();manifest=json.loads((HERE/'manifest.json').read_text())
 for section in('files','dependencies'):
  for item in manifest[section]:
   path=ROOT/item['path'];raw=path.read_bytes();assert len(raw)==item['bytes']and hashlib.sha256(raw).hexdigest()==item['sha256'],item['path']
 builder=module('round25_builder',HERE/'build_certificates.py');verifier=module('round25_verifier',HERE/'verify_certificates.py');selector=module('round25_selector',HERE/'select.py');audit=module('round25_audit',HERE/'audit_corruptions.py')
 with TemporaryDirectory(prefix='round25-balanced-',dir='/tmp')as tmp:
  tmp=Path(tmp)
  with redirect_stdout(StringIO()):builder.main(tmp/'certificates.json')
  assert (tmp/'certificates.json').read_bytes()==(HERE/'certificates.json').read_bytes()
  argv=sys.argv[:]
  try:
   sys.argv=['select.py',str(tmp/'selection.json')]
   with redirect_stdout(StringIO()):selector.main()
  finally:sys.argv=argv
  assert(tmp/'selection.json').read_bytes()==(HERE/'selection.json').read_bytes()
 result=verifier.check(json.loads((HERE/'certificates.json').read_text()));capture=StringIO()
 with redirect_stdout(capture):audit.main()
 negative=json.loads(capture.getvalue());assert len(negative['checks'])==14 and all(x['rejected']for x in negative['checks'])
 print(json.dumps(dict(status='PASS',verified_files=len(manifest['files']),verified_dependencies=len(manifest['dependencies']),regenerated=['certificates.json','selection.json'],direct_closures=[x['archive_index']for x in result['closures']],mirror_closures=result['mirror_closures'],strict_global_exclusions=len(result['strict_global_exclusions']),negative_checks=len(negative['checks']),global_minima=result['global_minima'],seconds=time.monotonic()-start),sort_keys=True,indent=2))
if __name__=='__main__':signal.alarm(470);main()
