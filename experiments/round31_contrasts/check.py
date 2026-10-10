"""Independent Fraction checker: no constructor, solver, or repository import."""
from copy import deepcopy
from fractions import Fraction as F
from itertools import product
from math import comb, lcm
from pathlib import Path
import json
import signal
import sys


def require(condition, message):
    if not condition:
        raise ValueError(message)


def exact(value):
    require(not isinstance(value, float), 'floating value')
    if isinstance(value, dict):
        for v in value.values(): exact(v)
    elif isinstance(value, list):
        for v in value: exact(v)


def compositions(total, length):
    if length == 1:
        yield (total,)
        return
    for first in range(total+1):
        for tail in compositions(total-first, length-1):
            yield (first,)+tail


def matrix_rank(rows):
    rows=[[F(x) for x in row] for row in rows]
    p=0
    for j in range(len(rows[0])):
        pivot=next((i for i in range(p,len(rows)) if rows[i][j]),None)
        if pivot is None: continue
        rows[p],rows[pivot]=rows[pivot],rows[p]
        scale=rows[p][j]; rows[p]=[x/scale for x in rows[p]]
        for i in range(p+1,len(rows)):
            scale=rows[i][j]
            if scale: rows[i]=[x-scale*y for x,y in zip(rows[i],rows[p])]
        p+=1
    return p


def verify(doc):
    exact(doc)
    require(doc['schema']=='finite-causal-lab/global-contrast-order/v1', 'schema')
    m,T,r,q = doc['parameters']; l=m-r
    require(T==3 and 0<r<m, 'T3 parameters')
    k,hig=divmod(T*r,m)
    require(k==1 and hig>0, 'two interior layers')
    a=(m-hig)*q+r*(k+1-T)
    fL=F((T-k)*a,T*l)%1; fH=F(k*a,T*r)%1
    require(0<fL<1 and 0<fH<1, 'positive fractions')
    require(F(doc['fractions']['L'])==fL and F(doc['fractions']['H'])==fH,
            'IG fractions')
    K=l*fL+r*fH; eta=r*fH%1
    require(K.denominator==1 and 0<eta<1, 'canonical arithmetic')
    e=T*eta; require(e.denominator==1 and int(e) in (1,2), 'group multiplicities')
    base=int(r*fH)
    group_counts={base:T-int(e),base+1:int(e)}
    pops=[]; js=[]
    require(len(doc['groups'])==2, 'two groups')
    for g,row in enumerate(doc['groups']):
        n=row['modes']; p=row['populations']
        require(n==(2 if g==0 else 1) and len(p)==4, 'A2/S1')
        require(all(isinstance(x,int) and x>0 for x in p), 'eight positive categories')
        j=p[3]
        require(j in group_counts and group_counts[j]==n, 'canonical high counts')
        expected=[l-int(K)+j,int(K)-j,r-j,j]
        require(p==expected, 'canonical category populations')
        pops.extend(p); js.append(j)
    require(js[0]!=js[1] and 2*js[0]+js[1]==T*r*fH,
            'total high marked and opposite groups')
    sizes=[2*x for x in pops[:4]]+pops[4:]
    delta=[-fL,1-fL,-fH,1-fH]*2
    uL=F((T-k)*(m-hig),T*l); uH=F(k*(m-hig),T*r)
    u=[uL,uL,uH,uH]*2
    h=list(map(F,doc['potential']))
    require(len(h)==8, 'eight potentials')
    for g in range(2):
        require(sum(pops[4*g+i]*h[4*g+i] for i in range(4))==0, 'mode gauge')
        require(sum(pops[4*g+i]*delta[4*g+i] for i in range(4))==0, 'CP mode sum')
    ztype=[-r,-r,l,l]*2
    require(sum(n*d*z for n,d,z in zip(sizes,delta,ztype))==0, 'CP type sum')
    require(sum(n*x*z for n,x,z in zip(sizes,h,ztype))==0, 'common type eigenvector')
    gaps=dict(x=h[1]-h[0],u=h[5]-h[4],z=h[3]-h[2],w=h[7]-h[6])
    require({key:F(v) for key,v in doc['contrasts'].items()}==gaps, 'contrast claims')
    require(all(0<=gap<=F(1,T-1) for gap in gaps.values()), 'global contrast bounds')
    require(gaps['x']==gaps['u'] and gaps['z']==gaps['w'], 'certified equalities')
    require(gaps['x']>gaps['z'], 'non-scalar contrast order')
    columns={}
    for arow,srow in product(compositions(2,4),compositions(1,4)):
        counts=arow+srow; layer=counts[2]+counts[3]+counts[6]+counts[7]
        if layer in (1,2): columns[counts]=layer
    require(len(columns)==28, 'complete 28 orbits')
    weights={c:F(0) for c in columns}
    for row in doc['weights']:
        c=tuple(row['counts']); mass=F(row['mass'])
        require(c in columns and row['layer']==columns[c], 'weight orbit')
        require(mass>0 and not weights[c], 'positive unique weight')
        weights[c]=mass
    require(all(sum(c[i] for i in (1,3,5,7)) in (1,2)
                for c,w in weights.items() if w), 'central optimal support')
    dual={j:list(map(F,doc['upper_duals'][str(j)])) for j in (1,2)}
    require(all(len(v)==8 for v in dual.values()), 'dual dimensions')
    margins={j:[F(0)]*8 for j in (1,2)}
    station=[F(0)]*8
    residual={j:[F(0)]*8 for j in (1,2)}
    slacks={}; tight=0
    for c,layer in columns.items():
        s=sum(F(t)*x for t,x in zip(c,h))
        cost=T*sum(F(t)*x*x for t,x in zip(c,h))-s*s
        slack=sum(F(t)*x for t,x in zip(c,dual[layer]))-cost
        require(slack>=0, 'full transport dual')
        require(not weights[c] or not slack, 'complementarity')
        slacks[c]=slack; tight+=int(not slack)
        for i,t in enumerate(c):
            margins[layer][i]+=weights[c]*t
            station[i]+=weights[c]*t*s
            residual[layer][i]+=weights[c]*t*(s-h[i])
    for layer in (1,2):
        for i,n in enumerate(sizes):
            slope=u[i] if layer==1 else 1-u[i]
            require(margins[layer][i]==n*slope, 'separate layer margin')
    for i,n in enumerate(sizes):
        require(T*n*h[i]-station[i]==n*delta[i], 'full stationarity')
    E=sum(F(n)*d*x for n,d,x in zip(sizes,delta,h))
    require(F(doc['energy'])==E, 'energy')
    require(sum(margins[j][i]*dual[j][i] for j in (1,2) for i in range(8))==E,
            'primal/dual value')
    sigma=F(r*l,m*m); beta=F(hig,m)
    cIG=T*sigma/(T*T*sigma-beta*(1-beta))
    require(F(doc['c'])==cIG and F(doc['coefficient'])==cIG*cIG*E/(2*m),
            'global coefficient')
    period=lcm(uL.denominator,uH.denominator)
    seed=doc['seed_q']
    require(doc['degree_period']==period and seed>=2*m*T and (seed-q)%period==0,
            'eventual CP seed and period')
    seed_a=(m-hig)*seed+r*(k+1-T)
    seed_d=[F((T-k)*seed_a,T*l),F(k*seed_a,T*r)]
    require(seed_d[0]%1==fL and seed_d[1]%1==fH, 'seed fractions')
    high_sum=F(0)
    for g,row in enumerate(doc['groups']):
        degree_sum=F(0)
        for i,pop in enumerate(row['populations']):
            typ=int(i>=2); mark=i%2
            degree=int(seed_d[typ])+mark
            require(0<=degree<=seed+typ, 'persistent degree bound')
            degree_sum+=pop*degree
            if typ: high_sum+=row['modes']*pop*degree
        require(degree_sum==seed_a, 'integer mode degree sum')
    require(high_sum==k*seed_a, 'integer total high degree sum')
    # Conditional residual means: the stationarity identity and each layer's
    # antitone inequality are independently evaluated from the primal.
    residual_gaps={}
    for g in range(2):
        for typ in range(2):
            i=4*g+2*typ; diff=F(0)
            per_layer=[]
            for layer in (1,2):
                slope=u[i] if layer==1 else 1-u[i]
                require(slope>0, 'control has two positive slopes')
                mean0=residual[layer][i]/(sizes[i]*slope)
                mean1=residual[layer][i+1]/(sizes[i+1]*slope)
                require(mean1<=mean0, 'within-type residual antitone means')
                per_layer.append(mean1-mean0)
                diff+=slope*(mean1-mean0)
            require((T-1)*(h[i+1]-h[i])==1+diff, 'contrast stationarity identity')
            residual_gaps[str((g,typ))]=dict(total=diff,layers=per_layer)
    layerwise_differences={}
    for typ in range(2):
        differences=[residual_gaps[str((0,typ))]['layers'][j]
                     -residual_gaps[str((1,typ))]['layers'][j] for j in range(2)]
        require(differences[0]>0 and differences[1]<0,
                'layerwise residual-order obstruction')
        slope=u[2*typ]
        require(slope*differences[0]+(1-slope)*differences[1]==0,
                'cancellation across layers')
        layerwise_differences['H' if typ else 'L']=differences
    tight_columns=[c for c in columns if not slacks[c]]
    margin_matrix=[[F(c[i]) if columns[c]==j else F(0) for c in tight_columns]
                   for j in (1,2) for i in range(8)]
    station_matrix=[[F(c[i])*sum(F(t)*x for t,x in zip(c,h)) for c in tight_columns]
                    for i in range(8)]
    margin_rank=matrix_rank(margin_matrix)
    full_rank=matrix_rank(margin_matrix+station_matrix)
    require(margin_rank==12 and full_rank==len(tight_columns)==15,
            'unique invariant optimal coupling')
    # PB only orders the full population subgradient, including LP multipliers.
    pop_gradient=[2*d*x-u[i]*dual[1][i]-(1-u[i])*dual[2][i]
                  for i,(d,x) in enumerate(zip(delta,h))]
    evec=(1,-1,-1,1)
    population_derivative=[sum(evec[i]*pop_gradient[4*g+i] for i in range(4))
                           for g in range(2)]
    sign=js[1]-js[0]
    pb_gap=sign*(population_derivative[1]-population_derivative[0])
    require(pb_gap>0, 'strict PB subgradient inequality in this control')
    # Explicit labelled connectivity makes the optimal potential unique on U.
    maps=[]
    for g,row in enumerate(doc['groups']):
        mapping=[4*g+i for i,pop in enumerate(row['populations']) for _ in range(pop)]
        require(len(mapping)==m, 'label mapping')
        maps.extend([mapping]*row['modes'])
    parent=list(range(m*T))
    def find(a):
        while parent[a]!=a:
            parent[a]=parent[parent[a]]; a=parent[a]
        return a
    def join(a,b): parent[find(a)]=find(b)
    tree=doc['connected_tree']
    require(len(tree)==m*T-1, 'tree size')
    for row in tree:
        cell=row['cell']; edge=row['edge']
        require(len(cell)==T and all(isinstance(s,int) and 0<=s<m for s in cell),
                'tree cell')
        counts=[0]*8
        vertices=[m*t+s for t,s in enumerate(cell)]
        for t,s in enumerate(cell): counts[maps[t][s]]+=1
        require(tuple(counts) in weights and weights[tuple(counts)]>0, 'tree support')
        require(len(edge)==2 and edge[0]!=edge[1] and all(v in vertices for v in edge),
                'tree edge')
        require(find(edge[0])!=find(edge[1]), 'tree acyclic')
        join(*edge)
    require(len({find(i) for i in range(m*T)})==1, 'tree connected')
    # Count all labelled cells of the two layers, without trusting cardinalities.
    labelled_cells=0
    for cell in product(range(m),repeat=T):
        cats=[maps[t][s] for t,s in enumerate(cell)]
        layer=sum(cat%4>=2 for cat in cats)
        if layer in (1,2): labelled_cells+=1
    require(labelled_cells==3*l*r*m, 'labelled layer count')
    return dict(global_cases=1,full_inequalities=len(columns),tight_orbits=tight,
                positive_orbits=sum(w>0 for w in weights.values()),
                labelled_cells=labelled_cells,connected_vertices=m*T,
                energy=str(E),coefficient=str(F(doc['coefficient'])),
                residual_gaps=residual_gaps,pb_subgradient_gap=pb_gap,
                layerwise_differences=layerwise_differences,
                margin_rank=margin_rank,stationarity_rank=full_rank,
                unique_invariant_optimal_coupling=True)


def mutation_checks(doc):
    mutations=[]
    def add(name, mutate):
        bad=deepcopy(doc); mutate(bad); mutations.append((name,bad))
    add('memory',lambda d:d['parameters'].__setitem__(0,23))
    add('high_states',lambda d:d['parameters'].__setitem__(2,7))
    add('residue',lambda d:d['parameters'].__setitem__(3,30))
    add('fraction',lambda d:d['fractions'].__setitem__('L','1/21'))
    add('group_size',lambda d:d['groups'][0].__setitem__('modes',1))
    add('canonical_population',lambda d:d['groups'][0]['populations'].__setitem__(0,12))
    add('contrast_claim',lambda d:d['contrasts'].__setitem__('x','0'))
    add('potential',lambda d:d['potential'].__setitem__(1,str(F(d['potential'][1])+1)))
    add('negative_mass',lambda d:d['weights'][0].__setitem__('mass','-1'))
    add('layer',lambda d:d['weights'][0].__setitem__('layer',3-d['weights'][0]['layer']))
    add('dual',lambda d:d['upper_duals']['1'].__setitem__(0,str(F(d['upper_duals']['1'][0])-1)))
    add('energy',lambda d:d.__setitem__('energy',str(F(d['energy'])+1)))
    add('coefficient',lambda d:d.__setitem__('coefficient','0'))
    add('seed',lambda d:d.__setitem__('seed_q',29))
    add('period',lambda d:d.__setitem__('degree_period',21))
    add('tree',lambda d:d['connected_tree'][0].__setitem__('edge',[0,0]))
    rejected=[]
    for name,bad in mutations:
        try: verify(bad)
        except (ValueError,KeyError,IndexError,TypeError,ZeroDivisionError):
            rejected.append(name)
        else: raise ValueError('accepted mutation '+name)
    return rejected


if __name__=='__main__':
    signal.alarm(460)
    doc=json.loads(Path(sys.argv[1]).read_text())
    result=verify(doc)
    rejected=mutation_checks(doc)
    result.update(rejected_mutations=len(rejected),mutation_names=rejected)
    payload=json.dumps(result,default=str,indent=2,sort_keys=True)+'\n'
    if len(sys.argv)>2: Path(sys.argv[2]).write_text(payload)
    print(payload,end='')
