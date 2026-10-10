"""Exact margin kernels and quadratic images for the generic 2+1 model."""
from fractions import Fraction as F
from itertools import product
import json, signal, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))
from experiments.round21_escape.search import rref
from experiments.round19.explore_attainment import compositions


def nullspace(A):
    R,_,piv=rref(A,[F(0)]*len(A));n=len(A[0]);out=[]
    for free in (j for j in range(n) if j not in piv):
        v=[F(0)]*n;v[free]=F(1)
        for row,p in zip(R,piv):v[p]=-row[free]
        out.append(v)
    return out


def columns(layer,marked):
    return [tuple(a+b) for a,b in product(compositions(2,4),compositions(1,4))
            if a[2]+a[3]+b[2]+b[3]==layer and a[1]+a[3]+b[1]+b[3] in marked]

BASIS=[[0,0,0,0,0],[1,0,0,0,0],[0,1,0,0,0],[0,1,1,0,0],
       [0,0,0,0,0],[0,0,0,1,0],[0,0,0,0,0],[0,0,0,0,1]]


def forms(cols,directions):
    linear=[[sum(c*b[i] for c,b in zip(col,BASIS))for i in range(5)]for col in cols]
    return [[[sum(d*v[i]*v[j] for d,v in zip(direction,linear))for j in range(5)]for i in range(5)]for direction in directions]


def run():
    out={}
    for layer in (1,2):
        for name,marked in [('rare',(0,1)),('central',(1,2)),('dense',(2,3)),('all',(0,1,2,3))]:
            cols=columns(layer,marked);A=list(map(list,zip(*cols)));ker=nullspace(A)
            out[f'{layer}_{name}']=dict(columns=cols,kernel=ker,matrices=forms(cols,ker))
    return out

if __name__=='__main__':
    signal.alarm(460);doc=run();Path(sys.argv[1]).write_text(json.dumps(doc,default=str,indent=2,sort_keys=True)+'\n')
    for name,item in doc.items():
        print(name,'columns',len(item['columns']),'kernel',len(item['kernel']))
        if name.endswith('all'):continue
        for M in item['matrices']:
            print([(i,j,str(M[i][j]*(1 if i==j else 2)))for i in range(5)for j in range(i,5)if M[i][j]])
