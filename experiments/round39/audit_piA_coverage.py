"""Exact implication of every proposed pi=A domain bound by generic margins.

The Farkas result is checked again from independently rebuilt constraints.
No energetic sign or triangulation claim is checked here.
"""
from pathlib import Path
from fractions import Fraction as F
import json,sys,signal
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'experiments/round39_central'))
from piA_polytope import inequalities
from affine_phase_feasibility import constraints,solve
from check_affine_feasibility import constraints as independent_constraints

def main():
    tables=json.loads((ROOT/'experiments/round39_central/phase_tables.json').read_text())['phases'];records=[]
    for s in (-1,1):
        for tri in ('low','high'):
            spec={'s':s,'motif':'1000','ordering':'A<B','triangle':tri,'phase':4}
            table=next(t for t in tables if all(t[k]==spec[k] for k in ('motif','ordering','triangle','phase')))
            base,names=constraints('1000','A<B',tri,4,s)
            checked=independent_constraints(spec,table);assert base==checked
            for name,bound in inequalities(s,tri):
                neg=[-x for x in bound]+[F(0)];trial=base+[(neg,True)];result=solve(trial)
                assert result['status']=='INFEASIBLE_EXACT',(s,tri,name,result)
                weights=result['farkas'];full=checked+[(neg,True)]
                total=[sum(c*full[i][0][j] for i,c in weights.items()) for j in range(6)]
                assert all(c>=0 for c in weights.values()) and not any(total[1:])
                assert total[0]<0 or total[0]==0 and any(c>0 and full[i][1] for i,c in weights.items())
                records.append({'s':s,'triangle':tri,'bound_name':name,'bound':bound,'farkas':weights,'constant':total[0]})
    result={'status':'PASS','scope':'every actual admissible pi=A/1000 profile lies in the proposed closed domain; neither reverse equivalence nor energetic positivity follows','implications_checked':len(records),'records':records}
    Path(sys.argv[1]).write_text(json.dumps(result,default=str,indent=2,sort_keys=True)+'\n');print(json.dumps({k:v for k,v in result.items() if k!='records'},indent=2))
if __name__=='__main__':signal.alarm(470);main()
