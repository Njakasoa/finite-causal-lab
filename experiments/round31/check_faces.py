"""Independent exact hull verifier; standard library, no builder/LP imports."""
from fractions import Fraction as F
from itertools import combinations,product
from pathlib import Path
from math import gcd,lcm
import copy,json,signal,sys


def require(ok,msg):
    if not ok: raise ValueError(msg)


def elimination(rows):
    rows=[list(map(F,row)) for row in rows];p=0; piv=[]
    for j in range(len(rows[0])):
        i=next((i for i in range(p,len(rows)) if rows[i][j]),None)
        if i is None: continue
        rows[p],rows[i]=rows[i],rows[p]
        a=rows[p][j];rows[p]=[v/a for v in rows[p]]
        for i in range(len(rows)):
            if i!=p:
                a=rows[i][j];rows[i]=[v-a*w for v,w in zip(rows[i],rows[p])]
        piv.append(j);p+=1
        if p==len(rows): break
    return rows,piv


def rank(rows): return len(elimination(rows)[1])


def dot(a,b): return sum(x*y for x,y in zip(a,b))


def verify(docs):
    require(len(docs)==3,'three mark regimes')
    reports=[]
    for doc,marks in zip(docs,((0,1),(1,2),(2,3))):
        require(doc['layer']==1 and doc['marked']==list(marks),'layer/marks')
        cols=set()
        for states in product(range(4),repeat=3):
            if sum(v>=2 for v in states)!=1 or sum(v%2 for v in states)not in marks: continue
            row=[0]*8
            for mode,v in enumerate(states): row[v+(4 if mode==2 else 0)]+=1
            cols.add(tuple(row))
        require(doc['columns']==list(map(list,sorted(cols))),'complete columns')
        indices=doc['coordinates'];require(indices==[0,1,2,4,6],'projection')
        pts={tuple(c[i] for i in indices) for c in cols}
        base=next(iter(pts))
        require(rank([[a-b for a,b in zip(p,base)]for p in pts])==doc['dimension']==5,'dimension')
        facets=doc['facets']; normals=[f['normal']for f in facets]
        require(all(len(n)==5 for n in normals),'normal dimension')
        weights=list(map(F,doc['positive_zero_weights']))
        require(len(weights)==len(normals) and min(weights)>0,'positive weights')
        require(all(sum(w*n[j]for w,n in zip(weights,normals))==0 for j in range(5)),'zero combination')
        require(rank(normals)==5,'bounded recession')
        for f in facets:
            require(all(dot(f['normal'],p)>=f['rhs']for p in pts),'valid halfspace')
            tight=[i for i,c in enumerate(doc['columns']) if dot(f['normal'],[c[j]for j in indices])==f['rhs']]
            require(tight==f['tight'],'tight incidence')
            p0=[doc['columns'][tight[0]][j]for j in indices]
            require(rank([[doc['columns'][i][j]-v for j,v in zip(indices,p0)]for i in tight])==4,'facet rank')
        vertices=set();tested=0
        for active in combinations(facets,5):
            N=[f['normal']for f in active]
            if rank(N)!=5: continue
            rows,piv=elimination([list(f['normal'])+[f['rhs']]for f in active])
            require(piv==list(range(5)),'unique intersection')
            p=tuple(row[-1]for row in rows); tested+=1
            if all(dot(f['normal'],p)>=f['rhs']for f in facets):
                require(p in pts,'unlisted feasible vertex');vertices.add(p)
        require(vertices==pts,'complete hull vertices')
        reports.append(dict(marks=marks,vertices=len(vertices),facets=len(facets),intersections=tested))
    return reports


def family_controls():
    out=[]
    for l in (3,5,9,11,101,999):
        require(l%2==1 and l%3!=1,'family domain')
        r=l+1;c=l-1;t=(l+3)//2;a0=-4+3*r*t;mod=c//2
        z=0 if mod==1 else ((-r-a0)//2*pow(3*l*r//2,-1,mod))%mod
        a=a0+3*l*r*z;q=(a+r)//c;P=3*l*r//2
        require(a==c*q-r and (a+4)%(3*r)==0 and (2*a-1)%(3*l)==0,'CRT')
        frac=lambda x:x-x.numerator//x.denominator
        fL=frac(F(2*a,3*l));fH=frac(F(a,3*r))
        require(fL==F(1,3*l) and fH==1-F(4,3*r),'fractions')
        require(l*fL+r*fH==r-1 and 3*r*fH==3*r-4,'canonical populations')
        mu=2*fL+fH; require(0<mu<1,'forbidden mark two')
        forced=c*(F(2*(r-1),3*r)+F(2,3*l)-F(2,3))
        require(forced==F(2*(l-1),3*l*r)>0,'Farkas bound')
        require(lcm(F(2*c,3*l).denominator,F(c,3*r).denominator)==P,'degree period')
        out.append(dict(l=l,r=r,q=q,period=P,forced_mass=str(forced)))
    return out


def central_control():
    l,r,q=3,5,19;m=l+r;c=2*l-r;h=2*r-l;a=c*q-r
    fL=F(2*a,3*l);fL-=fL.numerator//fL.denominator
    fH=F(a,3*r);fH-=fH.numerator//fH.denominator
    require((fL,fH)==(F(1,9),F(14,15)),'central fractions')
    require(l*fL+r*fH==r and 3*r*fH==3*r-1,'central canonical counts')
    require(1<2*fL+fH<2 and 1<fL+2*fH<2,'central means')
    require(lcm(F(2*c,3*l).denominator,F(c,3*r).denominator)==45,'central period')
    cats=((3,0,0,5),(2,1,1,4));forbidden=[0,0]
    for states in product(range(4),repeat=3):
        if not all(cats[int(i==2)][v] for i,v in enumerate(states)):continue
        layer=sum(v>=2 for v in states);marks=sum(v%2 for v in states)
        if layer==1 and states[2]==2:
            require(marks==0,'forced unmarked');forbidden[0]+=1
        if layer==2 and states[2]==1:
            require(marks==3,'forced fully marked');forbidden[1]+=1
    require(min(forbidden)>0,'actual forbidden cells')
    return dict(m=m,r=r,q=q,period=45,means=[str(2*fL+fH),str(fL+2*fH)],forced_masses=[str(F(c,3*r)),str(1-F(2*c,3*l))])


def corruptions(docs):
    changes=[('rhs',lambda d:d[0]['facets'][0].__setitem__('rhs',0)),
             ('normal',lambda d:d[1]['facets'][0]['normal'].__setitem__(0,1)),
             ('column',lambda d:d[0]['columns'].pop()),
             ('weight',lambda d:d[2]['positive_zero_weights'].__setitem__(0,'0')),
             ('coordinates',lambda d:d[0]['coordinates'].__setitem__(0,3)),
             ('incidence',lambda d:d[0]['facets'][0]['tight'].pop())]
    rejected=[]
    for name,change in changes:
        altered=copy.deepcopy(docs);change(altered)
        try: verify(altered)
        except (ValueError,IndexError): rejected.append(name)
        else: raise ValueError('accepted corruption '+name)
    return rejected

if __name__=='__main__':
    signal.alarm(470)
    source=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('hulls.json')
    docs=json.loads(source.read_text())
    print(json.dumps(dict(status='PASS',hulls=verify(docs),family=family_controls(),central=central_control(),rejected=corruptions(docs)),indent=2))
