"""Exact rank of all optimality equations on the globally tight cells."""
from pathlib import Path
from fractions import Fraction as F
from itertools import product
import argparse,json,signal,sys
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))
from experiments.round24_asymmetric.review_quartic import Algebraic as N, sign


def eliminate(matrix):
    a=[[N(x) for x in row] for row in matrix];r=0;piv=[];n=len(a[0])
    for j in range(n):
        q=next((i for i in range(r,len(a)) if a[i][j]),None)
        if q is None:continue
        a[r],a[q]=a[q],a[r];s=a[r][j];a[r]=[x/s for x in a[r]]
        for i in range(len(a)):
            if i!=r and a[i][j]:
                s=a[i][j];a[i]=[x-s*y for x,y in zip(a[i],a[r])]
        piv.append(j);r+=1
        if r==len(a):break
    kernel=[]
    for j in range(n):
        if j in piv:continue
        v=[N() for _ in range(n)];v[j]=N(1)
        for i,k in enumerate(piv):v[k]=-a[i][j]
        kernel.append(v)
    return r,piv,kernel


def modular_certificate(matrix, prime=13, root=5):
    tab=[]
    for row in matrix:
        values=[]
        for q in row:
            q=N(q)
            assert all(c.denominator%prime for c in q.c)
            values.append(sum(c.numerator*pow(c.denominator,-1,prime)*pow(root,i,prime) for i,c in enumerate(q.c))%prime)
        tab.append(values)
    from experiments.round24_asymmetric.review_quartic import P
    assert sum(c*pow(root,i,prime) for i,c in enumerate(P))%prime==0
    names=list(range(len(tab)));rank=0;chosen=[]
    for j in range(len(tab[0])):
        k=next((i for i in range(rank,len(tab)) if tab[i][j]),None)
        if k is None:continue
        tab[rank],tab[k]=tab[k],tab[rank];names[rank],names[k]=names[k],names[rank];chosen.append(names[rank])
        ss=pow(tab[rank][j],-1,prime);tab[rank]=[x*ss%prime for x in tab[rank]]
        for i in range(rank+1,len(tab)):
            ss=tab[i][j];tab[i]=[(x-ss*y)%prime for x,y in zip(tab[i],tab[rank])]
        rank+=1
    assert rank==20
    return dict(prime=prime,root=root,rank=rank,minor_rows=chosen)

def build(doc):
    edges=[tuple(e) for e in doc['edges']];h=[N(list(map(F,c))) for c in doc['potential']];slacks=[N(list(map(F,c))) for c in doc['slacks']];w=[N(list(map(F,c))) for c in doc['weights']]
    ids=[j for j,s in enumerate(slacks) if not s];positive=[j for j,q in enumerate(w) if q]
    A=[[F(e[t]==i and e.count(3)==layer) for e in edges] for layer in (0,1) for t in range(3) for i in range(4)]
    sums=[sum(h[4*t+e[t]] for t in range(3)) for e in edges]
    inverse=[[N(e[t]==i)*sums[j] for j,e in enumerate(edges)] for t in range(3) for i in range(4)]
    M=A+inverse;rankA,pivA,kernelA=eliminate([[row[j] for j in ids] for row in A]);rank,piv,kernel=eliminate([[row[j] for j in ids] for row in M])
    rankpos,pivpos,kernelpos=eliminate([[row[j] for j in positive] for row in M]);lo,hi=map(F,doc['parameter_interval'])
    # A nonzero kernel would require a separate nonnegativity analysis.
    return dict(schema='finite-causal-lab/quartic-optimal-rank/v1',tight_ids=ids,positive_ids=positive,margin_rank=rankA,combined_rank=rank,positive_combined_rank=rankpos,columns=len(ids),modular_certificate=modular_certificate([[row[j] for j in ids] for row in M]),pivots=piv,kernel=[[q.serial() for q in row] for row in kernel],unique=(rank==len(ids)),scope='all primal optimizers lie on the tight cells and solve these equations')


def main():
    p=argparse.ArgumentParser();p.add_argument('input',type=Path);p.add_argument('output',type=Path);a=p.parse_args();doc=build(json.loads(a.input.read_text()));a.output.write_text(json.dumps(doc,indent=2,sort_keys=True)+'\n');print(json.dumps(doc,indent=2,sort_keys=True))
if __name__=='__main__':signal.alarm(480);main()
