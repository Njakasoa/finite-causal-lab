"""Independent exhaustive circuit/moment/exposure checker; standard library only."""
from collections import Counter
from copy import deepcopy
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, lcm
from pathlib import Path
import hashlib
import json
import signal
import sys
import time


def require(ok,message):
    if not ok: raise ValueError(message)


def exact(value):
    require(not isinstance(value,float),'floating data')
    if isinstance(value,dict):
        for item in value.values(): exact(item)
    elif isinstance(value,list):
        for item in value: exact(item)


def compositions(n,k):
    if k==1:
        yield (n,); return
    for a in range(n+1):
        for tail in compositions(n-a,k-1): yield (a,)+tail


def rref(rows):
    a=[[F(x) for x in row] for row in rows]; pivots=[]
    for j in range(len(a[0])):
        pos=next((i for i in range(len(pivots),len(a)) if a[i][j]),None)
        if pos is None: continue
        k=len(pivots); a[k],a[pos]=a[pos],a[k]; scale=a[k][j]
        a[k]=[v/scale for v in a[k]]
        for i in range(len(a)):
            if i==k or not a[i][j]: continue
            scale=a[i][j]; a[i]=[v-scale*w for v,w in zip(a[i],a[k])]
        pivots.append(j)
        if len(pivots)==len(a): break
    return a,pivots


def rank(rows): return len(rref(rows)[1])


def primitive(vector):
    den=lcm(*(v.denominator for v in vector))
    integers=[int(v*den) for v in vector]; common=0
    for v in integers: common=gcd(common,abs(v))
    require(common>0,'zero dependence')
    integers=[v//common for v in integers]
    if next(v for v in integers if v)<0: integers=[-v for v in integers]
    return tuple(integers)


def columns(j):
    return sorted(a+s for a,s in product(compositions(2,4),compositions(1,4))
                  if a[2]+a[3]+s[2]+s[3]==j)


def exhaustive(cols):
    """All minimal dependencies have at most rank+1 columns.

    A subset containing an already verified smaller circuit is not minimal.
    All other subsets are reduced over Q, including the independent ones.
    """
    rr=rank(list(zip(*cols))); require(rr==6,'full margin rank six')
    answer={}; supports=[]; visited=0; pruned=0; reduced=0
    for size in range(1,rr+2):
        for support in combinations(range(len(cols)),size):
            visited+=1; ss=frozenset(support)
            if any(old<=ss for old in supports): pruned+=1; continue
            reduced+=1
            a,pivots=rref([[cols[k][i] for k in support] for i in range(8)])
            if len(pivots)==size: continue
            require(len(pivots)==size-1,'unpruned nonminimal dependence')
            free=next(i for i in range(size) if i not in pivots)
            vec=[F(0)]*size; vec[free]=1
            for row,pivot in zip(a,pivots): vec[pivot]=-row[free]
            require(all(vec),'unpruned dependence with smaller support')
            local=primitive(vec); full=[0]*len(cols)
            for i,v in zip(support,local): full[i]=v
            answer[support]=tuple(full); supports.append(ss)
    return answer,dict(subsets=visited,pruned=pruned,rational_reductions=reduced)


def zero(): return [[F(0) for _ in range(5)] for _ in range(5)]


def addterm(matrix,i,j,value):
    value=F(value)
    if i==j: matrix[i][i]+=value
    else: matrix[i][j]+=value/2; matrix[j][i]+=value/2


def linear_sum(c): return (c[1],c[2]+c[3],c[3],c[5],c[7])


def moment(cols,direction):
    result=zero()
    for c,d in zip(cols,direction):
        v=linear_sum(c)
        for i in range(5):
            for j in range(5): result[i][j]+=d*v[i]*v[j]
    return result


def swap_types(c): return c[2:4]+c[0:2]+c[6:8]+c[4:6]


def normalize_column(c,j): return swap_types(c) if j==2 else c


def cube_coordinates(c): return (c[1],c[3],c[5])


def line_coordinates(c): return (c[1],c[7])


def family(cols,support,j):
    normalized=[normalize_column(cols[i],j) for i in support]
    cube=[c for c in normalized if not c[6] and not c[7]]
    line=[c for c in normalized if c[6]+c[7]]
    if not line: return 'cube'
    if not cube: return 'line'
    require(len(line)==2,'mixed line pair')
    pairs=[line_coordinates(c) for c in line]
    require(pairs[0][1]==pairs[1][1] and pairs[0][0]!=pairs[1][0],'mixed pair geometry')
    if len(cube)==2:
        c0,c1=map(cube_coordinates,cube)
        require(c0[0]!=c1[0] and c0[1:]==c1[1:],'mixed I edge')
        return 'mixed_edge'
    require(len(cube)==4,'mixed tetrahedron size')
    fibres=[cube_coordinates(c)[1:] for c in cube]
    require(set(fibres)==set(product(range(2),repeat=2)),'one point per fibre')
    return 'mixed_tetrahedron'


def reduced_cost(c):
    """Pair-product cost modulo the SAME linear margin terms on both blocks."""
    a=zero()
    if not c[6] and not c[7]:
        I,J,K=cube_coordinates(c)
        addterm(a,0,2,I*J); addterm(a,0,3,I*K); addterm(a,2,3,J*K)
    else:
        n,L=line_coordinates(c)
        addterm(a,0,0,int(n==2)); addterm(a,0,1,-n); addterm(a,0,4,n*L)
    return a


def cost_identity(c):
    v=linear_sum(c); lhs=[[F(a*b,2) for b in v] for a in v]
    values=((0,0,0,0,0),(1,0,0,0,0),(0,1,0,0,0),(0,1,1,0,0),
            (0,0,0,0,0),(0,0,0,1,0),(0,0,0,0,0),(0,0,0,0,1))
    for n,w in zip(c,values):
        for i in range(5):
            for j in range(5): lhs[i][j]-=F(n*w[i]*w[j],2)
    rhs=reduced_cost(c); addterm(rhs,0,1,c[1]); addterm(rhs,1,3,c[5])
    require(lhs==rhs,'pair-product cost modulo margins')


def multiply(matrix,scalar): return [[scalar*x for x in row] for row in matrix]


def boundary(matrix,source,target):
    """Substitute source=target; target=None means source=0."""
    result=zero()
    for i in range(5):
        for j in range(5):
            a=target if i==source else i; b=target if j==source else j
            if a is not None and b is not None: result[a][b]+=matrix[i][j]
    return result


def has_factor(matrix,index):
    return all(not matrix[i][j] for i in range(5) for j in range(5)
               if i!=index and j!=index)


FIBRES=((0,0),(1,0),(0,1),(1,1))


def interpolation(motif):
    D=motif[0]-motif[1]-motif[2]+motif[3]
    require(D!=0,'tetrahedral determinant')
    rows=[[1,I,J,K] for I,(J,K) in zip(motif,FIBRES)]
    outputs=[]
    for coefficient in range(3):
        rhs=[(I*J,I*K,J*K)[coefficient] for I,(J,K) in zip(motif,FIBRES)]
        a,pivots=rref([row+[value] for row,value in zip(rows,rhs)])
        require(pivots==[0,1,2,3],'nonsingular interpolation')
        outputs.append([row[-1] for row in a])
    pi=tuple(row[1] for row in outputs)
    expected=(F(motif[3]-motif[1],D),F(motif[3]-motif[2],D),F(1,D))
    require(pi==expected,'exact interpolating fibre threshold')
    slacks=[]
    for I,(J,K) in zip(motif,FIBRES):
        threshold=(J,K,0)
        slacks.append(tuple((p-t if I else t-p) for p,t in zip(pi,threshold)))
    return D,pi,slacks


def exposure():
    eligible=[]; excluded=[]; parity=[]
    for motif in product(range(2),repeat=4):
        D=motif[0]-motif[1]-motif[2]+motif[3]
        if not D: continue
        interpolation(motif)
        if abs(D)==2: parity.append(''.join(map(str,motif)))
        violations=[]
        for low,(J,K) in enumerate(FIBRES):
            for high,(JJ,KK) in enumerate(FIBRES):
                if J<=JJ and K<=KK and (J,K)!=(JJ,KK):
                    if motif[low]==0 and motif[high]==1:
                        violations.append(((J,K),(JJ,KK)))
        if violations:
            # t_high-t_low=(JJ-J)*xz+(KK-K)*xu>0 for x,z,u>0.
            excluded.append(dict(motif=''.join(map(str,motif)),witness=violations[0]))
        else: eligible.append(''.join(map(str,motif)))
    require(eligible==['1000','1110'],'the only positive eligible tetrahedral motifs')
    require(set(parity)=={'0110','1001'} and len(excluded)==8,'parity/nonmonotone motifs')
    require(interpolation((1,0,0,0))[2]==[(0,0,1),(1,0,-1),(0,1,-1),(1,1,-1)],
            '1000 complementary slacks')
    require(interpolation((1,1,1,0))[2]==[(1,1,-1),(0,1,-1),(1,0,-1),(0,0,1)],
            '1110 complementary slacks')
    # Both sets of slacks are nonnegative iff zu<=xz and zu<=xu.
    # Strict positivity x,z,u makes this x>=u and x>=z.
    # Convex line identity excludes the nonadjacent pair when x>0.
    for L in range(2):
        costs=[]
        for n in range(3):
            c=(2-n,n,0,0,0,0,1-L,L); costs.append(reduced_cost(c))
        difference=[[costs[0][i][j]+costs[2][i][j]-2*costs[1][i][j]
                     for j in range(5)] for i in range(5)]
        want=zero(); want[0][0]=1
        require(difference==want,'line convexity x squared')
    return dict(tetrahedral_motifs=10,positive_eligible_motifs=eligible,
                parity_motifs=parity,nonmonotone_exclusions=excluded,
                strict_exposure_requires='x>=max(z,u)',nonadjacent_pair_requires='x=0')


def cube_five_origin(points):
    """Exact feasibility of the fibre inequalities with a,b>=0,a+b=1.

    A point I=1 requires pi>=aJ+bK, and I=0 requires the opposite.
    Eliminating pi and setting a=t,b=1-t gives rational bounds on t.
    An empty interval proves that the original cone is only a=b=0.
    """
    lo=F(0); hi=F(1)
    for I,J,K in points:
        if I!=1: continue
        for II,JJ,KK in points:
            if II!=0: continue
            aa=J-JJ; bb=K-KK; slope=aa-bb
            if slope>0: hi=min(hi,F(-bb,slope))
            elif slope<0: lo=max(lo,F(-bb,slope))
            elif bb>0: return True
    return lo>hi


def verify(doc,expected):
    exact(doc)
    require(doc['schema']=='finite-causal-lab/full-three-round-circuits/v1','schema')
    require(len(doc['layers'])==2,'two layers')
    summaries=[]; parity_total=0
    for j,row in enumerate(doc['layers'],1):
        cols=columns(j)
        require(row['layer']==j and row['columns']==[list(c) for c in cols],'complete ordered columns')
        expected_circuits,statistics=expected[j]
        found={}; families=Counter(); ranks=Counter(); sizes=Counter(); parity_count=0
        normalized=[normalize_column(c,j) for c in cols]
        for c in normalized: cost_identity(c)
        for item in row['circuits']:
            support=tuple(item['support']); d=tuple(item['direction'])
            require(support in expected_circuits and support not in found,'circuit support/exhaustivity')
            require(d==expected_circuits[support],'primitive oriented exact kernel')
            require(all(sum(v*c[i] for c,v in zip(cols,d))==0 for i in range(8)),'eight null margins')
            mat=moment(cols,d)
            require([[F(x) for x in rr] for rr in item['matrix']]==mat,'full moment matrix')
            rr=rank(mat); require(item['rank']==rr,'moment rank')
            ff=family(cols,support,j); require(item['family']==ff,'family geometry')
            normalized_moment=moment(normalized,d)
            if j==2:
                # (x',y',z',u',w')=(z,-y,x,w,u), modulo null margins.
                indices=(2,1,0,4,3); signs=(1,-1,1,1,1)
                transformed=zero()
                for a in range(5):
                    for b in range(5):
                        transformed[indices[a]][indices[b]]+=signs[a]*signs[b]*normalized_moment[a][b]
                require(mat==transformed,'complete layer-two substitution')
            reduced=zero()
            for c,v in zip(normalized,d):
                cost=reduced_cost(c)
                for a in range(5):
                    for b in range(5): reduced[a][b]+=2*v*cost[a][b]
            require(normalized_moment==reduced,'circuit reduced cost identity')
            cube=[(c,v) for c,v in zip(normalized,d) if v and not c[6] and not c[7]]
            line=[(c,v) for c,v in zip(normalized,d) if v and c[6]+c[7]]
            if ff in ('line','mixed_edge'):
                require(has_factor(normalized_moment,0),'x factor for line and mixed edge')
            if ff=='cube':
                require((len(support),rr) in ((4,2),(5,3)),'cube circuit classification')
                if len(support)==5:
                    points=[cube_coordinates(c) for c,v in cube]
                    require(cube_five_origin(points),'five-cube forces xz=xu=0')
                    require(normalized_moment[2][3]!=0,'remaining zu coefficient nonzero')
            if ff=='mixed_tetrahedron':
                assignment={cube_coordinates(c)[1:]:cube_coordinates(c)[0] for c,v in cube}
                motif=tuple(assignment[f] for f in FIBRES); D,pi,slacks=interpolation(motif)
                if abs(D)==2: parity_count+=1
                C=sum(v*c[1] for c,v in cube); require(C!=0,'nonzero transferred I moment')
                pair=sorted(line_coordinates(c) for c,v in line); (n0,L),(n1,LL)=pair
                require(L==LL and n1>n0,'tetra line pair')
                epsilon=F(int(n1==2)-int(n0==2),n1-n0)
                want=zero(); addterm(want,0,2,pi[0]); addterm(want,0,3,pi[1]); addterm(want,2,3,pi[2])
                addterm(want,0,1,1); addterm(want,0,4,-L); addterm(want,0,0,-epsilon)
                require(normalized_moment==multiply(want,2*C),'exact mixed tetrahedron formula')
                # Factorization after any zero axis, including the parity motifs.
                require(has_factor(boundary(want,0,None),2),'x zero leaves zu')
                require(has_factor(boundary(want,2,None),0),'z zero leaves x factor')
                require(has_factor(boundary(want,3,None),0),'u zero leaves x factor')
                if motif in ((1,0,0,0),(1,1,1,0)):
                    require(has_factor(boundary(want,2,0),0),'x=z boundary factor')
                    require(has_factor(boundary(want,3,0),0),'x=u boundary factor')
            found[support]=d; families[ff]+=1; ranks[str(rr)]+=1; sizes[str(len(support))]+=1
        require(found==expected_circuits,'all exhaustive circuits archived')
        require(dict(families)==row['family_counts']==dict(cube=20,line=11,mixed_edge=24,mixed_tetrahedron=60),
                '115 circuit family counts')
        require(dict(ranks)==row['rank_counts']=={'1':2,'2':45,'3':8,'4':60},'moment rank counts')
        require(parity_count==12,'twelve parity tetrahedra per layer')
        parity_total+=parity_count
        summaries.append(dict(layer=j,columns=14,margin_rank=6,circuits=len(found),
            families=dict(families),ranks=dict(ranks),sizes=dict(sizes),
            parity_tetrahedra=parity_count,**statistics))
    return dict(layers=summaries,circuits=230,parity_tetrahedra=parity_total,
                exposure=exposure(),all_checks='PASS')


def mutations(doc,expected):
    cases=[]
    def add(name,change):
        bad=deepcopy(doc); change(bad); cases.append((name,bad))
    add('missing_layer',lambda d:d['layers'].pop())
    add('missing_column',lambda d:d['layers'][0]['columns'].pop())
    add('column',lambda d:d['layers'][0]['columns'][0].__setitem__(0,1))
    add('missing_circuit',lambda d:d['layers'][0]['circuits'].pop())
    add('duplicated_circuit',lambda d:d['layers'][0]['circuits'].append(deepcopy(d['layers'][0]['circuits'][0])))
    add('support',lambda d:d['layers'][0]['circuits'][0].__setitem__('support',[0,1]))
    add('kernel',lambda d:d['layers'][0]['circuits'][0]['direction'].__setitem__(0,2))
    add('orientation',lambda d:d['layers'][0]['circuits'][0].__setitem__('direction',[-v for v in d['layers'][0]['circuits'][0]['direction']]))
    add('nonprimitive',lambda d:d['layers'][0]['circuits'][0].__setitem__('direction',[2*v for v in d['layers'][0]['circuits'][0]['direction']]))
    add('moment',lambda d:d['layers'][0]['circuits'][0]['matrix'][0].__setitem__(0,'1'))
    add('rank',lambda d:d['layers'][0]['circuits'][0].__setitem__('rank',5))
    add('family',lambda d:d['layers'][0]['circuits'][0].__setitem__('family','invalid'))
    add('family_count',lambda d:d['layers'][0]['family_counts'].__setitem__('mixed_tetrahedron',48))
    add('rank_count',lambda d:d['layers'][1]['rank_counts'].__setitem__('4',48))
    def remove_parity(d):
        row=d['layers'][0]; cols=row['columns']; kept=[]
        for item in row['circuits']:
            cube=[cols[i] for i in item['support'] if not cols[i][6] and not cols[i][7]]
            if item['family']=='mixed_tetrahedron':
                assign={cube_coordinates(c)[1:]:cube_coordinates(c)[0] for c in cube}
                motif=tuple(assign[f] for f in FIBRES)
                if abs(motif[0]-motif[1]-motif[2]+motif[3])==2: continue
            kept.append(item)
        require(len(kept)==103,'historical parity omission')
        row['circuits']=kept
    add('claude_103_parity_omission',remove_parity)
    add('float',lambda d:d['layers'][0]['circuits'][0]['matrix'][0].__setitem__(0,0.0))
    rejected=[]
    for name,bad in cases:
        try: verify(bad,expected)
        except (ValueError,KeyError,IndexError,TypeError,ZeroDivisionError): rejected.append(name)
        else: raise ValueError('accepted mutation '+name)
    return rejected


def main():
    start=time.monotonic(); source=Path(sys.argv[1]); data=source.read_bytes()
    doc=json.loads(data)
    expected={j:exhaustive(columns(j)) for j in (1,2)}
    result=verify(doc,expected); result['rejected_mutations']=mutations(doc,expected)
    result['source_sha256']=hashlib.sha256(data).hexdigest()
    output=json.dumps(result,indent=2,sort_keys=True)+'\n'
    if len(sys.argv)>2: Path(sys.argv[2]).write_text(output)
    print(output,end='')
    print(json.dumps(dict(seconds=time.monotonic()-start)),file=sys.stderr)


if __name__=='__main__':
    signal.alarm(580)
    main()
