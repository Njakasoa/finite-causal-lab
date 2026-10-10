"""Independent Fraction verifier: no builder, optimizer or old checker imports."""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd,lcm
from pathlib import Path
import copy,json,signal,sys


def require(ok,message):
    if not ok:raise AssertionError(message)


def no_float(value):
    require(not isinstance(value,float),'floating certificate value')
    if isinstance(value,dict):
        for v in value.values():no_float(v)
    if isinstance(value,list):
        for v in value:no_float(v)


def reduce(A):
    tab=[list(map(F,row))for row in A];piv=[];p=0
    for j in range(len(tab[0])):
        z=next((z for z in range(p,len(tab))if tab[z][j]),None)
        if z is None:continue
        tab[p],tab[z]=tab[z],tab[p];v=tab[p][j];tab[p]=[a/v for a in tab[p]]
        for z in range(len(tab)):
            if z!=p:
                v=tab[z][j];tab[z]=[a-v*b for a,b in zip(tab[z],tab[p])]
        piv.append(j);p+=1
        if p==len(tab):break
    return tab[:p],piv


def rank(A):return len(reduce(A)[1])


def kernel(A):
    rows,piv=reduce(A);out=[]
    for j in range(len(A[0])):
        if j in piv:continue
        v=[F(0)]*len(A[0]);v[j]=F(1)
        for row,p in zip(rows,piv):v[p]=-row[j]
        out.append(v)
    return out


def primitive(v):
    den=lcm(*(a.denominator for a in v));v=[int(a*den)for a in v]
    divisor=gcd(*v);v=[a//divisor for a in v]
    if next(a for a in v if a)<0:v=[-a for a in v]
    return v


def columns(layer,marked=(0,1,2,3)):
    values=set()
    for states in product(range(4),repeat=3):
        if sum(s>=2 for s in states)!=layer or sum(s%2 for s in states)not in marked:continue
        counts=[0]*8
        counts[states[0]]+=1;counts[states[1]]+=1;counts[4+states[2]]+=1
        values.add(tuple(counts))
    return sorted(values)


BASIS=[[0,0,0,0,0],[1,0,0,0,0],[0,1,0,0,0],[0,1,1,0,0],
       [0,0,0,0,0],[0,0,0,1,0],[0,0,0,0,0],[0,0,0,0,1]]


def moment_matrix(cols,direction):
    linear=[[sum(c*b[j]for c,b in zip(col,BASIS))for j in range(5)]for col in cols]
    return [[sum(F(d)*v[i]*v[j]for d,v in zip(direction,linear))for j in range(5)]for i in range(5)]


def factor_matrix(a,b):return [[F(a[i]*b[j]+b[i]*a[j])for j in range(5)]for i in range(5)]


def verify_circuits(cert):
    counts=[]
    for layer in (1,2):
        doc=cert[str(layer)];cols=columns(layer,(1,2))
        require(doc['columns']==list(map(list,cols)),'central columns')
        A=list(map(list,zip(*cols)));require(rank(A)==doc['margin_rank']==6,'central rank')
        expected=[]
        for size in range(2,8):
            for support in combinations(range(10),size):
                ker=kernel([[row[j]for j in support]for row in A])
                if len(ker)!=1 or not all(ker[0]):continue
                direction=[F(0)]*10
                for j,v in zip(support,primitive(ker[0])):direction[j]=F(v)
                M=moment_matrix(cols,direction)
                expected.append((list(support),direction,M,rank(M)))
        require(len(expected)==len(doc['circuits'])==12,'complete circuit enumeration')
        for actual,(support,direction,M,r)in zip(doc['circuits'],expected):
            require(actual['support']==support,'circuit support')
            require(list(map(F,actual['direction']))==direction,'primitive circuit')
            require([list(map(F,row))for row in actual['matrix']]==M,'circuit form')
            require(actual['quadratic_rank']==r,'circuit rank')
        require(sorted(c[-1]for c in expected)==[2]*8+[4]*4,'rank distribution')
        counts.append(len(expected))
    lower=cert['1'];cols=columns(1,(1,2))
    factors=[([1,0,0,0,0],[0,0,1,-1,0]),([0,0,1,0,0],[1,0,0,-1,0]),
      ([1,0,0,0,0],[-1,1,1,0,0]),([1,0,0,0,0],[0,1,1,0,-1]),
      ([0,0,0,1,0],[1,0,-1,0,0]),([1,0,0,0,0],[-1,1,0,1,0]),
      ([1,0,0,0,0],[0,1,0,1,-1]),([1,0,0,0,0],[1,0,0,0,-1])]
    actual=[c for c in lower['circuits']if c['quadratic_rank']==2]
    require([moment_matrix(cols,c['direction'])for c in actual]==[factor_matrix(a,b)for a,b in factors],
            'eight rational factors')
    # The four missing-point slacks are the exact domination identities.
    identities=[(5,2,4,1,[0,0,0,1,0],[1,0,-1,0,0]),
      (6,2,4,0,[0,0,1,0,0],[1,0,0,-1,0]),
      (0,2,4,6,[0,0,1,0,0],[1,0,0,-1,0]),
      (1,2,4,5,[0,0,0,1,0],[1,0,-1,0,0])]
    for missing,a,b,c,left,right in identities:
        require(cols[missing]==tuple(v+w-z for v,w,z in zip(cols[a],cols[b],cols[c])),
                'missing-point affine identity')
        direction=[F(0)]*10
        for j,v in ((missing,1),(a,-1),(b,-1),(c,1)):direction[j]+=v
        require(moment_matrix(cols,direction)==factor_matrix(left,right),'domination slack form')
    return sum(counts)


def verify_case(case):
    doc=case['instance'];m,T,r,q=[doc[k]for k in ('m','T','r','q')]
    require(T==3 and (m,T,r,q)in ((7,3,3,5),(11,3,4,26)),'authorized case')
    l=m-r;k,h=divmod(T*r,m);a=(m-h)*q+r*(k+1-T)
    fH=F(k*a,T*r)%1;fL=F((T-k)*a,T*l)%1
    marked_total=l*fL+r*fH;require(marked_total.denominator==1,'integer marked total')
    floor_high=(r*fH).numerator//(r*fH).denominator
    excess=T*(r*fH-floor_high);require(excess.denominator==1 and excess in (1,2),'noncommensurable two groups')
    double_high=floor_high+(1 if excess==2 else 0)
    singleton_high=floor_high+(1 if excess==1 else 0)
    canonical_high=[double_high,singleton_high]
    K=[];delta=[];maps=[];groups=doc['groups']
    require([g[0]for g in groups]==[2,1],'group sizes')
    for g,(number,_,cats)in enumerate(groups):
        require(len(cats)==4 and all(n>0 for n,d,high in cats),'positive categories')
        high_count=canonical_high[g];low_count=int(marked_total)-high_count
        require([cat[0]for cat in cats]==[l-low_count,low_count,r-high_count,high_count],
                'canonical PB populations')
        mapping=[]
        for i,(n,d,high)in enumerate(cats):
            require(high==(i>=2) and F(d)==(i%2)-(fH if high else fL),'category charges')
            K.append(number*n);delta.append(F(d));mapping += [4*g+i]*n
        require(len(mapping)==m,'per-mode population');maps += [mapping]*number
    require(K==doc['K'] and delta==list(map(F,doc['delta'])),'profile data')
    require(2*canonical_high[0]+canonical_high[1]==T*r*fH,'total high marks')
    potential=list(map(F,case['potential']));weights=list(map(F,case['weights']))
    require(case['fractions']==dict(H=str(fH),L=str(fL)),'archived fractions')
    require(list(map(F,case['low_contrasts']))==[potential[1]-potential[0],potential[5]-potential[4]],'low contrasts')
    require(list(map(F,case['high_contrasts']))==[potential[3]-potential[2],potential[7]-potential[6]],'high contrasts')
    dual=list(map(F,case['dual']));orbits=doc['orbits']
    require({(o['layer'],tuple(o['counts']))for o in orbits}==
            {(j,c)for j in (1,2)for c in columns(j)},'all orbit inequalities')
    A=[];b=[];cost=[]
    uH=F(k*(m-h),T*r);uL=F((T-k)*(m-h),T*l)
    for j in (1,2):
        for i in range(8):
            A.append([F(o['counts'][i])if o['layer']==j else F(0)for o in orbits])
            u=uH if i%4>=2 else uL;b.append(K[i]*(u if j==1 else 1-u))
    require(A==[list(map(F,row))for row in doc['A']]and b==list(map(F,doc['b'])),'separate layer margins')
    require(min(weights)>=0 and [sum(a*w for a,w in zip(row,weights))for row in A]==b,'primal margins')
    for g,(number,_,cats)in enumerate(groups):
        require(sum(n*potential[4*g+i]for i,(n,d,high)in enumerate(cats))==0,'mode gauge')
    require(sum(K[i]*potential[i]*(-r if i%4<2 else l)for i in range(8))==0,'type orthogonality')
    for o in orbits:
        c=o['counts'];cost.append(T*sum(n*p*p for n,p in zip(c,potential))-sum(n*p for n,p in zip(c,potential))**2)
    slacks=[sum(row[i]*y for row,y in zip(A,dual))-cost[i]for i in range(len(orbits))]
    require(slacks==list(map(F,case['slacks']))and min(slacks)>=0,'global dual')
    require(all(not w*s for w,s in zip(weights,slacks)),'complementarity')
    station=[T*K[i]*potential[i]-sum(w*o['counts'][i]*sum(n*p for n,p in zip(o['counts'],potential))
             for o,w in zip(orbits,weights))for i in range(8)]
    require(station==[n*d for n,d in zip(K,delta)],'inverse equation')
    E=sum(n*d*p for n,d,p in zip(K,delta,potential))
    require(E==F(case['energy'])==sum(v*y for v,y in zip(b,dual)),'exact energy')
    sigma=F(r*l,m*m);beta=F(h,m);c=T*sigma/(T*T*sigma-beta*(1-beta))
    require(c==F(case['c']) and c*c*E/(2*m)==F(case['coefficient']),'IG coefficient')
    require(case['degree_period']==lcm(uH.denominator,uL.denominator),'CP period')
    seed=case['seed_q'];require(seed>=2*m*T and (seed-q)%case['degree_period']==0,'CP threshold')
    a0=(m-h)*seed+r*(k+1-T)
    for d,maximum in ((F((T-k)*a0,T*l),seed),(F(k*a0,T*r),seed+1)):
        require(0<=d.numerator//d.denominator and -((-d.numerator)//d.denominator)<=maximum,'degree bounds')
    # Independent labelled lift and a connectivity check establish uniqueness of h.
    lookup={tuple(o['counts']):i for i,o in enumerate(orbits)};cards=[0]*len(orbits)
    cells=[];graph=[set()for _ in range(m*T)]
    for cell in product(range(m),repeat=T):
        counts=[0]*8
        for t,s in enumerate(cell):counts[maps[t][s]]+=1
        i=lookup.get(tuple(counts))
        if i is None:continue
        cards[i]+=1;cells.append((cell,i))
    require(cards==[o['cardinality']for o in orbits],'uniform orbit cardinality')
    margins={(j,t,s):F(0)for j in (1,2)for t in range(T)for s in range(m)}
    row_sums=[F(0)]*(m*T)
    for cell,i in cells:
        mass=weights[i]/cards[i];o=orbits[i];S=sum(potential[maps[t][s]]for t,s in enumerate(cell))
        vertices=[m*t+s for t,s in enumerate(cell)]
        for t,s in enumerate(cell):margins[(o['layer'],t,s)]+=mass;row_sums[m*t+s]+=mass*S
        if mass:
            for v in vertices:graph[v].update(vertices)
    for t in range(T):
        for s in range(m):
            i=maps[t][s];u=uH if i%4>=2 else uL
            require(margins[(1,t,s)]==u and margins[(2,t,s)]==1-u,'labelled margins')
            require(T*potential[i]-row_sums[m*t+s]==delta[i],'labelled inverse equation')
    seen={0};queue=[0]
    for v in queue:
        for z in graph[v]-seen:seen.add(z);queue.append(z)
    require(len(seen)==m*T,'connected optimum')
    return len(cells)


def verify_edge(edge,case):
    cols=columns(1,(1,2));allcols=columns(1);require(edge['central_columns']==list(map(list,cols))and
        edge['all_columns']==list(map(list,allcols)),'edge columns')
    weights=list(map(F,edge['weights']));direction=list(map(F,edge['direction']))
    selected=edge['support'];require({i for i,w in enumerate(weights)if w}==set(selected),'edge support')
    A=list(map(list,zip(*cols)))
    require(rank([[row[j]for j in selected]for row in A])==len(selected)-1==6,'edge dimension')
    require([sum(v*w for v,w in zip(row,weights))for row in A]==list(map(F,edge['margins']))==
            list(map(F,case['instance']['b'][:8])),'genuine canonical margins')
    require(all(sum(v*d for v,d in zip(row,direction))==0 for row in A),'edge direction')
    require(all(not d or i in selected for i,d in enumerate(direction)),'edge supported direction')
    interval=[max(-w/d for w,d in zip(weights,direction)if d>0),min(-w/d for w,d in zip(weights,direction)if d<0)]
    require(interval==list(map(F,edge['parameter_interval']))and interval[0]<0<interval[1],'maximal edge')
    M=moment_matrix(cols,direction);require(M==[list(map(F,row))for row in edge['quadratic_matrix']]and rank(M)==4,'irreducible edge form')
    point=list(map(F,edge['point']));potential=list(map(F,edge['raw_potential']))
    require(potential==[sum(a*b for a,b in zip(row,point))for row in BASIS],'five coordinates')
    require(all(point[i]>0 for i in (0,2,3,4)),'positive contrasts')
    sums=[sum(c*p for c,p in zip(col,potential))for col in allcols]
    require(sums==list(map(F,edge['projection_sums']))and len(set(sums))==14,'distinct projections')
    dual=list(map(F,edge['lower_dual']))
    slacks=[s*s-sum(c*p for c,p in zip(col,dual))for col,s in zip(allcols,sums)]
    require(slacks==list(map(F,edge['slacks']))and min(slacks)>=0,'curved exposure')
    require({allcols[i]for i,s in enumerate(slacks)if not s}=={cols[j]for j in selected},'strict outside edge')
    dual=list(map(F,edge['global_lower_dual']));h=list(map(F,case['potential']))
    slacks=[sum(c*p for c,p in zip(col,h))**2-sum(c*p for c,p in zip(col,dual))for col in allcols]
    require(slacks==list(map(F,edge['global_slacks']))and min(slacks)>=0,'active global face dual')
    require({allcols[i]for i,s in enumerate(slacks)if not s}==set(cols),'exact central global face')


def check(cert):
    no_float(cert);require(cert['schema']=='finite-causal/central-circuits-v1','schema')
    circuits=verify_circuits(cert['central'])
    labelled=sum(verify_case(case)for case in cert['cases'])
    require(len(cert['cases'])==2,'two cases only');verify_edge(cert['edge'],cert['cases'][0])
    return dict(central_circuits=circuits,irreducible_circuits=8,global_cases=2,
                labelled_cells=labelled,global_inequalities=56,active_edge_support=7)


def mutations(cert):
    edits=[lambda d:d['cases'][0].__setitem__('energy','0'),
      lambda d:d['cases'][1]['potential'].__setitem__(0,'0'),
      lambda d:d['cases'][0]['weights'].__setitem__(0,'-1'),
      lambda d:d['cases'][1]['dual'].__setitem__(0,'1000'),
      lambda d:d['cases'][0]['instance']['b'].__setitem__(0,'0'),
      lambda d:d['cases'][1].__setitem__('seed_q',0),
      lambda d:d['cases'][0]['instance']['groups'][0][2][0].__setitem__(0,2),
      lambda d:d['cases'][1]['low_contrasts'].__setitem__(0,'0'),
      lambda d:d['central']['1']['circuits'].pop(),
      lambda d:d['central']['2']['circuits'][0].__setitem__('quadratic_rank',4),
      lambda d:d['edge']['direction'].__setitem__(0,'0'),
      lambda d:d['edge']['weights'].__setitem__(0,'0'),
      lambda d:d['edge']['point'].__setitem__(1,'0'),
      lambda d:d['edge']['global_slacks'].__setitem__(0,'-1')]
    for edit in edits:
        altered=copy.deepcopy(cert);edit(altered)
        try:check(altered)
        except (AssertionError,ValueError,KeyError,ZeroDivisionError):continue
        raise AssertionError('accepted certificate mutation')
    return len(edits)


if __name__=='__main__':
    signal.alarm(460);cert=json.loads(Path(sys.argv[1]).read_text());result=check(cert)
    result['rejected_mutations']=mutations(cert)
    output=json.dumps(result,sort_keys=True)+'\n'
    if len(sys.argv)>2:Path(sys.argv[2]).write_text(output)
    print(output,end='')
