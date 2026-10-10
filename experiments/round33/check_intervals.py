"""Independent finite vertex enumeration and exact moment checker."""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
from math import lcm
import copy,json,signal,sys
signal.alarm(470)


def require(test,message):
    if not test:raise ValueError(message)


def exact(value):
    require(not isinstance(value,float),'floating certificate entry')
    if isinstance(value,dict):
        for item in value.values():exact(item)
    elif isinstance(value,list):
        for item in value:exact(item)


def solve(columns,rhs):
    n=len(columns);a=[[F(c[i])for c in columns]+[F(rhs[i])]for i in range(len(rhs))];p=0
    for j in range(n):
        i=next((i for i in range(p,len(a))if a[i][j]),None)
        if i is None:return None
        a[p],a[i]=a[i],a[p];v=a[p][j];a[p]=[x/v for x in a[p]]
        for i in range(len(a)):
            if i!=p:
                v=a[i][j];a[i]=[x-v*y for x,y in zip(a[i],a[p])]
        p+=1
    if any(all(not x for x in row[:n])and row[n]for row in a):return None
    return [a[i][-1]for i in range(n)]


def interval(T,j,f,g):
    mu=(T-j)*f+j*g;floor=int(mu);ceil=floor+(mu.denominator!=1)
    if T<=8:
        states=[(x,y)for x in range(T-j+1)for y in range(j+1)if x+y in (floor,ceil)]
    else:
        # On either M level, (1,X,M,X*(M-mu)) is affine in X.
        # Every integer count lies between the two end counts and has
        # the same feature vector as their convex interpolation.
        states=sorted({(x,M-x)for M in (floor,ceil)
                       for x in (max(0,M-j),min(T-j,M))})
    values=[];vertices=0
    for size in range(1,min(3,len(states))+1):
        for chosen in combinations(states,size):
            p=solve([(1,x,x+y)for x,y in chosen],(1,(T-j)*f,mu))
            if p is None or min(p)<0:continue
            cov=sum(w*x*(x+y-mu)for w,(x,y)in zip(p,chosen));values.append(cov);vertices+=1
    require(values,'no count law')
    return min(values),max(values),vertices


def verify(doc):
    exact(doc)
    require(doc['schema']=='finite-causal-lab/scalar-covariance-intervals/v1','schema');out=[]
    for row in doc['cases']:
        m,T,r,q=row['parameters'];l=m-r;k,h=divmod(T*r,m);a=(m-h)*q+r*(k+1-T)
        f=F((T-k)*a,T*l)%1;g=F(k*a,T*r)%1
        require(list(map(F,row['fractions']))==[f,g],'fractions')
        N=T*(l*f*(1-f)+r*g*(1-g));D=F(0);lower=upper=F(0);layers=[];vertices=0
        expected=[(j,b)for j,b in ((k,m-h),(k+1,h))if b]
        require(len(row['layers'])==len(expected),'layer count')
        replicated=(r*g).denominator==1
        require(row['replicated']==replicated,'replication')
        station=[F(0)]*4;totals=[F(0)]*4;orbits=0
        delta=[-f,1-f,-g,1-g];pop=[l*(1-f),l*f,r*(1-g),r*g]
        for layer,(j,b)in zip(row['layers'],expected):
            mu=(T-j)*f+j*g;tau=mu%1;D+=b*tau*(1-tau)
            require(layer['layer']==j and layer['mass']==b and F(layer['mean'])==mu,'layer')
            lo,hi,count=interval(T,j,f,g);vertices+=count
            require((F(layer['low']),F(layer['high']))==(lo,hi),'enumerated covariance bounds')
            lower+=b*lo;upper+=b*hi
            weights=layer.get('weights',[])
            if weights:
                require(len(weights)<=4,'count support bound');seen=set();margin=[F(0)]*4;total=F(0)
                for w in weights:
                    c=w['counts'];mass=F(w['mass']);require(len(c)==4 and all(type(t)is int and t>=0 for t in c),'integer counts')
                    require(tuple(c)not in seen,'unique orbit');seen.add(tuple(c));orbits+=1
                    require(mass>0 and sum(c)==T and c[2]+c[3]==j,'positive layer weight')
                    M=c[1]+c[3];require(M in (int(mu),int(mu)+(mu.denominator!=1)),'arithmetic face')
                    charge=sum(t*d for t,d in zip(c,delta));require(charge==M-mu,'cell charge')
                    total+=mass
                    for i,t in enumerate(c):margin[i]+=mass*t;station[i]+=mass*t*charge;totals[i]+=mass*t
                require(total==b,'layer mass')
                expected_margin=[b*(T-j)*(1-f),b*(T-j)*f,b*j*(1-g),b*j*g]
                require(margin==expected_margin,'separate category margins')
            layers.append((j,b,lo,hi))
        target=T*l*f*(1-f)*D/N if N else F(0);passes=lower<=target<=upper
        require(row['passes']==passes and list(map(F,row['total_interval']))==[lower,upper],'global interval')
        require(F(row['target'])==target and F(row['norm'])==N and F(row['variance'])==D,'moments')
        energy=N*N/(T*N-D)if N else F(0);require(F(row['AC'])==energy,'scalar bound')
        if replicated and passes:
            require(totals==[T*x for x in pop],'all category marginals')
            require(orbits<=8,'eight orbit construction')
            require(station==[(D/N if N else F(0))*T*n*d for n,d in zip(pop,delta)],'eigen equation')
            potential=[(N/(T*N-D)if N else F(0))*d for d in delta]
            require(sum(T*n*d*p for n,d,p in zip(pop,delta,potential))==energy,'energy identity')
        else:require(orbits==0,'no unsupported witness')
        slopes=[F((T-k)*(m-h),T*l),F(k*(m-h),T*r)];period=lcm(*(t.denominator for t in slopes))
        seed=row['seed_q'];require(row['period']==period and seed>=2*m*T and (seed-q)%period==0,'CP seed period')
        aa=(m-h)*seed+r*(k+1-T);degrees=[F((T-k)*aa,T*l),F(k*aa,T*r)]
        require([d%1 for d in degrees]==[f,g],'seed fractions')
        if replicated:
            require(all(n.denominator==1 for n in pop),'integer populations')
            actual=[int(degrees[0]),int(degrees[0])+1,int(degrees[1]),int(degrees[1])+1]
            require(all(not n or 0<=v<=seed+(i>=2)for i,(n,v)in enumerate(zip(pop,actual))),'degree bounds')
            require(sum(n*v for n,v in zip(pop,actual))==aa,'mode degree sum')
            require(T*sum(n*v for n,v in zip(pop[2:],actual[2:]))==k*aa,'high degree sum')
        out.append(dict(parameters=row['parameters'],replicated=replicated,passes=passes,
                        count_vertices=vertices,orbits=orbits,scalar_bound=str(energy),
                        strict_gap_to_interval=str(max(lower-target,target-upper,F(0)))))
    require(len(out)==20,'prescribed controls')
    return out


def negative(doc):
    tests=[]
    def add(name,change):
        d=copy.deepcopy(doc);change(d);tests.append((name,d))
    add('fraction',lambda d:d['cases'][0]['fractions'].__setitem__(0,'0'))
    add('covariance_endpoint',lambda d:d['cases'][0]['layers'][0].__setitem__('low','0'))
    add('moment',lambda d:d['cases'][0].__setitem__('target','0'))
    add('mass',lambda d:d['cases'][0]['layers'][0]['weights'][0].__setitem__('mass','1'))
    add('wrong_layer',lambda d:d['cases'][0]['layers'][0]['weights'][0]['counts'].__setitem__(0,42))
    add('missing_orbit',lambda d:d['cases'][0]['layers'][0]['weights'].pop())
    add('replication',lambda d:d['cases'][11].__setitem__('replicated',True))
    add('false_attainment',lambda d:d['cases'][5].__setitem__('passes',True))
    add('energy',lambda d:d['cases'][0].__setitem__('AC','1'))
    add('seed',lambda d:d['cases'][0].__setitem__('seed_q',19))
    add('period',lambda d:d['cases'][0].__setitem__('period',44))
    add('zero_norm',lambda d:d['cases'][14].__setitem__('norm','1'))
    add('floating_zero',lambda d:d['cases'][14].__setitem__('norm',0.0))
    rejected=[]
    for name,d in tests:
        try:verify(d)
        except (ValueError,TypeError,KeyError,ZeroDivisionError,IndexError):rejected.append(name)
        else:raise ValueError('accepted corruption '+name)
    return rejected

if __name__=='__main__':
    p=Path(sys.argv[1])if len(sys.argv)>1 else Path(__file__).with_name('interval_certificate.json')
    doc=json.loads(p.read_text());print(json.dumps(dict(status='PASS',cases=verify(doc),rejected=negative(doc)),indent=2))
