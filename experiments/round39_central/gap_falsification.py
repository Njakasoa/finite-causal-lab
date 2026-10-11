"""Exact counterexample to the auxiliary claim U_num-X_num >=0.

The profile happens to have an actual CP realization (audited by root),
but this point is not stationary in lambda and is not an IG saddle.
"""
from fractions import Fraction as F
from pathlib import Path
from math import comb
import argparse,json,signal
from stationarity import *
from analyze_profiles import hard_possible,soft_possible


def build():
    p=parameters(3,4,1,3,-1);d=reduction(p,'1000','A<B','low',8);lam=F(3,8)
    assert hard_possible(p,'1000') and soft_possible(d['soft'])
    X=evaluate(d['NX'],lam)/evaluate(d['D'],lam);U=evaluate(d['NU'],lam)/evaluate(d['D'],lam)
    assert 0<U<X and evaluate(d['D'],lam)>0
    bern=[sum(d['critical'][j]*F(comb(i,j),comb(6,j)) for j in range(min(i,len(d['critical'])-1)+1)) for i in range(7)]
    assert min(bern)>0
    return {'status':'AUXILIARY_GAP_CONJECTURE_REFUTED_NOT_STATIONARY','parameters':[3,4,1,3,-1],
            'motif':'1000','ordering':'A<B','triangle':'low','phase':'p01','lambda':lam,'nu':U/X,'X':X,'U':U,'U_minus_X':U-X,
            'soft_cells':d['soft']['cells'],'soft_weights':d['soft']['weights'],'critical':d['critical'],'critical_Bernstein6':bern,
            'command':'python3 -B experiments/round39_central/gap_falsification.py'}


if __name__=='__main__':
    signal.alarm(570);parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,default=Path(__file__).with_suffix('.json'));args=parser.parse_args()
    doc=build();args.output.write_text(json.dumps(doc,default=str,indent=2,sort_keys=True)+'\n');print(doc['status'])
