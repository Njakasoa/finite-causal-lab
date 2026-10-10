"""Independent exact checker: no generator, optimizer, or solver imports."""
from collections import Counter
from copy import deepcopy
from fractions import Fraction as F
from itertools import combinations,combinations_with_replacement,product
from math import comb,factorial,lcm
from pathlib import Path
import argparse,hashlib,json,signal,time

ROOT=Path(__file__).resolve().parents[2]


def require(value,message):
    if not value:raise AssertionError(message)


def count_vectors(total,width):
    for separators in combinations(range(total+width-1),width-1):
        last=-1;result=[]
        for position in separators+(total+width-1,):
            result.append(position-last-1);last=position
        yield tuple(result)


def reconstruct(doc,counts):
    m,T,r,q=(doc[x] for x in ('m','T','r','q'));low=m-r;k,h=divmod(T*r,m)
    a=(m-h)*q+r*(k+1-T)
    dL=F((T-k)*a,T*low);dH=F(k*a,T*r)
    fL,fH=dL%1,dH%1;K=int(low*fL+r*fH)
    u=(F((T-k)*(m-h),T*low),F(k*(m-h),T*r))
    v=(F(r*(T-k)*(k+1-T),T*low),F(k*(k+1-T),T))
    require(len(counts)==T and sum(counts)==T*r*fH,'high count centering')
    groups=[]
    for high_marked,n in sorted(Counter(counts).items()):
        low_marked=K-high_marked
        require(0<=high_marked<=r and 0<=low_marked<=low,'minimal counts admissible')
        cats=[(low-low_marked,-fL,0),(low_marked,1-fL,0),
              (r-high_marked,-fH,1),(high_marked,1-fH,1)]
        groups.append((n,high_marked,[cat for cat in cats if cat[0]]))
    flat=[(g,n,mul,d,high) for g,(n,_,cats) in enumerate(groups) for mul,d,high in cats]
    sizes=[n*mul for _,n,mul,_,_ in flat];delta=[d for _,_,_,d,_ in flat]
    orbits=[];uniform=[]
    for group_counts in product(*(list(count_vectors(n,len(cats))) for n,_,cats in groups)):
        incidence=sum(group_counts,())
        layer=sum(c*entry[-1] for c,entry in zip(incidence,flat))
        if layer not in (k,k+1):continue
        S=sum(c*d for c,d in zip(incidence,delta))
        f=((T-layer)*dL+layer*dH)%1
        face=S==-f or bool(f and S==1-f)
        cardinality=1
        for row,(n,_,cats) in zip(group_counts,groups):
            numerator=factorial(n)
            denominator=1
            for number,(mul,_,_) in zip(row,cats):
                numerator*=mul**number;denominator*=factorial(number)
            require(numerator%denominator==0,'integer orbit cardinality')
            cardinality*=numerator//denominator
        orbits.append(dict(layer=layer,sum=S,counts=incidence,face=face,cardinality=cardinality))
        mass=m-h if layer==k else h
        uniform.append(F(mass,comb(T,layer)*low**(T-layer)*r**layer)*cardinality)
    A=[];b=[]
    for layer in (k,k+1):
        for i,entry in enumerate(flat):
            A.append([F(o['counts'][i]) if o['layer']==layer else F(0) for o in orbits])
            degree=u[entry[-1]] if layer==k else 1-u[entry[-1]]
            b.append(sizes[i]*degree)
    gauges=[[F(mul) if g==group else F(0) for g,n,mul,d,high in flat]
            for group in range(len(groups))]
    D=sum(F(m-h if layer==k else h)*(((T-layer)*dL+layer*dH)%1)*
          (1-((T-layer)*dL+layer*dH)%1) for layer in (k,k+1))
    N=T*(low*fL*(1-fL)+r*fH*(1-fH))
    require(sum(n*d*d for n,d in zip(sizes,delta))==N,'minimal norm')
    require([(n,j,[(mul,F(d),hi) for mul,d,hi in cats]) for n,j,cats in doc['groups']]==groups,'groups')
    require(list(map(F,doc['K']))==sizes and list(map(F,doc['delta']))==delta,'compressed profile')
    actual=[dict(layer=o['layer'],sum=F(o['sum']),counts=tuple(o['counts']),face=o['face'],
                 cardinality=o['cardinality']) for o in doc['orbits']]
    require(actual==orbits,'complete active orbits')
    require([[F(x) for x in row] for row in doc['A']]==A and list(map(F,doc['b']))==b,'layer margins')
    require([[F(x) for x in row] for row in doc['gauges']]==gauges,'mode gauges')
    require(list(map(F,doc['uniform']))==uniform,'uniform reference')
    require(F(doc['N'])==N and F(doc['D'])==D,'norm and arithmetic variance')
    return dict(m=m,T=T,r=r,q=q,low=low,k=k,h=h,u=u,v=v,fL=fL,fH=fH,
                groups=groups,K=sizes,delta=delta,orbits=orbits,A=A,b=b,gauges=gauges,
                N=N,D=D,uniform=uniform)


def primal(doc,witness,optimal=False):
    T=doc['T'];sizes=doc['K'];delta=doc['delta'];orbits=doc['orbits']
    weights=list(map(F,witness['weights']));potential=list(map(F,witness['potential']))
    require(len(weights)==len(orbits) and min(weights)>=0,'primal weights')
    require(len(potential)==len(sizes),'potential length')
    require(all(sum(a*w for a,w in zip(row,weights))==b for row,b in zip(doc['A'],doc['b'])),'primal margins')
    require(all(sum(g*h for g,h in zip(row,potential))==0 for row in doc['gauges']),'potential gauges')
    moment=[sum(c*h for c,h in zip(o['counts'],potential)) for o in orbits]
    image=[T*n*h-sum(w*o['counts'][i]*S for w,o,S in zip(weights,orbits,moment))
           for i,(n,h) in enumerate(zip(sizes,potential))]
    require(image==[n*d for n,d in zip(sizes,delta)],'inverse energy equation')
    E=sum(n*d*h for n,d,h in zip(sizes,delta,potential))
    require(E==F(witness['E']),'energy value')
    if optimal:
        N,D=doc['N'],doc['D'];lam=T-D/N
        require(potential==[d/lam for d in delta],'arithmetic optimal potential')
        require(E==N*N/(T*N-D),'arithmetic scalar value')
        for o,S in zip(orbits,moment):
            f=((T-o['layer'])*doc['fL']+o['layer']*doc['fH'])%1
            dual=sum(count*(T*h*h-(1-2*f)*d/lam**2-f*(1-f)/(T*lam**2))
                     for count,h,d in zip(o['counts'],potential,delta))
            cost=T*sum(count*h*h for count,h in zip(o['counts'],potential))-S*S
            require(dual>=cost,'global dual inequality')
        dual_value=F(0)
        for layer in (doc['k'],doc['k']+1):
            f=((T-layer)*doc['fL']+layer*doc['fH'])%1
            offset=0 if layer==doc['k'] else len(sizes)
            dual_value+=sum(doc['b'][offset+i]*(T*h*h-(1-2*f)*d/lam**2-f*(1-f)/(T*lam**2))
                            for i,(h,d) in enumerate(zip(potential,delta)))
        require(dual_value==E,'global dual objective')
    return E


def arithmetic_test(test,counts):
    doc=reconstruct(test['instance'],counts)
    ids=[i for i,o in enumerate(doc['orbits']) if o['face']]
    A=[[row[i] for i in ids] for row in doc['A']];b=doc['b'][:]
    for z in range(len(doc['K'])):
        A.append([doc['orbits'][i]['sum']*doc['orbits'][i]['counts'][z] for i in ids])
        b.append(doc['D']/doc['N']*doc['K'][z]*doc['delta'][z])
    require(test['face_ids']==ids,'arithmetic face')
    require([[F(x) for x in row] for row in test['joint_A']]==A and list(map(F,test['joint_b']))==b,'eigen linear system')
    solution=test['joint']
    if solution['feasible']:
        w=list(map(F,solution['weights']))
        require(len(w)==len(ids) and min(w)>=0,'eigen witness weights')
        require(all(sum(a*x for a,x in zip(row,w))==v for row,v in zip(A,b)),'eigen witness equalities')
        if 'weights' in test:primal(doc,test,optimal=True)
    else:
        y=list(map(F,solution['dual']))
        require(len(y)==len(b),'Farkas length')
        require(all(sum(yy*A[i][j] for i,yy in enumerate(y))>=0 for j in range(len(ids))),'Farkas nonnegative')
        require(sum(yy*bb for yy,bb in zip(y,b))==F(solution['dual_value'])<0,'strict Farkas value')
    return doc


def cp(row,doc):
    m,T,r,low=(doc[key] for key in ('m','T','r','low'));u,v=doc['u'],doc['v']
    expanded=[]
    for n,_,cats in doc['groups']:
        expanded.extend([[d for mul,d,hi in cats for _ in range(mul)]]*n)
    require([[F(x) for x in line] for line in row['delta']]==expanded,'expanded profile')
    bounds=[F(2*m*T)]
    for line in expanded:
        for i,d in enumerate(line):
            hi=int(i>=low)
            if u[hi]>0:bounds.append((-v[hi]-d)/u[hi])
            if u[hi]<1:bounds.append((v[hi]+d-hi)/(1-u[hi]))
    maximum=max(bounds);Q=-((-maximum.numerator)//maximum.denominator)
    require(Q==row['threshold'],'CP threshold')
    period=lcm(*(x.denominator for x in u))
    require(period==row['period'],'CP degree period')
    seeds=row['realizations']
    require(len(seeds)==2 and seeds[1]['q']-seeds[0]['q']==period,'two CP seeds')
    for seed in seeds:
        q=seed['q'];require(q>=Q and q%period==doc['q']%period,'CP residue')
        # Recheck the degree fractions independently of the constructor.
        require(all((uu*q+vv)%1==ff for uu,vv,ff in zip(u,v,(doc['fL'],doc['fH']))),'CP residue fractions')
        lower=[[u[int(i>=low)]*q+v[int(i>=low)]+d for i,d in enumerate(line)] for line in expanded]
        upper=[[q+int(i>=low)-g for i,g in enumerate(line)] for line in lower]
        require(all(g.denominator==1 and g>=0 for degrees in (lower,upper) for line in degrees for g in line),'integer seed degrees')
        require(seed['lower_degrees']==lower and seed['upper_degrees']==upper,'seed prescribed degrees')
        recount=[[[0]*m for _ in range(T)] for _ in range(2)];masses=[0,0];seen=set()
        for cell,n in seed['cells']:
            require(len(cell)==T and all(isinstance(i,int) and 0<=i<m for i in cell),'seed cell')
            require(isinstance(n,int) and n>0 and tuple(cell) not in seen,'seed multiplicity')
            seen.add(tuple(cell));layer=sum(i>=low for i in cell)
            require(layer in (doc['k'],doc['k']+1),'central seed layer')
            masses[layer-doc['k']]+=n
            for t,i in enumerate(cell):recount[layer-doc['k']][t][i]+=n
        require(recount==[lower,upper],'seed recount')
        require(masses==seed['layer_masses']==[(m-doc['h'])*q+r*(doc['k']+1-T),doc['h']*q+r*(T-doc['k'])],'seed masses')


def verify(data,dependencies=True):
    require(data['kind']=='global_minimal_selected_v1','certificate kind')
    if dependencies:
        for path,digest in data['source_sha256'].items():
            require(hashlib.sha256((ROOT/path).read_bytes()).hexdigest()==digest,'dependency hash '+path)
    require([row['name'] for row in data['cases']]==['dense_m14','vo_clone_m15','bp_clone_m33'],'selected classes')
    results=[]
    for row in data['cases']:
        doc=arithmetic_test(row,row['high_counts'])
        doc['q']=row['instance']['q']
        m,T,r,low=(doc[key] for key in ('m','T','r','low'));N,D=doc['N'],doc['D']
        require(F(row['fL'])==doc['fL'] and F(row['fH'])==doc['fH'] and doc['fL']!=doc['fH'],'strict fractions')
        p=F(r,m);beta=F(doc['h'],m);sigma=p*(1-p)
        alpha=(beta*(1-beta)/(T*sigma)-1)/(T-1)
        eta=(r*doc['fH'])%1;W=F(m*T,low*r)*eta*(1-eta)
        E0=(N-W)/(T-1)+W/(T-1+alpha)
        require(F(row['alpha'])==alpha and F(row['W'])==W and F(row['E0'])==E0,'UR reference radius')
        require(D<=N-alpha*W and 2*D<T*N,'monotone scalar lower bound')
        lower=(N+2)**2/(T*(N+2)-D)
        require(F(row['nonminimal_lower'])==lower,'all nonminimal profiles bound')
        values=[primal(doc,w,optimal=w['kind']=='arithmetic_scalar_attainer') for w in row['witnesses'] if 'E' in w]
        best=primal(doc,row['best'],optimal=row['best']['kind']=='arithmetic_scalar_attainer')
        require(best==min(values) and best<lower and row['nonminimal_excluded'],'strict global norm exclusion')
        c=T*sigma/(T*T*sigma-beta*(1-beta))
        require(F(row['c'])==c,'IG coefficient')
        K=int(low*doc['fL']+r*doc['fH'])
        minimal=[list(candidate) for candidate in combinations_with_replacement(range(max(0,K-low),min(r,K)+1),T)
                 if sum(candidate)==T*r*doc['fH']]
        require(row['minimal_profiles']==minimal,'all minimal profiles')
        require(sorted([row['high_counts']]+[a['high_counts'] for a in row['alternatives']])==minimal,'complete minimal profile coverage')
        scalar_count=int(row['joint']['feasible'])
        for alternative in row['alternatives']:
            arithmetic_test(alternative,alternative['high_counts'])
            scalar_count+=int(alternative['joint']['feasible'])
        cp(row,doc)
        results.append(dict(name=row['name'],N0=str(N),D=str(D),witness_E=str(best),
                            all_nonminimal_lower=str(lower),minimal_profiles=len(minimal),
                            arithmetic_attainers=scalar_count,nonminimal_excluded=True,
                            global_C=str(c*c*best/(2*m)) if row['joint']['feasible'] else None))
    return results


def mutations(data):
    tests=[]
    def change(name,case,path,value):
        altered=deepcopy(data);target=altered['cases'][case]
        for key in path[:-1]:target=target[key]
        target[path[-1]]=value;tests.append((name,altered))
    change('wrong_norm',0,['instance','N'],'1')
    change('negative_weight',0,['best','weights',0],'-1')
    change('wrong_potential',1,['best','potential',0],'999')
    change('wrong_UR_radius',2,['E0'],'1')
    change('wrong_global_lower',1,['nonminimal_lower'],'100')
    change('missing_minimal_profile',2,['minimal_profiles'],data['cases'][2]['minimal_profiles'][1:])
    change('bad_CP_seed',0,['realizations',0,'cells',0,1],999)
    change('false_Farkas',1,['joint','dual'],[str(-F(x)) for x in data['cases'][1]['joint']['dual']])
    results=[]
    for name,altered in tests:
        try:verify(altered,dependencies=False)
        except AssertionError as exc:results.append(dict(name=name,rejected=True,reason=str(exc)))
        else:raise AssertionError('invalid mutation accepted '+name)
    return results


def main(path):
    started=time.monotonic();data=json.loads(path.read_text())
    print(json.dumps(dict(status='PASS',cases=verify(data),invalid_mutations=mutations(data),
                          seconds=time.monotonic()-started),sort_keys=True))


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('certificate',type=Path);args=parser.parse_args()
    signal.signal(signal.SIGALRM,lambda *_: (_ for _ in ()).throw(TimeoutError('470seconds')))
    signal.alarm(470);main(args.certificate)
