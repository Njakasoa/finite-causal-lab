"""Two adaptive support refinements, preserving the original six-case archive."""
from fractions import Fraction as F
from pathlib import Path
import json, signal, sys, time
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))
from experiments.round24_asymmetric.balanced_transfer import document,discover,attempt_close
from experiments.round21_escape.search import LinearProgram
from experiments.round23_algebraic.analyze_failures import parallelogram_basis
from experiments.round22_minimal.factor_circuits import nullspace,factor


def trim_support(d,r):
    ids=r['support'];lp=LinearProgram([[row[j] for j in ids] for row in d['A']],d['b']);ref=[F(0)]*len(ids)
    for j in range(len(ids)):
        p,_,_=lp.maximize([F(i==j) for i in range(len(ids))]);ref=[x+y for x,y in zip(ref,p)]
    out=dict(r);out['support']=[j for j,x in zip(ids,ref) if x];return out


def analyze(d,r):
    ids=r['support'];A=[[row[j] for j in ids] for row in d['A']];circuits=nullspace(A);pp,_=parallelogram_basis(d,ids);n=len(d['K']);ranks=[]
    for z in circuits:
        Q=[[sum(x*F(d['orbits'][j]['counts'][i])*F(d['orbits'][j]['counts'][k]) for x,j in zip(z,ids)) for k in range(n)] for i in range(n)]
        ranks.append(factor(Q) is not None)
    return dict(dimension=len(circuits),parallelograms=len(pp),factorable=ranks,potential_fraction_hints=[str(F(x).limit_denominator(10000)) for x in r['potential']])


def main():
    start=time.monotonic();results=[]
    for js in ((-5,4,5),(-10,4,10)):
        d=document(js);r=discover(d,iterations=150);attempts=[];closed=None
        for eps in (1e-5,1e-7,1e-9,1e-11):
            q=dict(r);q['support']=[j for j,s in enumerate(r['slack']) if s<eps]
            try:
                q=trim_support(d,q);closure=attempt_close(d,q);closed=closure;attempts.append(dict(epsilon=eps,status='rational_verified',support=q['support']));break
            except (ValueError,AssertionError,ArithmeticError) as exc:
                attempts.append(dict(epsilon=eps,status='unresolved',error=repr(exc),support=q['support']))
        out=dict(high_corrections=js,doc=d,discovery=r,attempts=attempts,analysis=analyze(d,r),closure=closed,elapsed_seconds=time.monotonic()-start);results.append(out)
        print(json.dumps(dict(high_corrections=js,closed=closed is not None,energy=r['energy'],gap=r['gap'],analysis=out['analysis'],seconds=out['elapsed_seconds']),default=str),flush=True)
    Path(sys.argv[1]).write_text(json.dumps(dict(schema='finite-causal-lab/balanced-transfer-refinement/v1',results=results),default=str,sort_keys=True,indent=2)+'\n')
if __name__=='__main__':signal.alarm(480);main()
