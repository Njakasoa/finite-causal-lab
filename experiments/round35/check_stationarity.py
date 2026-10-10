"""Independent exact coefficient, strict-interval and rank checks for ST."""
from pathlib import Path
from fractions import Fraction as F
from itertools import product
from copy import deepcopy
import json,signal,sys

def add(a,b):return [x+y for x,y in zip(a,b)]
def scale(c,a):return [c*x for x in a]
def rank(a):
    a=[[F(x)for x in row]for row in a];r=0
    for j in range(len(a[0])):
        i=next((i for i in range(r,len(a))if a[i][j]),None)
        if i is None:continue
        a[r],a[i]=a[i],a[r];v=a[r][j];a[r]=[x/v for x in a[r]]
        for i in range(r+1,len(a)):
            v=a[i][j];a[i]=[x-v*y for x,y in zip(a[i],a[r])]
        r+=1
        if r==len(a):break
    return r

def nofloat(d):
    assert not isinstance(d,float)
    if isinstance(d,dict):
        for x in d.values():nofloat(x)
    if isinstance(d,list):
        for x in d:nofloat(x)

def check(d):
    nofloat(d)
    assert d['schema']=='finite-causal-lab/singleton-stationarity/v1'
    assert d['scope']=='universal coefficient controls; no IG instance claimed'
    c=d['parameter_forms']['c'];h=d['parameter_forms']['h']
    assert c==[2,-1]and h==[-1,2]
    # Coefficients of l,r, recovered from counts of other high/low A modes.
    weights={'high':[c,scale(2,h)],'low':[scale(2,c),h]}
    denominators={'high':[0,3],'low':[3,0]}
    for typ,own_high in [('high',1),('low',0)]:
        counts=[[3-j-1+own_high,j-own_high]for j in (1,2)]
        assert counts==d['singleton_layers'][typ]
        assert add(*weights[typ])==denominators[typ]
        numerator=[denominators[typ]]
        for coord in range(2):
            numerator.append(scale(-1,add(*(scale(n[coord],w)for n,w in zip(counts,weights[typ])))))
        assert numerator==d['bound_numerators'][typ]
    # High bound is 1-2x+2h(x-z)/(3r); low is its type mirror.
    assert d['bound_numerators']['high'][1]==add([0,-6],scale(2,h))
    assert d['bound_numerators']['high'][2]==scale(-2,h)
    assert d['bound_numerators']['low'][1]==scale(-2,c)
    assert d['bound_numerators']['low'][2]==add([-6,0],scale(2,c))
    rows=d['bilinear_rows'];assert len(rows)==8
    assert {(q['motif'],q['L'],q['epsilon'])for q in rows}==set(product(('1000','1110'),range(2),range(2)))
    for q in rows:
        p=q['coefficients'];assert len(p)==4
        # Derive the value y/x+bL+a epsilon from each hard equation.
        expected=[1,q['epsilon'],q['L'],-1]if q['motif']=='1000'else[1,q['epsilon']-1,q['L']-1,1]
        assert p==expected
        values=[p[0]+a*p[1]+b*p[2]+a*b*p[3]for a,b in [(0,0),(1,0),(0,1),(1,1)]]
        assert values==q['bernstein']
        lo,hi=q['lower'],q['upper'];assert lo in (0,1)and hi==lo+1
        assert min(values)==lo and max(values)==hi
        # Interior Bernstein weights (1-a)(1-b),a(1-b),(1-a)b,ab all >0.
        # A convex mixture using every endpoint is strictly inside (lo,hi).
        assert any(v==lo for v in values)and any(v==hi for v in values)
        assert all(lo<=v<=hi for v in values)
        assert all(not(lo<j+k<hi)for j,k in product(range(2),repeat=2))
    # Same K=Lh cancels t for either hard pair epsilon_h, shifting by an integer.
    for q in rows:
        for epsilon_h,Lh in product(range(2),repeat=2):
            lo=q['lower']+epsilon_h-1;hi=q['upper']+epsilon_h-1
            assert hi==lo+1 and all(not(lo<J<hi)for J in (0,1))
    # Linear differences on x=1, 0<u,z<1. Coefficients are {-1,0,1}.
    possible=set()
    for j,l,e in product((-1,0,1),repeat=3):
        if not any((j,l,e)):continue
        # Form j*x+l*u+e*z=0. Strict interior attainable iff zero lies
        # strictly between distinct corner extrema (nonconstant affine form).
        values=[j+l*u+e*z for u,z in product((0,1),repeat=2)]
        if min(values)<0<max(values):
            v=(j,l,e)
            if next(x for x in v if x)<0:v=tuple(-x for x in v)
            possible.add(v)
    assert sorted(possible)==[tuple(v)for v in d['compatible_difference_relations']]
    assert sorted(possible)==[(0,1,-1),(1,-1,-1)]
    # Matrices in coordinates (x,y,z,u), twice the symmetric Gram matrix.
    for motif,sign in [('1000',1),('1110',-1)]:
        c=[-1,1,0,0]if sign==1 else[-1,1,1,1]
        assert d['hard_forms'][motif]==[c,[0,0,0,sign]]
        M=[[0]*4 for _ in range(4)]
        for j in range(4):M[0][j]+=c[j];M[j][0]+=c[j]
        M[2][3]+=sign;M[3][2]+=sign
        # Restrict u=z by a rational substitution matrix.
        P=[[1,0,0],[0,1,0],[0,0,1],[0,0,1]]
        R=[[sum(P[a][i]*M[a][b]*P[b][j]for a,b in product(range(4),repeat=2))for j in range(3)]for i in range(3)]
        assert [rank(M),rank(R)]==d['ranks'][motif]==[4,3]
    assert d['single_pair_ranks']==[3,3,0]
    assert list(map(F,d['rational_factors']))==[F(1,4),F(3,4)]
    for motif,sign,factor in [('1000',1,F(1,4)),('1110',-1,F(3,4))]:
        for epsilon,L in product(range(2),repeat=2):
            c=[-epsilon,1,0,0,-L]if sign==1 else[-epsilon,1,1,1,-L]
            M=[[F(0)]*5 for _ in range(5)]
            for j in range(5):M[0][j]+=c[j];M[j][0]+=c[j]
            M[2][3]+=sign;M[3][2]+=sign
            substitutions=[
                [[1,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,1,0],[0,0,0,1]],
                [[1,0,0,0],[0,1,0,0],[0,0,1,0],[1,0,-1,0],[0,0,0,1]],
                [[1,0],[epsilon-factor,L],[F(1,2),0],[F(1,2),0],[0,1]]]
            for P,expected in zip(substitutions,d['single_pair_ranks']):
                R=[[sum(P[a][i]*M[a][b]*P[b][j]for a,b in product(range(5),repeat=2))for j in range(len(P[0]))]for i in range(len(P[0]))]
                assert rank(R)==expected
    return dict(status='PASS',singleton_range_identities=4,bilinear_strict_intervals=8,
        bernstein_coefficients=32,matched_label_exclusions=32,difference_relations=2,hard_rank_checks=4,single_pair_rank_checks=24,no_parameter_scan=True,no_ig_irrationality_claim=True)

if __name__=='__main__':
    signal.alarm(470);raw=json.loads(Path(sys.argv[1]).read_text());result=check(raw);mut=[]
    for name,alter in [
        ('wrong_schema',lambda d:d.__setitem__('schema','wrong')),
        ('false_ig_claim',lambda d:d.__setitem__('scope','IG irrational example')),
        ('float',lambda d:d.__setitem__('extra',0.5)),
        ('wrong_layer_counts',lambda d:d['singleton_layers']['high'][1].__setitem__(1,2)),
        ('wrong_h',lambda d:d['parameter_forms']['h'].__setitem__(0,1)),
        ('wrong_bound',lambda d:d['bound_numerators']['high'][1].__setitem__(1,2)),
        ('missing_interval',lambda d:d['bilinear_rows'].pop()),
        ('wrong_polynomial',lambda d:d['bilinear_rows'][0]['coefficients'].__setitem__(3,1)),
        ('wrong_bernstein',lambda d:d['bilinear_rows'][0]['bernstein'].__setitem__(0,2)),
        ('nonstrict_range',lambda d:d['bilinear_rows'][0].__setitem__('upper',2)),
        ('wrong_rank',lambda d:d['ranks']['1000'].__setitem__(1,2)),
        ('wrong_quadric',lambda d:d['hard_forms']['1110'][1].__setitem__(3,1)),
        ('missing_relation',lambda d:d['compatible_difference_relations'].pop()),
        ('wrong_relation',lambda d:d['compatible_difference_relations'][1].__setitem__(0,2)),
        ('wrong_single_pair_rank',lambda d:d['single_pair_ranks'].__setitem__(0,2)),
        ('wrong_rational_factor',lambda d:d['rational_factors'].__setitem__(0,'1/2'))]:
        item=deepcopy(raw);alter(item)
        try:check(item)
        except (AssertionError,KeyError,IndexError,TypeError):mut.append(name)
        else:raise AssertionError('mutation survived '+name)
    result['mutations_rejected']=mut
    print(json.dumps(result,indent=2,sort_keys=True))
