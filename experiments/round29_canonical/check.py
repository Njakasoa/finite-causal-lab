"""Independent Fraction checker; no constructor, LP or discovery imports."""
from fractions import Fraction as F
from itertools import product, permutations
from math import lcm
from pathlib import Path
import copy,json,signal,sys


def scalar(x):return F(x)
def dot(a,b):return sum(F(x)*F(y)for x,y in zip(a,b))
def rank(rows):
    a=[[F(x)for x in row]for row in rows]
    if not a:return 0
    p=0
    for j in range(len(a[0])):
        pivot=next((i for i in range(p,len(a))if a[i][j]),None)
        if pivot is None:continue
        a[p],a[pivot]=a[pivot],a[p];v=a[p][j]
        for i in range(p+1,len(a)):
            if not a[i][j]:continue
            ratio=a[i][j]/v
            a[i]=[x-ratio*y for x,y in zip(a[i],a[p])]
        p+=1
        if p==len(a):break
    return p


def determinant(a):
    n=len(a);out=F(0)
    for p in permutations(range(n)):
        inversions=sum(p[i]>p[j]for i in range(n)for j in range(i+1,n))
        term=F((-1)**inversions)
        for i,j in enumerate(p):term*=F(a[i][j])
        out+=term
    return out


def all_columns(layer,marked=None):
    out=set()
    for a,b,c in product(range(4),repeat=3):
        row=[0]*8;row[a]+=1;row[b]+=1;row[4+c]+=1
        if sum(row[i]for i in (2,3,6,7))!=layer:continue
        if marked is not None and sum(row[i]for i in (1,3,5,7))not in marked:continue
        out.add(tuple(row))
    return out

BASIS=[[0,0,0,0,0],[1,0,0,0,0],[0,1,0,0,0],[0,1,1,0,0],
       [0,0,0,0,0],[0,0,0,1,0],[0,0,0,0,0],[0,0,0,0,1]]


def check_case(case,expected):
    doc=case['instance'];m,T,r,q=[doc[z]for z in ('m','T','r','q')]
    assert (m,T,r,q)==expected and T==3
    l=m-r;k,h=divmod(T*r,m);assert k==1 and h>0
    a=(m-h)*q+r*(k+1-T)
    dH=F(k*a,T*r);dL=F((T-k)*a,T*l);fH=dH%1;fL=dL%1
    assert case['fractions']==dict(H=str(fH),L=str(fL))
    uH=F(k*(m-h),T*r);uL=F((T-k)*(m-h),T*l)
    Kmark=r*fH+l*fL;J=T*r*fH;assert Kmark.denominator==J.denominator==1
    sizes=[];charges=[];multipliers=[];maps=[];marks=[]
    assert len(doc['groups'])==2
    for g,group in enumerate(doc['groups']):
        number,_,cats=group;assert number==(2 if g==0 else 1) and len(cats)==4
        counts=[row[0]for row in cats];assert min(counts)>0
        j=counts[3];assert j in (int(r*fH),int(r*fH)+1)
        assert counts==[l-(int(Kmark)-j),int(Kmark)-j,r-j,j]
        assert [row[2]for row in cats]==[False,False,True,True]
        expected_delta=[-fL,1-fL,-fH,1-fH]
        assert list(map(F,(row[1]for row in cats)))==expected_delta
        assert dot(counts,expected_delta)==0
        sizes+=counts;charges+=expected_delta;multipliers += [number*x for x in counts]
        mapping=[4*g+i for i,n in enumerate(counts)for _ in range(n)]
        maps += [mapping]*number;marks += [j]*number
    assert sum(marks)==J
    assert list(map(F,doc['K']))==list(map(F,multipliers))
    assert list(map(F,doc['delta']))==charges
    hpot=list(map(F,case['potential']));weights=list(map(F,case['weights']))
    assert len(hpot)==8 and len(weights)==28 and min(weights)>=0
    for g in range(2):assert dot(sizes[4*g:4*g+4],hpot[4*g:4*g+4])==0
    assert sum(K*x*(-r if i%4<2 else l)for i,(K,x)in enumerate(zip(multipliers,hpot)))==0
    N=sum(K*d*d for K,d in zip(multipliers,charges))
    assert N==F(doc['N'])==T*(r*fH*(1-fH)+l*fL*(1-fL))
    E=dot([K*d for K,d in zip(multipliers,charges)],hpot);assert E==F(case['energy'])>0
    orbits=doc['orbits'];assert len(orbits)==28
    lookup={tuple(o['counts']):i for i,o in enumerate(orbits)};assert len(lookup)==28
    assert set(lookup)==all_columns(1)|all_columns(2)
    targets=[];rows=[]
    for layer in (1,2):
        for i in range(8):
            u=uL if i%4<2 else uH
            targets.append(multipliers[i]*(u if layer==1 else 1-u))
            rows.append([F(o['counts'][i])if o['layer']==layer else F(0)for o in orbits])
    assert [[F(x)for x in row]for row in doc['A']]==rows
    assert list(map(F,doc['b']))==targets
    assert [dot(row,weights)for row in rows]==targets
    costs=[]
    for o in orbits:
        c=o['counts'];assert o['layer']==sum(c[i]for i in (2,3,6,7))
        costs.append(T*dot(c,[x*x for x in hpot])-dot(c,hpot)**2)
    dual=list(map(F,case['dual']));assert len(dual)==16
    slacks=[sum(row[i]*y for row,y in zip(rows,dual))-costs[i]for i in range(28)]
    assert min(slacks)>=0 and slacks==list(map(F,case['slacks']))
    assert dot(targets,dual)==E and dot(weights,costs)==E
    assert all(w*s==0 for w,s in zip(weights,slacks))
    for i in range(8):
        assert T*multipliers[i]*hpot[i]-sum(w*o['counts'][i]*dot(o['counts'],hpot)for w,o in zip(weights,orbits))==multipliers[i]*charges[i]
    low=[hpot[1]-hpot[0],hpot[5]-hpot[4]];high=[hpot[3]-hpot[2],hpot[7]-hpot[6]]
    assert low==list(map(F,case['low_contrasts'])) and high==list(map(F,case['high_contrasts']))
    if m==14:assert low[1]-low[0]==high[1]-high[0]==F(57,40246)
    else:assert low[0]==low[1]==high[0]==high[1]==F(10,27)
    cardinality=[0]*28;cell_index={};label_cells=[]
    for cell in product(range(m),repeat=T):
        counts=[0]*8
        for t,state in enumerate(cell):counts[maps[t][state]]+=1
        index=lookup.get(tuple(counts))
        if index is None:continue
        cardinality[index]+=1;cell_index[cell]=index;label_cells.append(cell)
    assert len(label_cells)==3*l*r*m
    assert cardinality==[o['cardinality']for o in orbits]
    degrees=[[F(0)]*(m*T)for _ in range(2)];lap_h=[F(0)]*(m*T)
    for cell in label_cells:
        i=cell_index[cell];layer=orbits[i]['layer'];w=weights[i]/cardinality[i]
        values=[hpot[maps[t][s]]for t,s in enumerate(cell)];S=sum(values)
        for t,s in enumerate(cell):
            vertex=m*t+s;degrees[layer-1][vertex]+=w;lap_h[vertex]+=w*(T*values[t]-S)
    for t in range(T):
        for s in range(m):
            cat=maps[t][s];u=uL if cat%4<2 else uH
            assert degrees[0][m*t+s]==u and degrees[1][m*t+s]==1-u
            assert lap_h[m*t+s]==charges[cat]
    tree=case['connected_tree'];assert len(tree)==m*T-1
    adjacency=[[]for _ in range(m*T)]
    for item in tree:
        a,b=item['edge'];cell=tuple(item['cell']);assert 0<=a<m*T and 0<=b<m*T
        assert a!=b and cell in cell_index and weights[cell_index[cell]]>0
        vertices=[m*t+s for t,s in enumerate(cell)];assert a in vertices and b in vertices
        adjacency[a].append(b);adjacency[b].append(a)
    seen={0};stack=[0]
    while stack:
        for v in adjacency[stack.pop()]:
            if v not in seen:seen.add(v);stack.append(v)
    assert len(seen)==m*T
    period=lcm(uH.denominator,uL.denominator);seed=case['seed_q']
    assert case['degree_period']==period and seed>=2*m*T and (seed-q)%period==0
    aseed=(m-h)*seed+r*(k+1-T)
    dhseed=F(k*aseed,T*r);dlseed=F((T-k)*aseed,T*l)
    total_high=F(0)
    for number,_,cats in doc['groups']:
        mode_sum=F(0)
        for pop,delta,high_side in cats:
            degree=(dhseed if high_side else dlseed)+F(delta)
            assert degree.denominator==1 and 0<=degree<=seed+int(high_side)
            mode_sum+=pop*degree
            if high_side:total_high+=number*pop*degree
        assert mode_sum==aseed
    assert total_high==k*aseed and 0<uL<1 and 0<uH<1
    sigma=F(r*l,m*m);beta=F(h,m);c=T*sigma/(T*T*sigma-beta*(1-beta))
    assert c==F(case['c']) and F(case['coefficient'])==c*c*E/(2*m)
    return dict(parameters=list(expected),energy=str(E),coefficient=case['coefficient'],
       positive_orbits=sum(w>0 for w in weights),label_cells=len(label_cells),
       unique_dual=True,contrasts_equal=(low[0]==low[1]and high[0]==high[1]))


def quadratic(cols,direction):
    projected=[[dot(col,[row[i]for row in BASIS])for i in range(5)]for col in cols]
    return [[sum(F(d)*p[i]*p[j]for d,p in zip(direction,projected))for j in range(5)]for i in range(5)]


def check_obstruction(ob,cases):
    assert ob['parameters']==[9,3,4,6]and ob['layer']==1
    cols=ob['columns'];assert len(cols)==14 and set(map(tuple,cols))==all_columns(1)
    A=list(map(list,zip(*cols)));assert rank(A)==6
    assert ob['basis']==BASIS
    b=list(map(F,ob['margins']));assert b==list(map(F,cases[0]['instance']['b'][:8]))
    w=list(map(F,ob['positive_weights']));D=list(map(F,ob['direction']));support=ob['support']
    assert len(w)==len(D)==14 and len(set(support))==7
    assert {i for i,x in enumerate(w)if x>0}==set(support)and min(w)>=0
    assert rank([[row[i]for i in support]for row in A])==6
    assert any(D)and all(not x or i in support for i,x in enumerate(D))
    assert [dot(row,w)for row in A]==b and all(dot(row,D)==0 for row in A)
    h=list(map(F,ob['raw_potential']));sums=[dot(col,h)for col in cols]
    assert len(set(sums))==14 and sums==list(map(F,ob['projection_sums']))
    projected=list(map(F,ob['projected_potential']));shift=F(ob['projected_shift'])
    assert all(dot(c,projected)==S+shift for c,S in zip(cols,sums)) and shift==F(-34,15)
    sizes=[row[0]for group in cases[0]['instance']['groups']for row in group[2]]
    for g in range(2):assert dot(sizes[4*g:4*g+4],projected[4*g:4*g+4])==0
    K=list(map(F,cases[0]['instance']['K']));z=[-4,-4,5,5]*2
    assert sum(k*x*t for k,x,t in zip(K,projected,z))==0
    dual=list(map(F,ob['lower_dual']));slacks=[S*S-dot(col,dual)for col,S in zip(cols,sums)]
    assert slacks==list(map(F,ob['slacks']))and min(slacks)>=0
    projected_dual=list(map(F,ob['projected_dual']))
    assert [dot(c,projected)**2-dot(c,projected_dual)for c in cols]==slacks
    assert {i for i,s in enumerate(slacks)if s==0}==set(support)
    assert min(s for s in slacks if s)>0 and dot(b,dual)==dot(w,[S*S for S in sums])
    lo=max(-x/d for x,d in zip(w,D)if d>0);hi=min(-x/d for x,d in zip(w,D)if d<0)
    assert [lo,hi]==list(map(F,ob['parameter_interval']))==[F(-1,5),F(1,5)]
    for t in (lo,hi):assert min(x+t*d for x,d in zip(w,D))==0
    M=quadratic(cols,D);assert M==[[F(x)for x in row]for row in ob['quadratic_matrix']]
    wanted=[[F(0)]*5 for _ in range(5)]
    wanted[0][1]=wanted[1][0]=wanted[2][3]=wanted[3][2]=F(-1)
    assert M==wanted and rank(M)==4
    indices=ob['determinant_indices'];minor=[[M[i][j]for j in indices]for i in indices]
    assert determinant(minor)==F(ob['determinant'])==1
    return dict(columns=14,active=7,distinct_projections=14,quadratic_rank=4,minimum_strict_slack=str(min(s for s in slacks if s)))


def check_strata(strata):
    assert set(strata)=={'1_rare','2_rare','1_dense','2_dense'}
    for name,item in strata.items():
        layer=int(name[0]);marked=(0,1)if name.endswith('rare')else (2,3)
        cols=item['columns'];assert set(map(tuple,cols))==all_columns(layer,marked)and len(cols)==7
        A=list(map(list,zip(*cols)));assert rank(A)==6
        kernel=item['kernel'];assert len(kernel)==1
        D=list(map(F,kernel[0]));assert any(D)and all(dot(row,D)==0 for row in A)
        M=quadratic(cols,D);assert [M]==[[[F(x)for x in row]for row in a]for a in item['matrices']]
        p,q=[list(map(F,row))for row in item['factors']]
        assert M==[[(p[i]*q[j]+q[i]*p[j])/2 for j in range(5)]for i in range(5)]
    return dict(strata=4,columns=28,one_dimensional_margin_kernels=4)


def exact_types(value):
    assert not isinstance(value,float),'float in exact certificate'
    if isinstance(value,dict):
        for item in value.values():exact_types(item)
    elif isinstance(value,list):
        for item in value:exact_types(item)


def check(doc):
    exact_types(doc)
    assert doc['schema']=='finite-causal/canonical-two-group-v1'and len(doc['cases'])==2
    results=[check_case(case,params)for case,params in zip(doc['cases'],[(9,3,4,6),(14,3,5,93)])]
    return dict(status='PASS',cases=results,obstruction=check_obstruction(doc['obstruction'],doc['cases']),
       conditional_factor_theorem=check_strata(doc['extreme_mark_strata']))


def mutations(doc):
    alterations=[('energy',lambda x:x['cases'][1].__setitem__('energy','1')),
       ('potential',lambda x:x['cases'][1]['potential'].__setitem__(0,'0')),
       ('negative_weight',lambda x:x['cases'][1]['weights'].__setitem__(0,'-1')),
       ('energy_dual',lambda x:x['cases'][1]['dual'].__setitem__(0,'0')),
       ('fraction',lambda x:x['cases'][1]['fractions'].__setitem__('H','1/2')),
       ('period',lambda x:x['cases'][1].__setitem__('degree_period',1)),
       ('tree',lambda x:x['cases'][1]['connected_tree'][0].__setitem__('edge',[0,0])),
       ('contrasts',lambda x:x['cases'][1]['low_contrasts'].__setitem__(0,'1')),
       ('coefficient',lambda x:x['cases'][1].__setitem__('coefficient','1')),
       ('missing_orbit',lambda x:x['cases'][1]['instance']['orbits'].pop()),
       ('circuit',lambda x:x['obstruction']['direction'].__setitem__(0,'17')),
       ('raw_potential',lambda x:x['obstruction']['raw_potential'].__setitem__(1,'5')),
       ('quadratic',lambda x:x['obstruction']['quadratic_matrix'][0].__setitem__(1,'0')),
       ('transport_dual',lambda x:x['obstruction']['lower_dual'].__setitem__(0,'999')),
       ('factor',lambda x:x['extreme_mark_strata']['1_rare']['factors'][0].__setitem__(0,'3')),
       ('kernel',lambda x:x['extreme_mark_strata']['2_dense']['kernel'][0].__setitem__(0,'999')),
       ('support_interval',lambda x:x['obstruction']['parameter_interval'].__setitem__(0,'0')),
       ('projected_potential',lambda x:x['obstruction']['projected_potential'].__setitem__(0,'0'))]
    rejected=[]
    for name,alter in alterations:
        changed=copy.deepcopy(doc);alter(changed)
        try:check(changed)
        except (AssertionError,ValueError,IndexError,KeyError,ZeroDivisionError):rejected.append(name)
        else:raise AssertionError('accepted mutation '+name)
    return rejected

if __name__=='__main__':
    signal.alarm(460);doc=json.loads(Path(sys.argv[1]).read_text());report=check(doc)
    report['rejected_mutations']=mutations(doc)
    result=json.dumps(report,indent=2,sort_keys=True)+'\n'
    if len(sys.argv)>2:Path(sys.argv[2]).write_text(result)
    else:print(result,end='')
