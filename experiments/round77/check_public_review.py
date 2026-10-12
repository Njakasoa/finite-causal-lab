"""Offline scoped audit of both terminal public Claude77 consultations."""
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256
import argparse
import json
import time
from experiments.round76_classical.check import Q2

ROOT=Path(__file__).resolve().parents[2]
EXPECTED={
 'pencil':('676e60bc6f14c60a26b1867bb732db64ede6bbe5dc116c20df0c1aae4244d847',
           '23082a6dd1529466c72385286245b122a374c52b1f5ba381b87c70dad510c78d'),
 'quadric':('2261b54e7ecdf35d76e46ad57e870e96c5b9d08c8d42a81ac521cd27d9cfdf4c',
            '357b0c57a32cd9d144e12e36624aee4b987c4a40344e9f373d0c29774f225519')}


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--output',type=Path,required=True)
    args=ap.parse_args();start=time.monotonic();runs=[]
    for task,(prompt_hash,result_hash) in EXPECTED.items():
        folder=ROOT/('experiments/round77_claude_'+task)
        prompt=(folder/'prompt_prepared.md').read_bytes()
        raw=(folder/'result.json').read_bytes()
        result=json.loads(raw)
        run=json.loads((folder/'run.json').read_text())
        command=json.loads((folder/'command.json').read_text())
        assert sha256(prompt).hexdigest()==command['prompt_sha256']==prompt_hash
        assert sha256(raw).hexdigest()==run['result_sha256']==result_hash
        assert run['status']=='TERMINAL' and run['returncode']==0 and not run['timed_out']
        assert run['launched_once'] and run['timeout_seconds']==command['timeout_seconds']==3600
        assert command['cwd']=='/tmp' and command['tools_enabled'] is False
        assert command['transmitted_documents']==[str((folder/'prompt_prepared.md').relative_to(ROOT))]
        assert result['subtype']=='success' and not result['is_error']
        assert result['stop_reason']=='end_turn' and not result['permission_denials']
        assert set(result['modelUsage'])=={'claude-opus-5-5'}
        assert command['argv'][command['argv'].index('--effort')+1]=='high'
        runs.append({'task':task,'status':'TERMINAL_SUCCESS','prompt_sha256':prompt_hash,
                     'result_sha256':result_hash,'timeout_seconds':3600,
                     'claude_elapsed_seconds':run['elapsed_seconds']})
    # Correct Claude's factor2 in the first-order Taylor term. At x=sqrt2,
    # q=x^2-2, w=grad q=2sqrt2: q(x+eps*w)=8eps+8eps^2.
    x=Q2(0,1);w=2*x;eps=F(1,7)
    assert w*w==8
    value=(x+eps*w)*(x+eps*w)-2
    assert value==8*eps+8*eps*eps
    assert value!=16*eps+8*eps*eps
    # The corrected sign argument remains valid in both directions.
    assert (x-eps*w)*(x-eps*w)-2 == -8*eps+8*eps*eps
    document={'status':'PASS_SCOPED_PUBLIC_REVIEW_AUDIT','runs':runs,
       'retained':['Common interior kernel and rational positive quotient',
                   'Flatness criterion, strict convexity otherwise, degree<=2rankD-2',
                   'Finite endpoint energy versus possibly different limiting vector',
                   'A single rational quadric with rational mixed linear constraints admits a common real field of degree<=2; any symmetric Hessian'],
       'corrected_error':'quadric: with w=gradient f, first Taylor term is +-eps*||w||^2, not +-2eps*||w||^2; sign proof survives',
       'not_imported':['Unneeded pencil singleton regularity lemma',
                       'External references not read by Claude',
                       'Algorithmic complexity or generic optimality assertions',
                       'Automatic application to lab constraints or multiple quadrics'],
       'exact_example_checks':'experiments/round77_classical/verification.json',
       'general_theorems_status':'ANALYTIC_PROOF_SEPARATE',
       'private_prompt74_transmitted':False,'novelty_established':False,
       'compiled_formalization':False,'major_breakthrough_established':False,
       'elapsed_seconds':time.monotonic()-start}
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(document,indent=2)+'\n')
    print(json.dumps(document,indent=2))


if __name__=='__main__':main()
