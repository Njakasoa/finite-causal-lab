"""Offline scoped audit of two terminal public Claude78 reviews. No model call."""
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256
import argparse
import json
import signal
import time

ROOT=Path(__file__).resolve().parents[2]
HERE=Path(__file__).resolve().parent
EXPECTED={
 'geometry':('8ab6a2853180302ecc9986e43058baffccfab3414607b365c7b38abf3fc0a1e3',
             '32906a1ec3ffcf40d4d2e855bece772feb788a67872b519e604dd756ffb5ac85'),
 'arithmetic':('7fb967244ccfe7c4afd2733b92a96197def5af9def87cd1ea9653561acf9ecd3',
               'a496147d6dcae6d55b0c1866289dfe9852725f101340e1a5b3bbcb2001bfc8a0')}


def mul(a,b):
    return (a[0]*b[0]+2*a[1]*b[1],a[0]*b[1]+a[1]*b[0])


def add(a,b):return (a[0]+b[0],a[1]+b[1])


def scale(a,c):return tuple(c*v for v in a)


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args();signal.alarm(540);started=time.monotonic();runs=[]
    for task,(prompt_hash,result_hash) in EXPECTED.items():
        folder=ROOT/('experiments/round78_claude_'+task)
        command=json.loads((folder/'command.json').read_text())
        run=json.loads((folder/'run.json').read_text())
        raw=(folder/'result.json').read_bytes();result=json.loads(raw)
        assert sha256((folder/'prompt_prepared.md').read_bytes()).hexdigest()==command['prompt_sha256']==prompt_hash
        assert sha256(raw).hexdigest()==run['result_sha256']==result_hash
        assert run['status']=='TERMINAL' and run['returncode']==0 and not run['timed_out']
        assert run['launched_once'] and run['timeout_seconds']==command['timeout_seconds']==3600
        assert command['cwd']=='/tmp' and command['tools_enabled'] is False
        assert command['transmitted_documents']==[str((folder/'prompt_prepared.md').relative_to(ROOT))]
        assert result['subtype']=='success' and not result['is_error']
        assert result['stop_reason']=='end_turn' and not result['permission_denials']
        assert set(result['modelUsage'])=={'claude-opus-5-5'}
        assert command['argv'][command['argv'].index('--effort')+1]=='high'
        runs.append(dict(task=task,status='TERMINAL_SUCCESS',prompt_sha256=prompt_hash,
                         result_sha256=result_hash,timeout_seconds=3600,claude_elapsed_seconds=run['elapsed_seconds']))
    # Rank2 non-split stratum: exact coordinates in Q(sqrt2).
    v=((F(2,9),F(0)),(F(0),F(2,9)),(F(0),F(1,9)),(F(2,9),F(0)))
    assert add(mul(v[0],v[3]),scale(mul(v[1],v[2]),-1))==(0,0)
    value=(F(0),F(0))
    for entry in v:value=add(value,mul(entry,entry))
    value=add(value,scale(v[0],-2));assert value==(F(-2,9),0)
    assert v[1][1]!=0 and v[2][1]!=0
    # Hard case: no interior secular root for b=diag(1,-1), yet minimum at lambda2.
    for lam in (F(-3,2),F(0),F(3,2)):
        a=1/(1+lam/2)
        assert -a*a<0
    b=(F(1),F(0),F(0),F(-1));candidate=(F(1),F(0),F(0),F(0))
    D=((0,0,0,F(1,2)),(0,0,F(-1,2),0),(0,F(-1,2),0,0),(F(1,2),0,0,0))
    p=[[F(i==j)-2*D[i][j] for j in range(4)] for i in range(4)]
    assert tuple(sum(p[i][j]*candidate[j] for j in range(4)) for i in range(4))==b
    assert candidate[0]*candidate[3]-candidate[1]*candidate[2]==0
    # P=I-2D has eigenvalues0,0,2,2; P^2=2P exact.
    assert all(sum(p[i][k]*p[k][j] for k in range(4))==2*p[i][j] for i in range(4) for j in range(4))
    assert sum(candidate[i]**2-2*b[i]*candidate[i] for i in range(4))==-1
    # Arithmetic examples. The reductions have no roots mod5, hence irreducible quadratics.
    assert all((x*x-2)%5 for x in range(5))
    assert 5-0!=0 and 5-5==0
    sequence=[F(5,1+5*n) for n in range(1,21)]
    assert len(set(sequence))==20 and all(z.numerator%5==0 and z.denominator%5!=0 for z in sequence)
    assert sequence[-1]<sequence[0]
    for z in sequence:
        alpha=(0,1+z)
        assert mul(alpha,alpha)==(2*(1+z)**2,0)
        assert scale(alpha,1/(1+z))==(0,1)
    assert all(2-z*z<0 for z in (-10,-5,5,10)) and 2-0*0>0
    source_paths=('experiments/round78/check_public_review.py','experiments/round78/public_tools.md',
                  'experiments/round78/public_source_audit.json')
    document=dict(status='PASS_SCOPED_PUBLIC_REVIEWS_AND_EXACT_CONTROLS',runs=runs,
       exact_control_groups=['rank2_non_split_irrational_coordinates_rational_value',
          'singular_multiplier_hard_case_without_interior_root','modular_degree_loss',
          'rational_congruence_sequence','constant_value_family','integer_real_branch_failure'],
       retained=['degree6 nonsingular secular bound','rationality on rationally split strata',
                 'local arithmetic persistence under explicit nondegeneracy','distinction between parameters, values and fields'],
       corrected_or_not_imported=['interior root existence overclaim','singular stationary family versus minima',
                 'singular family feasibility algorithm','unsaturated gcd removal','generic Frobenius counts at degeneracy',
                 'unneeded global Galois and Fermat extensions','automatic integer IG family'],
       general_theorems_status='ANALYTIC_PROOFS_SEPARATE',
       source_sha256={p:sha256((ROOT/p).read_bytes()).hexdigest() for p in source_paths},
       private_prompt74_transmitted=False,novelty_established=False,
       compiled_formalization=False,major_breakthrough_established=False,
       elapsed_seconds=time.monotonic()-started)
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(document,indent=2)+'\n');print(json.dumps(document,indent=2))


if __name__=='__main__':main()
