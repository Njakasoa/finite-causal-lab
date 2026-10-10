"""Reproduce exact artifacts; discovery archives are checked, not regenerated."""
from pathlib import Path
import hashlib,json,signal,subprocess,sys,tempfile,time
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1]


def main():
    start=time.monotonic();records=[]
    with tempfile.TemporaryDirectory(prefix='exact-reproduction-',dir=HERE) as td:
        temporary=Path(td)
        jobs=[('review_quartic.py','quartic_review.json',[]),('optimal_rank.py','optimal_rank.json',[HERE/'quartic_review.json']),('verify_balanced.py','balanced_verification.json',[HERE/'balanced_transfer.json',HERE/'balanced_refinement.json'])]
        for script,name,args in jobs:
            out=temporary/name;cmd=[sys.executable,'-B',str(HERE/script),*map(str,args),str(out)];tick=time.monotonic()
            p=subprocess.run(cmd,cwd=ROOT,timeout=480,capture_output=True,text=True)
            assert p.returncode==0,(script,p.stdout,p.stderr)
            assert out.read_bytes()==(HERE/name).read_bytes(),name
            records.append(dict(command=cmd[:-1]+[name],artifact=name,sha256=hashlib.sha256(out.read_bytes()).hexdigest(),seconds=time.monotonic()-tick,status='PASS'))
    print(json.dumps(dict(status='PASS',records=records,total_seconds=time.monotonic()-start,scope='exact certificates and independent balanced closures; numerical discovery archives retained'),indent=2,sort_keys=True))
if __name__=='__main__':signal.alarm(480);main()
