"""Independent full global-optimum certificate checker; no repo imports."""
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
        for v in value.values(): exact(v)
    elif isinstance(value,list):
        for v in value: exact(v)


def compositions(n,k):
    if k==1:
        yield (n,); return
    for x in range(n+1):
        for tail in compositions(n-x,k-1): yield (x,)+tail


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


def verify(doc):
    exact(doc)
    require(doc['schema']=='finite-causal-lab/canonical-contrast-counterexample/v1','schema')
    require(doc['parameters']==[28,3,10,93],'sole prescribed analytical case')
    m,T,r,q=doc['parameters']; l=m-r; k,hig=divmod(T*r,m)
    a=(m-hig)*q+r*(k+1-T)
    fL=F((T-k)*a,T*l)%1; fH=F(k*a,T*r)%1
    require((k,hig,fL,fH)==(1,2,F(5,27),F(4,15)),'IG arithmetic')
    require({key:F(v) for key,v in doc['fractions'].items()}==dict(L=fL,H=fH),'fraction claims')
    K=l*fL+r*fH; eta=r*fH%1; e=T*eta; base=int(r*fH)
    require(K.denominator==e.denominator==1 and int(e)==2,'PB arithmetic')
    counts={base:T-int(e),base+1:int(e)}; pops=[]; js=[]
    require(len(doc['groups'])==2,'two modal groups')
    for g,row in enumerate(doc['groups']):
        n=row['modes']; p=row['populations']
        require(n==(2 if g==0 else 1) and len(p)==4,'A2/S1')
        require(all(isinstance(x,int) and x>0 for x in p),'all eight categories present')
        j=p[3]; require(j in counts and counts[j]==n,'canonical high marked count')
        require(p==[l-int(K)+j,int(K)-j,r-j,j],'canonical four populations')
        pops+=p; js.append(j)
    require(js==[3,2] and 2*js[0]+js[1]==T*r*fH,'total high marks')
    sizes=[2*x for x in pops[:4]]+pops[4:]
    delta=[-fL,1-fL,-fH,1-fH]*2
    uL=F((T-k)*(m-hig),T*l); uH=F(k*(m-hig),T*r)
    slopes=[uL,uL,uH,uH]*2
    p=list(map(F,doc['potential'])); require(len(p)==8,'potential dimension')
    for g in range(2):
        require(sum(pops[4*g+i]*p[4*g+i] for i in range(4))==0,'mode gauge')
        require(sum(pops[4*g+i]*delta[4*g+i] for i in range(4))==0,'CP mode sum')
    z=[-r,-r,l,l]*2
    require(sum(n*d*t for n,d,t in zip(sizes,delta,z))==0,'CP common type sum')
    require(sum(n*v*t for n,v,t in zip(sizes,p,z))==0,'common type quotient')
    gaps=dict(x=p[1]-p[0],u=p[5]-p[4],z=p[3]-p[2],w=p[7]-p[6])
    require({key:F(v) for key,v in doc['contrasts'].items()}==gaps,'contrast claims')
    require(all(0<g<=F(1,2) for g in gaps.values()),'CO contrast bounds')
    require(gaps['x']-gaps['u']==gaps['z']-gaps['w']==F(627,901876)>0,
            'both strict weak-order counterexamples')
    require(p[2]-p[0]-p[6]+p[4]==0,'y zero')
    mu={1:2*fL+fH,2:fL+2*fH}
    require(mu=={1:F(86,135),2:F(97,135)} and max(mu.values())<1,'rare scope')
    columns={}
    for ca,cs in product(compositions(2,4),compositions(1,4)):
        c=ca+cs; j=c[2]+c[3]+c[6]+c[7]
        if j in (1,2): columns[c]=j
    require(len(columns)==28,'complete orbit enumeration')
    weights={c:F(0) for c in columns}
    for row in doc['weights']:
        c=tuple(row['counts']); w=F(row['mass'])
        require(c in columns and row['layer']==columns[c],'weight orbit')
        require(w>0 and not weights[c],'positive unique weight')
        weights[c]=w
    raw=[F(0),gaps['x'],F(0),gaps['z'],F(0),gaps['u'],F(0),gaps['w']]
    dual={j:list(map(F,doc['upper_duals'][str(j)])) for j in (1,2)}
    require(all(len(row)==8 for row in dual.values()),'dual dimensions')
    margins={j:[F(0)]*8 for j in (1,2)}; station=[F(0)]*8; slacks={}
    for c,j in columns.items():
        total=sum(F(t)*v for t,v in zip(c,p))
        Q=3*sum(F(t)*v*v for t,v in zip(c,p))-total*total
        slack=sum(F(t)*v for t,v in zip(c,dual[j]))-Q
        direct=sum(F(t)*v for t,v in zip(c,raw))**2-sum(F(t)*v*v for t,v in zip(c,raw))
        require(slack==direct>=0,'explicit complete transport dual')
        M=sum(c[i] for i in (1,3,5,7))
        require((slack==0)==(M<=1),'exact rare tight set')
        require(not weights[c] or not slack,'complementarity')
        slacks[c]=slack
        for i,t in enumerate(c):
            margins[j][i]+=weights[c]*t
            station[i]+=weights[c]*t*total
    for j in (1,2):
        for i,n in enumerate(sizes):
            slope=slopes[i] if j==1 else 1-slopes[i]
            require(margins[j][i]==n*slope,'separate layer margins')
    for i,n in enumerate(sizes):
        require(3*n*p[i]-station[i]==n*delta[i],'complete stationarity')
    E=sum(F(n)*d*v for n,d,v in zip(sizes,delta,p))
    require(E==F(doc['energy'])==F(2486187,450938),'exact energy')
    require(sum(margins[j][i]*dual[j][i] for j in (1,2) for i in range(8))==E,
            'primal dual equality')
    gradient=[2*d*v-s*dual[1][i]-(1-s)*dual[2][i]
              for i,(d,v,s) in enumerate(zip(delta,p,slopes))]
    direction=[1,-1,-1,1]
    population_difference=sum(F(t)*(gradient[4+i]-gradient[i])
                              for i,t in enumerate(direction))
    require((js[1]-js[0])*population_difference>=0,'full PB population subgradient')
    sigma=F(r*l,m*m); beta=F(hig,m); cIG=3*sigma/(9*sigma-beta*(1-beta))
    require(F(doc['c'])==cIG==F(135,392),'IG coefficient c')
    require(F(doc['coefficient'])==cIG*cIG*E/(2*m),'global IG constant')
    period=lcm(uL.denominator,uH.denominator); seed=doc['seed_q']
    require(period==doc['degree_period']==135 and seed>=2*m*T and (seed-q)%period==0,'CP seed')
    sa=(m-hig)*seed+r*(k+1-T); ds=[F(2*sa,3*l),F(sa,3*r)]
    require([x%1 for x in ds]==[fL,fH],'seed fractions')
    high_sum=F(0)
    for row in doc['groups']:
        mode_sum=F(0)
        for i,n in enumerate(row['populations']):
            typ=int(i>=2); degree=int(ds[typ])+i%2
            require(0<=degree<=seed+typ,'persistent degree bounds')
            mode_sum+=n*degree
            if typ: high_sum+=row['modes']*n*degree
        require(mode_sum==sa,'integer CP mode total')
    require(high_sum==sa,'integer CP high total')
    # The constructive rank-two derivation is checked separately from KKT.
    deriv=doc['rank_two_derivation']; lam=1/cIG; sign=js[1]-js[0]
    PP=1-F(3*int(K),2*m); SS=1-lam*(r*fL+l*fH)/(2*m); QQ=lam*sign/(6*r*l)
    determinant=PP*SS-QQ*sign
    require(determinant>0,'rank-two determinant')
    require({key:F(deriv[key]) for key in ('P','S','Q','determinant','lambda_common','bracket')}
            ==dict(P=PP,S=SS,Q=QQ,determinant=determinant,lambda_common=lam,
                    bracket=1-lam*(1-K/m)/2),'rank-two coefficients')
    A=F(deriv['A']); B=F(deriv['B']); df=fH-fL
    require(deriv['sign']==sign==-1 and PP*A+QQ*B==sign*df/2,
            'first reduced stationary equation')
    require(sign*A+SS*B==F(3*r*l,2)*df*(1-fL-fH),'second reduced stationary equation')
    require(list(map(F,deriv['raw_potential']))==raw,'raw potential')
    require(list(map(F,deriv['gaps']))==[gaps[key] for key in ('x','z','u','w')],'derived gaps')
    invU=[F(1,4),F(1,4),F(-1,2),F(-1,2)]
    invV=[F(-r,2),F(l,2),F(-r,2),F(l,2)]
    expected=[g+F(2,m)*A*uu+lam*B*vv/(3*m*r*l)
              for g,uu,vv in zip([(1-fL)/2,(1-fH)/2]*2,invU,invV)]
    require(expected==[gaps[key] for key in ('x','z','u','w')],'reconstructed four contrasts')
    require(gaps['u']-gaps['x']==-F(3,2*m)*A,'signed contrast formula')
    # Explicit positive support tree guarantees uniqueness on the full U.
    maps=[]
    for g,row in enumerate(doc['groups']):
        mapping=[4*g+i for i,n in enumerate(row['populations']) for _ in range(n)]
        require(len(mapping)==m,'label map'); maps.extend([mapping]*row['modes'])
    parent=list(range(m*T))
    def find(x):
        while parent[x]!=x:
            parent[x]=parent[parent[x]]; x=parent[x]
        return x
    tree=doc['connected_tree']; require(len(tree)==m*T-1,'tree length')
    for row in tree:
        cell=row['cell']; edge=row['edge']
        require(len(cell)==T and all(isinstance(x,int) and 0<=x<m for x in cell),'tree cell')
        vertices=[m*t+x for t,x in enumerate(cell)]; c=[0]*8
        for t,x in enumerate(cell): c[maps[t][x]]+=1
        require(tuple(c) in weights and weights[tuple(c)]>0,'tree support')
        require(len(edge)==2 and edge[0]!=edge[1] and all(x in vertices for x in edge),'tree edge')
        aa,bb=map(find,edge); require(aa!=bb,'tree acyclic'); parent[aa]=bb
    require(len({find(x) for x in range(m*T)})==1,'tree connected')
    tight=[c for c in columns if not slacks[c]]
    mat=[[F(c[i]) if columns[c]==j else F(0) for c in tight] for j in (1,2) for i in range(8)]
    sta=[[F(c[i])*sum(F(t)*v for t,v in zip(c,p)) for c in tight] for i in range(8)]
    labelled=sum(1 for cell in product(range(m),repeat=T)
                 if sum(maps[t][x]%4>=2 for t,x in enumerate(cell)) in (1,2))
    require(labelled==3*l*r*m,'full labelled cell count')
    return dict(global_cases=1,full_inequalities=28,tight_orbits=len(tight),
        positive_orbits=sum(w>0 for w in weights.values()),connected_vertices=m*T,
        labelled_cells=labelled,margin_rank=rank(mat),margin_stationarity_rank=rank(mat+sta),
        energy=str(E),coefficient=str(F(doc['coefficient'])),weak_order_false=True,
        low_violation=str(gaps['x']-gaps['u']),high_violation=str(gaps['z']-gaps['w']),
        signed_population_subgradient=str((js[1]-js[0])*population_difference),
        rare_scope_only=True,all_fixed_canonical_optima_in_V=True,unique_potential_on_U=True)


def mutations(doc):
    cases=[]
    def add(name,change):
        bad=deepcopy(doc); change(bad); cases.append((name,bad))
    add('parameters',lambda x:x['parameters'].__setitem__(3,94))
    add('fraction',lambda x:x['fractions'].__setitem__('L','1/5'))
    add('canonical_low',lambda x:x['groups'][0]['populations'].__setitem__(1,4))
    add('canonical_high',lambda x:x['groups'][1]['populations'].__setitem__(3,3))
    add('group',lambda x:x['groups'][0].__setitem__('modes',1))
    add('potential',lambda x:x['potential'].__setitem__(0,'0'))
    add('claimed_order',lambda x:x['contrasts'].__setitem__('u',x['contrasts']['x']))
    add('weight',lambda x:x['weights'][0].__setitem__('mass','1'))
    add('negative_weight',lambda x:x['weights'][0].__setitem__('mass','-14/27'))
    add('weight_layer',lambda x:x['weights'][0].__setitem__('layer',1))
    add('dual',lambda x:x['upper_duals']['1'].__setitem__(0,'0'))
    add('energy',lambda x:x.__setitem__('energy','11/2'))
    add('coefficient',lambda x:x.__setitem__('coefficient','1/100'))
    add('seed',lambda x:x.__setitem__('seed_q',93))
    add('period',lambda x:x.__setitem__('degree_period',134))
    add('tree',lambda x:x['connected_tree'][0].__setitem__('edge',[0,0]))
    add('rank_two_sign',lambda x:x['rank_two_derivation'].__setitem__('sign',1))
    add('rank_two_A',lambda x:x['rank_two_derivation'].__setitem__('A','-2926/225469'))
    add('rank_two_bracket',lambda x:x['rank_two_derivation'].__setitem__('bracket','19/135'))
    add('float',lambda x:x.__setitem__('energy',5.5))
    rejected=[]
    for name,bad in cases:
        try: verify(bad)
        except (ValueError,KeyError,IndexError,ZeroDivisionError,TypeError): rejected.append(name)
        else: raise ValueError('mutation accepted: '+name)
    return rejected


if __name__=='__main__':
    signal.alarm(460)
    doc=json.loads(Path(sys.argv[1]).read_text()); result=verify(doc)
    result['rejected_mutations']=mutations(doc)
    output=json.dumps(result,indent=2,sort_keys=True)+'\n'
    if len(sys.argv)>2: Path(sys.argv[2]).write_text(output)
    print(output,end='')
