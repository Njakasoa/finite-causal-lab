"""Sequential frozen replay: hashes, exact rebuild, independent identities/mutations."""
from pathlib import Path
from hashlib import sha256
from tempfile import TemporaryDirectory
from time import monotonic
import argparse,json,signal,subprocess,sys
BASE=Path(__file__).resolve().parent
ROOT=BASE.parents[1]


def require(condition,message):
 if not condition:raise ValueError(message)


def main():
 signal.alarm(570);parser=argparse.ArgumentParser();parser.add_argument('--report','--output',dest='report',type=Path,default=BASE/'reproduction.json');parser.add_argument('--check-only',action='store_true');args=parser.parse_args();start=monotonic();commands=[];result={'status':'FAIL','commands':commands}
 try:
  manifest=json.loads((BASE/'manifest.json').read_text())
  for relative,digest in manifest['files'].items():require(sha256((ROOT/relative).read_bytes()).hexdigest()==digest,'manifest mismatch: '+relative)
  result['manifest_files']=len(manifest['files'])
  with TemporaryDirectory(prefix='fcl-cu38-') as temporary:
   temp=Path(temporary);certificate=BASE/'certificate.json.gz'
   def run(argv):
    began=monotonic();completed=subprocess.run(argv,cwd=ROOT,text=True,capture_output=True,timeout=560)
    commands.append({'argv':list(map(str,argv)),'returncode':completed.returncode,'elapsed_seconds':monotonic()-began,'stdout':completed.stdout,'stderr':completed.stderr})
    require(completed.returncode==0,'command failed: '+str(argv[2]));return completed
   if not args.check_only:
    rebuilt=temp/'certificate.json.gz';run([sys.executable,'-B',str(BASE/'build.py'),'--output',str(rebuilt),'--summary',str(temp/'build_summary.json')])
    require(rebuilt.read_bytes()==certificate.read_bytes(),'rebuilt certificate differs byte for byte');certificate=rebuilt;result['certificate_byte_identical']=True
   fresh=temp/'verification.json';run([sys.executable,'-B',str(BASE/'check.py'),'--certificate',str(certificate),'--output',str(fresh)])
   verification=json.loads(fresh.read_text());saved=json.loads((BASE/'verification.json').read_text())
   require({k:v for k,v in verification.items() if k!='elapsed_seconds'}=={k:v for k,v in saved.items() if k!='elapsed_seconds'},'independent verification changed')
   require(verification['status']=='PASS' and verification['mutations_rejected']==26,'complete independent verification')
   result.update(status='PASS',scope=verification['scope'],coefficient_count=verification['coefficient_count'],small_feasible_profiles=verification['small_feasible_profiles'],mutations_rejected=verification['mutations_rejected'],certificate_sha256=verification['certificate_sha256'])
 except Exception as error:
  result['error']=type(error).__name__+': '+str(error)
 result['elapsed_seconds']=monotonic()-start;args.report.parent.mkdir(parents=True,exist_ok=True);args.report.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
 print(json.dumps({k:v for k,v in result.items() if k!='commands'},indent=2),flush=True)
 if result['status']!='PASS':raise SystemExit(1)

if __name__=='__main__':main()
