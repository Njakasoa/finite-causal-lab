"""Replay exact root62 checks into temporary files, preserving archived results."""
from pathlib import Path
from hashlib import sha256
import argparse,json,signal,subprocess,sys,tempfile,time
ROOT=Path(__file__).resolve().parents[2]
FOLDER=ROOT/'experiments/round62_search'


def stable(doc):
    return {k:v for k,v in doc.items() if k!='elapsed_seconds'}


def main():
    signal.alarm(540);start=time.monotonic()
    parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,default=ROOT/'experiments/round62/root_verification.json');args=parser.parse_args()
    jobs=[('check_finite','finite_verification.json',[]),
          ('eliminate_soft_mass','soft_facets.json',[]),
          ('audit_facets','facet_verification.json',[]),
          ('audit_facets','facet_corrected_verification.json',['--corrected'])]
    hashes={str(p.relative_to(ROOT)):sha256(p.read_bytes()).hexdigest() for p in FOLDER.iterdir() if p.is_file()}
    results=[]
    with tempfile.TemporaryDirectory(prefix='finite-causal-round62-root-') as folder:
        for module,saved,extra in jobs:
            destination=Path(folder)/saved
            proc=subprocess.run([sys.executable,'-B','-m','experiments.round62_search.'+module,*extra,'--output',str(destination)],cwd=ROOT,check=True,capture_output=True,text=True,timeout=120)
            report=json.loads(destination.read_text());expected=json.loads((FOLDER/saved).read_text())
            assert stable(report)==stable(expected),(module,saved)
            results.append({'module':module,'saved':saved,'status':report['status']})
    assert results[0]['status']=='PASS_EXACT_FINITE_ONLY'
    assert results[1]['status']=='PASS_EXACT_SYMBOLIC_PHI_ELIMINATION'
    assert results[2]['status']=='MISMATCH' # Deliberately replay the preserved erroneous domain.
    assert results[3]['status']=='PASS_FINITE_FACET_COMPARISON'
    for name,digest in hashes.items():assert sha256((ROOT/name).read_bytes()).hexdigest()==digest,name
    output={'status':'PASS_ROOT62_REPLAY','exact_finite_profiles':120,'exact_finite_cards':480,
            'margin_infeasible':450,'stationary_exclusions':30,'symbolic_soft_facets':28,
            'preserved_error_replayed':True,'uniform_energetic_exclusion':False,
            'replays':results,'sha256':hashes,'elapsed_seconds':time.monotonic()-start}
    args.output.write_text(json.dumps(output,indent=2)+'\n')
    print(json.dumps({k:v for k,v in output.items() if k not in ('sha256','replays')}))

if __name__=='__main__':main()
