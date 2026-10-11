"""Replay the prescribed exact IG diagnostic; no inference from bounded search."""
from pathlib import Path
import argparse,json,signal,time
from p11_probe import probe,encode
HERE=Path(__file__).resolve().parent

def main():
 signal.alarm(60);start=time.monotonic();p=argparse.ArgumentParser();p.add_argument('--output',type=Path,default=HERE/'profiles_verification.json');args=p.parse_args()
 saved=json.loads((HERE/'p11_probe.json').read_text());actual=encode(probe(saved['profile']))
 assert actual=={k:v for k,v in saved.items() if k!='elapsed_seconds'}
 assert len(actual['roots'])==1;root=actual['roots'][0]
 assert not root['passes_necessary_checks'] and root['checks']['X_minus_U_positive']==-1
 assert sum(r['sign']==-1 for r in root['masses'])==2
 result=dict(status='PASS',profile=actual['profile'],realized_IG_class=actual['IG_class'],critical_roots=1,inadmissible_roots=1,negative_masses=2,scope='Exact prescribed profile diagnostic only; no global energy or bounded-search completeness claim.',elapsed_seconds=time.monotonic()-start)
 args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n');print(json.dumps(result,sort_keys=True))
if __name__=='__main__':main()
