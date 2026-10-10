"""Small abstract pencils for AW; these are NOT IG counterexamples."""
from pathlib import Path
from fractions import Fraction as F
from math import isqrt
import json,signal,sys
signal.alarm(470)

def build():
    return dict(schema='finite-causal-lab/abstract-witness-pencils/v1',scope='abstract PSD pencils, not IG transport instances',
      interior=dict(radicand=2,A=[[1,0],[0,2]],Q=[[1,0],[0,-2]],b=[1,1],interval=['-1/2','1/2'],
                    theta=['3','-2'],potential=[['1/2','1/4'],['1/4','1/4']],energy=['3/4','1/2'],
                    stationary_polynomial=[1,-6,1]),
      endpoint=dict(A=[[1,0],[0,0]],Q=[[-3,0],[0,1]],b=[1,0],interval=['0','1/6'],
                    irrational_boundary_radicand=3,energy='1',
                    rational_approximants=[dict(bits=n,t=str(F(isqrt(3*(1<<(2*n))),1<<n)))for n in(4,12,32,80)]),
      zero_minimum_endpoint=dict(A=[[1,0],[0,0]],Q=[[0,0],[0,1]],b=[1,0],interval=['0','1'],potential=[1,0],energy='1'),
      constant=dict(A=[[1,0,0],[0,1,0],[0,0,0]],Q=[[0,0,0],[0,1,0],[0,0,0]],b=[1,0,0],interval=['-1/2','1/2'],
                    rational_potential=[1,0,'7/5'],energy='1'))

if __name__=='__main__':
 p=Path(sys.argv[1])if len(sys.argv)>1 else Path(__file__).with_name('witness_controls.json')
 p.write_text(json.dumps(build(),indent=2)+'\n')
