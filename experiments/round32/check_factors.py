"""Independent exact verification of all margin-null directions in each control."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import copy,json,signal,sys


def check(ok,msg):
    if not ok:raise ValueError(msg)


def rank(A):
    rows=[list(map(F,r))for r in A];p=0
    for j in range(len(rows[0])):
        i=next((i for i in range(p,len(rows))if rows[i][j]),None)
        if i is None:continue
        rows[p],rows[i]=rows[i],rows[p];v=rows[p][j];rows[p]=[x/v for x in rows[p]]
        for i in range(p+1,len(rows)):
            v=rows[i][j];rows[i]=[x-v*y for x,y in zip(rows[i],rows[p])]
        p+=1
        if p==len(rows):break
    return p


def verify(doc):
    check(doc['schema']=='finite-causal-lab/repeated-three-category/v1','schema')
    out=[]
    for case in doc['cases']:
        m,T,r,q=case['parameters'];l=m-r;k,h=divmod(T*r,m);a=(m-h)*q+r*(k+1-T)
        fL=F((T-k)*a,T*l)%1;fH=F(k*a,T*r)%1
        check(list(map(F,case['fractions']))==[fL,fH],'fractions')
        K=l*fL+r*fH;J=T*r*fH
        check(K.denominator==J.denominator==1,'canonical integers')
        b,e=divmod(int(J),T);check(e==T-1,'singleton multiplicity')
        full=[[l-int(K)+j,int(K)-j,r-j,j]for j in (b+1,b)]
        ids=[[i for i,n in enumerate(row)if n]for row in full]
        check(case['category_ids']==ids and len(ids[0])==3 and len(ids[1])==4,'categories')
        pops=[[full[g][i]for i in ids[g]]for g in range(2)]
        check(case['populations']==pops and all(n>0 for row in pops for n in row),'populations')
        types=[i//2 for row in ids for i in row]
        basis=[list(map(F,v))for v in case['basis']]
        check(len(basis)==5 and all(len(v)==7 for v in basis)and rank(basis)==5,'basis rank')
        check(basis[0]==[l if t else -r for t in types],'common type vector')
        for v in basis:
            check(sum(n*x for n,x in zip(pops[0],v[:3]))==0,'A gauge')
            check(sum(n*x for n,x in zip(pops[1],v[3:]))==0,'S gauge')
        check(all(not any(v[:3])for v in basis[2:]),'singleton subspace')
        layers=[]
        for layer_doc,j in zip(case['layers'],(k,k+1)):
            check(layer_doc['layer']==j,'layer')
            expected=set()
            for aa in product(range(3),repeat=T-1):
                for ss in range(4):
                    states=list(aa)+[3+ss]
                    if sum(types[i]for i in states)!=j:continue
                    expected.add(tuple(states.count(i)for i in range(7)))
            cols=[tuple(c)for c in layer_doc['columns']]
            check(set(cols)==expected and len(cols)==len(expected),'complete orbit columns')
            margin_rank=rank(list(zip(*cols)))
            null=[list(map(F,v))for v in layer_doc['null_basis']]
            check(all(len(v)==len(cols)for v in null),'null dimensions')
            check(len(null)==len(cols)-margin_rank and rank(null)==len(null),'null spanning')
            linear=[[sum(c[i]*v[i]for i in range(7))for v in basis]for c in cols]
            factors=[]
            for d in null:
                check(all(sum(v*c[i]for v,c in zip(d,cols))==0 for i in range(7)),'null margin')
                M=[[sum(v*x[i]*x[j]for v,x in zip(d,linear))for j in range(5)]for i in range(5)]
                check(all(M[0][i]==0 for i in range(5)),'common radical')
                check(all(M[i][j]==0 for i in range(2,5)for j in range(2,5)),'singleton quadratic vanishes')
                factors.append([str(M[1][1])]+[str(2*M[1][i])for i in range(2,5)])
            layers.append(dict(layer=j,orbits=len(cols),margin_rank=margin_rank,nullity=len(null),linear_second_factors=factors))
        check(len(case['layers'])==2,'two layers')
        out.append(dict(parameters=case['parameters'],layers=layers))
    check(len(out)==3,'three controls')
    return out


def negative(doc):
    variants=[]
    def add(name,change):
        d=copy.deepcopy(doc);change(d);variants.append((name,d))
    add('fraction',lambda d:d['cases'][0]['fractions'].__setitem__(0,'0'))
    add('population',lambda d:d['cases'][0]['populations'][0].__setitem__(0,4))
    add('column_missing',lambda d:d['cases'][0]['layers'][0]['columns'].pop())
    add('null_vector',lambda d:d['cases'][0]['layers'][0]['null_basis'][0].__setitem__(0,'17'))
    add('null_missing',lambda d:d['cases'][1]['layers'][1]['null_basis'].pop())
    add('basis',lambda d:d['cases'][2]['basis'][2].__setitem__(0,'1'))
    add('common_vector',lambda d:d['cases'][0]['basis'][0].__setitem__(0,'0'))
    add('layer',lambda d:d['cases'][1]['layers'][0].__setitem__('layer',9))
    result=[]
    for name,d in variants:
        try:verify(d)
        except (ValueError,IndexError,TypeError,ZeroDivisionError):result.append(name)
        else:raise ValueError('accepted mutation '+name)
    return result

if __name__=='__main__':
    signal.alarm(470)
    path=Path(sys.argv[1])if len(sys.argv)>1 else Path(__file__).with_name('factor_certificate.json')
    doc=json.loads(path.read_text())
    print(json.dumps(dict(status='PASS',cases=verify(doc),rejected=negative(doc)),indent=2))
