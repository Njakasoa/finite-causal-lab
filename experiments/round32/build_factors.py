"""Finite exact controls of the common-factor identity; not an optimizer."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json,sys,signal
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))
from experiments.round30_central.check import kernel


def comps(n,d):
    if d==1:yield(n,);return
    for i in range(n+1):
        for tail in comps(n-i,d-1):yield(i,)+tail


def case(m,T,r,q):
    l=m-r;k,h=divmod(T*r,m);a=(m-h)*q+r*(k+1-T)
    fL=F((T-k)*a,T*l)%1;fH=F(k*a,T*r)%1;K=l*fL+r*fH
    assert K.denominator==1
    J=T*r*fH;assert J.denominator==1
    b,e=divmod(int(J),T);assert e==T-1
    fullA=[l-int(K)+b+1,int(K)-b-1,r-b-1,b+1]
    fullS=[l-int(K)+b,int(K)-b,r-b,b]
    ids=[i for i,n in enumerate(fullA)if n];assert ids==[0,2,3] and min(fullS)>0
    nA=[fullA[i]for i in ids];nS=fullS;types=[i//2 for i in ids]+[0,0,1,1]
    z=[l if v else -r for v in types]
    xi=[F(0),F(nA[2]),F(-nA[1])]+[F(0)]*4
    basis=[list(map(F,z)),xi]
    for j in range(3):
        v=[F(0)]*7;v[3+j]=F(1);v[6]=-F(nS[j],nS[3]);basis.append(v)
    layers=[]
    for layer in (k,k+1):
        cols=[]
        for aa,ss in product(comps(T-1,3),comps(1,4)):
            c=aa+ss
            if sum(x*t for x,t in zip(c,types))==layer:cols.append(c)
        ker=kernel(list(map(list,zip(*cols))))
        layers.append(dict(layer=layer,columns=cols,null_basis=ker))
    return dict(parameters=[m,T,r,q],fractions=[fL,fH],populations=[nA,nS],category_ids=[ids,list(range(4))],basis=basis,layers=layers)

if __name__=='__main__':
    signal.alarm(470)
    doc=dict(schema='finite-causal-lab/repeated-three-category/v1',cases=[case(7,3,4,18),case(8,5,3,153),case(24,7,13,620)])
    path=Path(sys.argv[1])if len(sys.argv)>1 else Path(__file__).with_name('factor_certificate.json')
    path.write_text(json.dumps(doc,default=str,indent=2)+'\n')
