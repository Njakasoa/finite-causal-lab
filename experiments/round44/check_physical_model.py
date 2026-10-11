"""Reconstruct the physical pair model independently on fixed IG profiles."""
import argparse
from pathlib import Path
from fractions import Fraction as F
from itertools import combinations
import json, sys, time, signal
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'experiments/round39_central'))
from stationarity import parameters, reduction, matrix, RAW
from phase_tables import supports, solve_affine

def pair_matrix(pars,cells,wrong=False):
    out=[[F(0) for _ in range(5)] for _ in range(5)]
    def outer(row,weight):
        for i in range(5):
            for j in range(5): out[i][j]+=weight*row[i]*row[j]
    for cell in cells:
        word=[i for i,n in enumerate(cell['counts']) for _ in range(int(n))]
        assert len(word)==3
        for i,j in combinations(word,2): outer([x-y for x,y in zip(RAW[i],RAW[j])],cell['weight'])
    l,r,a,b,s,m=(pars[k] for k in ('l','r','a','b','s','m'))
    outer((a,l if wrong else r,b,-(a-s),-(b+s)),-2/m)
    outer((-2*pars['alpha'],2,2*pars['rho'],-pars['alpha_s'],pars['rho_s']),-2*m/9)
    return out

def main():
    parser=argparse.ArgumentParser(); parser.add_argument("--output",type=Path); args=parser.parse_args()
    signal.alarm(100); start=time.monotonic()
    expected={
      'low': [[2,-2,0,0,-2],[0,2,0,0,0],[0,0,0,0,2],[4,0,-4,-2,0],[-3,0,4,1,0],[0,0,0,1,0]],
      'high': [[2,0,0,0,-2],[2,-2,0,0,0],[-2,2,0,0,2],[6,-2,-4,-2,-2],[-5,2,4,1,2],[0,0,0,1,0]],
    }
    for triangle, rows in expected.items():
        _,cells=supports('1000','A<B',triangle,6)
        rank,weights,kernel,consistency=solve_affine(cells)
        assert rank==6 and not kernel and not consistency and weights==rows
    profiles=json.loads(Path(__file__).with_name('candidate_diagnostic.json').read_text())['records']
    checks=0; original_mismatch=0
    for record in profiles:
        pars=parameters(*record['profile']); doc=reduction(pars,'1000','A<B',record['triangle'],6)
        for theta,eta in ((F(0),F(0)),(F(1),F(0)),(F(0),F(1))):
            M,b,cells=matrix(pars,'1000',doc['soft'],theta,eta)
            assert pair_matrix(pars,cells)==M
            original_mismatch+=pair_matrix(pars,cells,wrong=True)!=M
            checks+=1
    result=dict(status='PASS',affine_weight_identities=12,physical_matrix_comparisons=checks,original_prompt_matrix_mismatches=original_mismatch,scope='Affine weights symbolic; physical model equality on16 fixed profiles at three affine parameter basis points. No universal matrix proof claimed.',elapsed_seconds=time.monotonic()-start)
    (args.output or Path(__file__).with_name('physical_model_verification.json')).write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps(result,sort_keys=True))

if __name__=='__main__': main()
