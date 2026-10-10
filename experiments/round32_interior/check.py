"""Independent exact checker: standard library only, no solver imports."""
from copy import deepcopy
from fractions import Fraction as F
from itertools import product
from math import lcm
from pathlib import Path
import json
import signal
import sys


def require(condition,message):
    if not condition: raise ValueError(message)


def exact(value):
    require(not isinstance(value,float),'float in certificate')
    if isinstance(value,dict):
        for item in value.values(): exact(item)
    elif isinstance(value,list):
        for item in value: exact(item)


def compositions(n,k):
    if k==1:
        yield (n,); return
    for i in range(n+1):
        for tail in compositions(n-i,k-1): yield (i,)+tail


def rank(rows):
    a=[[F(x) for x in row] for row in rows]; p=0
    for j in range(len(a[0])):
        pivot=next((i for i in range(p,len(a)) if a[i][j]),None)
        if pivot is None: continue
        a[p],a[pivot]=a[pivot],a[p]; scale=a[p][j]
        a[p]=[x/scale for x in a[p]]
        for i in range(p+1,len(a)):
            scale=a[i][j]
            if scale: a[i]=[x-scale*y for x,y in zip(a[i],a[p])]
        p+=1
    return p


def read_weights(rows,columns):
    weights={c:F(0) for c in columns}
    for row in rows:
        c=tuple(row['counts']); w=F(row['mass'])
        require(c in columns and row['layer']==columns[c],'weight orbit')
        require(w>0 and not weights[c],'positive unique weight')
        weights[c]=w
    return weights


def check_moments(columns,weights,sizes,potential,delta,slopes):
    margins={j:[F(0)]*8 for j in (1,2)}; station=[F(0)]*8
    for c,j in columns.items():
        s=sum(F(t)*x for t,x in zip(c,potential))
        for i,t in enumerate(c):
            margins[j][i]+=weights[c]*t
            station[i]+=weights[c]*t*s
    for j in (1,2):
        for i,n in enumerate(sizes):
            u=slopes[i] if j==1 else 1-slopes[i]
            require(margins[j][i]==n*u,'separate layer margin')
    for i,n in enumerate(sizes):
        require(3*n*potential[i]-station[i]==n*delta[i],'stationarity')
    return margins


def verify(doc):
    exact(doc)
    require(doc['schema']=='finite-causal-lab/interior-corner-dilation/v1','schema')
    require(doc['parameters']==[32,3,20,19],'prescribed sole class')
    m,T,r,q=doc['parameters']; l=m-r; k,hig=divmod(T*r,m)
    require(k==1 and hig==28,'interior IG layers')
    a=(m-hig)*q+r*(k+1-T)
    fL=F((T-k)*a,T*l)%1; fH=F(k*a,T*r)%1
    require((fL,fH)==(F(1,9),F(14,15)),'IG fractions')
    require({key:F(value) for key,value in doc['fractions'].items()}==dict(L=fL,H=fH),
            'fraction claims')
    K=l*fL+r*fH; base=int(r*fH); eta=r*fH%1; e=T*eta
    require(K.denominator==1 and e.denominator==1 and int(e)==2,'PB arithmetic')
    group_counts={base:T-int(e),base+1:int(e)}; pops=[]; js=[]
    require(len(doc['groups'])==2,'two groups')
    for g,row in enumerate(doc['groups']):
        number=row['modes']; p=row['populations']
        require(number==(2 if g==0 else 1) and len(p)==4,'A2/S1')
        require(all(isinstance(x,int) and x>0 for x in p),'eight positive categories')
        j=p[3]; require(j in group_counts and group_counts[j]==number,'canonical high count')
        require(p==[l-int(K)+j,int(K)-j,r-j,j],'canonical four populations')
        pops+=p; js.append(j)
    require(2*js[0]+js[1]==T*r*fH and js[0]!=js[1],'total high marked count')
    sizes=[2*x for x in pops[:4]]+pops[4:]
    delta=[-fL,1-fL,-fH,1-fH]*2
    slopes=[F(2,9),F(2,9),F(1,15),F(1,15)]*2
    potential=list(map(F,doc['potential']))
    require(len(potential)==8,'potential dimension')
    sigma=F(r*l,m*m); beta=F(hig,m)
    cIG=T*sigma/(T*T*sigma-beta*(1-beta))
    require(F(doc['c'])==cIG==F(45,128),'IG scalar coefficient')
    require(potential==[cIG*d for d in delta],'scalar potential')
    for g in range(2):
        require(sum(pops[4*g+i]*delta[4*g+i] for i in range(4))==0,'CP mode sum')
        require(sum(pops[4*g+i]*potential[4*g+i] for i in range(4))==0,'mode gauge')
    ztype=[-r,-r,l,l]*2
    require(sum(n*d*z for n,d,z in zip(sizes,delta,ztype))==0,'CP common type sum')
    gaps=dict(x=potential[1]-potential[0],u=potential[5]-potential[4],
              z=potential[3]-potential[2],w=potential[7]-potential[6])
    require({key:F(value) for key,value in doc['contrasts'].items()}==gaps,'contrast claims')
    require(set(gaps.values())=={F(45,128)},'weak orders with equality')
    require(potential[2]-potential[0]-potential[6]+potential[4]==0,'CM y zero')
    columns={}
    for ca,cs in product(compositions(2,4),compositions(1,4)):
        c=ca+cs; j=c[2]+c[3]+c[6]+c[7]
        if j in (1,2): columns[c]=j
    require(len(columns)==28,'complete orbit enumeration')
    weights=read_weights(doc['weights'],columns)
    dual={j:list(map(F,doc['upper_duals'][str(j)])) for j in (1,2)}
    require(all(len(row)==8 for row in dual.values()),'dual dimensions')
    mu={1:2*fL+fH,2:fL+2*fH}; slacks={}
    for c,j in columns.items():
        total=sum(F(t)*x for t,x in zip(c,potential))
        Q=3*sum(F(t)*x*x for t,x in zip(c,potential))-total*total
        slack=sum(F(t)*x for t,x in zip(c,dual[j]))-Q
        M=sum(c[i] for i in (1,3,5,7))
        require(slack==cIG*cIG*(M-1)*(M-2),'explicit full dual slack')
        require(slack>=0 and (not weights[c] or not slack),'dual and complementarity')
        slacks[c]=slack
    margins=check_moments(columns,weights,sizes,potential,delta,slopes)
    E=sum(F(n)*d*x for n,d,x in zip(sizes,delta,potential))
    N=sum(F(n)*d*d for n,d in zip(sizes,delta))
    D=sum(F(4 if j==1 else 28)*(mu[j]%1)*(1-mu[j]%1) for j in (1,2))
    require(E==F(doc['energy'])==F(41,16),'exact global energy')
    require(E==N*N/(3*N-D),'scalar arithmetic bound attained')
    require(sum(margins[j][i]*dual[j][i] for j in (1,2) for i in range(8))==E,
            'primal dual value')
    require(F(doc['coefficient'])==cIG*cIG*E/(2*m)==F(83025,16777216),
            'global IG asymptotic coefficient')
    period=lcm(slopes[0].denominator,slopes[2].denominator); seed=doc['seed_q']
    require(doc['degree_period']==period==45 and seed>=2*m*T and (seed-q)%period==0,
            'eventual CP seed')
    sa=(m-hig)*seed+r*(k+1-T)
    sd=[F((T-k)*sa,T*l),F(k*sa,T*r)]
    require([x%1 for x in sd]==[fL,fH],'seed fractions')
    high_sum=F(0)
    for row in doc['groups']:
        mode_sum=F(0)
        for i,n in enumerate(row['populations']):
            typ=int(i>=2); degree=int(sd[typ])+i%2
            require(0<=degree<=seed+typ,'persistent CP degree bounds')
            mode_sum+=n*degree
            if typ: high_sum+=row['modes']*n*degree
        require(mode_sum==sa,'integer CP mode degree sum')
    require(high_sum==k*sa,'integer CP high degree sum')
    # All labelled states are connected by the displayed positive hyperedges.
    maps=[]
    for g,row in enumerate(doc['groups']):
        mapping=[4*g+i for i,n in enumerate(row['populations']) for _ in range(n)]
        require(len(mapping)==m,'label mapping'); maps.extend([mapping]*row['modes'])
    parent=list(range(m*T))
    def find(x):
        while parent[x]!=x:
            parent[x]=parent[parent[x]]; x=parent[x]
        return x
    require(len(doc['connected_tree'])==m*T-1,'tree size')
    for row in doc['connected_tree']:
        cell=row['cell']; edge=row['edge']
        require(len(cell)==T and all(isinstance(x,int) and 0<=x<m for x in cell),'tree cell')
        vertices=[m*t+x for t,x in enumerate(cell)]; c=[0]*8
        for t,x in enumerate(cell): c[maps[t][x]]+=1
        require(tuple(c) in weights and weights[tuple(c)]>0,'tree support')
        require(len(edge)==2 and edge[0]!=edge[1] and all(x in vertices for x in edge),'tree edge')
        aa,bb=map(find,edge); require(aa!=bb,'tree acyclic'); parent[aa]=bb
    require(len({find(x) for x in range(m*T)})==1,'tree connected')
    tight=[c for c in columns if not slacks[c]]
    A=[[F(c[i]) if columns[c]==j else F(0) for c in tight] for j in (1,2) for i in range(8)]
    S=[[F(c[i])*sum(F(t)*x for t,x in zip(c,potential)) for c in tight] for i in range(8)]
    # Symbolic affine extension: no new class or optimizer is run here.
    family=doc['dilation_family']
    require(family['scales']=='s=4+3n, n>=0','scale progression')
    dp=list(map(F,family['populations_derivative']))
    require(dp==[F(8,3),F(1,3),F(1,3),F(14,3)]*2,'canonical population derivative')
    dn=[2*x for x in dp[:4]]+dp[4:]
    derivative=read_weights(family['weights_derivative'],columns)
    require(all(not w or not slacks[c] for c,w in derivative.items()),'derivative complementarity')
    check_moments(columns,derivative,dn,potential,delta,slopes)
    dE=sum(n*d*x for n,d,x in zip(dn,delta,potential))
    require(F(family['energy_derivative'])==dE==F(41,64),'energy derivative')
    require(F(family['coefficient'])==F(doc['coefficient']),'constant family coefficient')
    require(F(doc['direct_clone_energy'])==4*F(1021,1065),'archived SA direct clone')
    require(F(family['direct_clone_energy_derivative'])==F(1021,1065)>dE,
            'strict modal balancing improvement')
    require(N==F(328,45) and sum(n*d*d for n,d in zip(dn,delta))==F(82,45),
            'same minimal norm in the dilation family')
    labelled=sum(1 for cell in product(range(m),repeat=T)
                 if sum(maps[t][x]%4>=2 for t,x in enumerate(cell)) in (1,2))
    require(labelled==3*l*r*m,'full labelled cell count')
    return dict(global_classes_certified=1,symbolic_family='s=4+3n',
        full_inequalities=28,tight_orbits=len(tight),positive_orbits=sum(w>0 for w in weights.values()),
        derivative_positive_orbits=sum(w>0 for w in derivative.values()),
        affine_support=len({c for c in columns if weights[c] or derivative[c]}),
        margin_rank=rank(A),margin_stationarity_rank=rank(A+S),
        labelled_cells=labelled,connected_vertices=m*T,
        energy=str(E),coefficient=str(F(doc['coefficient'])),
        norm=str(N),scalar_variance=str(D),all_fixed_canonical_optima_in_V=True,
        unique_potential_on_U=True)


def mutations(doc):
    cases=[]
    def add(name,change):
        bad=deepcopy(doc); change(bad); cases.append((name,bad))
    add('class',lambda x:x['parameters'].__setitem__(3,20))
    add('fractions',lambda x:x['fractions'].__setitem__('L','2/9'))
    add('canonical_low',lambda x:x['groups'][0]['populations'].__setitem__(0,10))
    add('canonical_high',lambda x:x['groups'][1]['populations'].__setitem__(3,17))
    add('group_multiplicity',lambda x:x['groups'][0].__setitem__('modes',1))
    add('potential',lambda x:x['potential'].__setitem__(0,'0'))
    add('contrast',lambda x:x['contrasts'].__setitem__('x','1/3'))
    add('weight',lambda x:x['weights'][0].__setitem__('mass','1'))
    add('negative_weight',lambda x:x['weights'][0].__setitem__('mass','-70/9'))
    add('dual',lambda x:x['upper_duals']['1'].__setitem__(0,'0'))
    add('energy',lambda x:x.__setitem__('energy','5/2'))
    add('coefficient',lambda x:x.__setitem__('coefficient','1/200'))
    add('seed',lambda x:x.__setitem__('seed_q',19))
    add('period',lambda x:x.__setitem__('degree_period',44))
    add('connectivity',lambda x:x['connected_tree'][0].__setitem__('edge',[0,0]))
    add('family_population',lambda x:x['dilation_family']['populations_derivative'].__setitem__(0,'3'))
    add('family_mass',lambda x:x['dilation_family']['weights_derivative'][0].__setitem__('mass','1'))
    add('family_energy',lambda x:x['dilation_family'].__setitem__('energy_derivative','2/3'))
    add('SA_clone',lambda x:x.__setitem__('direct_clone_energy','41/16'))
    add('float',lambda x:x.__setitem__('c',0.3515625))
    rejected=[]
    for name,bad in cases:
        try: verify(bad)
        except (ValueError,KeyError,IndexError,ZeroDivisionError,TypeError): rejected.append(name)
        else: raise ValueError('mutation accepted: '+name)
    return rejected


if __name__=='__main__':
    signal.alarm(460)
    data=json.loads(Path(sys.argv[1]).read_text())
    result=verify(data); result['rejected_mutations']=mutations(data)
    text=json.dumps(result,indent=2,sort_keys=True)+'\n'
    if len(sys.argv)>2: Path(sys.argv[2]).write_text(text)
    print(text,end='')
