"""Sequential exact reproduction of the reduced profile certificate."""
from pathlib import Path
import hashlib,json,signal,subprocess,sys,tempfile,time
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1]

def main():
 start=time.monotonic();records=[]
 with tempfile.TemporaryDirectory(prefix='reproduce-',dir=HERE) as td:
  temporary=Path(td)
  jobs=[('build.py','certificate.json',[]),('build_rational.py','rational_bounds.json',[]),('verify.py','verification.json',[str(HERE/'certificate.json'),'--rational',str(HERE/'rational_bounds.json'),'--output']),('audit.py','audit.json',[])]
  for script,name,args in jobs:
   output=temporary/name;cmd=[sys.executable,'-B',str(HERE/script),*args,str(output)];tick=time.monotonic();p=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True,timeout=480)
   assert p.returncode==0,(script,p.stdout,p.stderr)
   assert output.read_bytes()==(HERE/name).read_bytes(),name
   records.append(dict(artifact=name,status='PASS',sha256=hashlib.sha256(output.read_bytes()).hexdigest(),seconds=time.monotonic()-tick))
 print(json.dumps(dict(status='PASS',records=records,total_seconds=time.monotonic()-start,process_limit=1,experiment_timeout_seconds=480),indent=2,sort_keys=True))
if __name__=='__main__':signal.alarm(480);main()
