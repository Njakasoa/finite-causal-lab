"""Exact counterexample: minimal intersection variance does not suffice."""

from fractions import Fraction as F
from itertools import combinations
import json
from pathlib import Path
import sys


def build():
    lower={sum(1<<i for i in S): F(1,15) if len(set(S)&{0,1,2})==2 else F(2,15)
           for S in combinations(range(5),2) if set(S)&{0,1,2}}
    for mask,sign in ((9,-1),(6,-1),(3,1),(12,1)):
        lower[mask]+=sign*F(1,30)
    B={**lower,**{31^mask:w for mask,w in lower.items()}}
    e=[F(2,5)]*3+[F(-3,5)]*2
    L=[[F(5*(i==j))-sum(w*(2*((mask>>i)&1)-1)*(2*((mask>>j)&1)-1)
                        for mask,w in lower.items()) for j in range(5)] for i in range(5)]
    matrix=[line+[value] for line,value in zip(L,e)]
    for col in range(5):
        pivot=next(i for i in range(col,5) if matrix[i][col])
        matrix[col],matrix[pivot]=matrix[pivot],matrix[col]
        divisor=matrix[col][col]
        matrix[col]=[value/divisor for value in matrix[col]]
        for i in range(5):
            if i!=col:
                factor=matrix[i][col]
                matrix[i]=[a-factor*b for a,b in zip(matrix[i],matrix[col])]
    inverse=[line[-1] for line in matrix]
    energy=F(5,24)**2*sum(a*b for a,b in zip(e,inverse))/2
    return dict(schema=1, dominant=[[mask,str(w)] for mask,w in sorted(B.items())],
                inverse_high=list(map(str,inverse)), energy=str(energy),
                optimal_energy='25/4288', rayleigh_ell='67/15')


if __name__=='__main__':
    with Path(sys.argv[1]).open('x') as out:
        out.write(json.dumps(build(),indent=2,sort_keys=True)+'\n')
