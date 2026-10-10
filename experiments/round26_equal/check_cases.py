"""Independent exact verifier: no generator, simplex, or external math imports.

Verifies a symmetric distribution over every zero-sum orbit, or a Farkas
separation of that entire face. Also recounts each integer CP seed, checks the
scalar primal/dual energy certificate, and exercises eight invalid mutations.
"""
from collections import Counter
from copy import deepcopy
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import factorial, lcm
from pathlib import Path
import argparse, hashlib, json, signal, time

ROOT = Path(__file__).resolve().parents[2]


def require(condition, description):
    if not condition:
        raise AssertionError(description)


def count_vectors(total, width):
    # Independent enumeration via separators, instead of the constructor's
    # recursive composition implementation.
    from itertools import combinations
    for separators in combinations(range(total + width - 1), width - 1):
        previous = -1
        result = []
        for position in separators + (total + width - 1,):
            result.append(position - previous - 1)
            previous = position
        yield tuple(result)


def verify_case(row):
    m, T, r = (row[key] for key in ('m','T','r'))
    low = m-r
    k, h = divmod(T*r, m)
    f = F(row['f'])
    require(0 < f < 1 and h > 0, 'SE nontrivial regime')
    require((m*f).denominator == (T*f).denominator == 1, 'integer mark totals')
    u = (F((T-k)*(m-h),T*low), F(k*(m-h),T*r))
    v = (F(r*(T-k)*(k+1-T),T*low), F(k*(k+1-T),T))
    period = lcm(u[0].denominator,u[1].denominator)
    s = row['residue']
    require(row['l']==low and row['k']==k and row['h']==h, 'derived parameters')
    require(row['period']==period and 0 <= s < period, 'degree period')
    require(all((x*s+y) % 1 == f for x,y in zip(u,v)), 'equal degree fractions')
    high_counts = row['high_counts']
    require(len(high_counts)==T and sum(high_counts)==T*r*f, 'high centering')
    require(sum(n for n,_,_ in row['groups'])==T, 'mode total')
    groups = []
    expanded = []
    for high_marked, n in sorted(Counter(high_counts).items()):
        low_marked = int(m*f)-high_marked
        require(0 <= high_marked <= r and 0 <= low_marked <= low, 'category sizes')
        cats = []
        for multiplicity, high, marked in (
                (low-low_marked,0,0), (low_marked,0,1),
                (r-high_marked,1,0), (high_marked,1,1)):
            if multiplicity:
                cats.append((multiplicity,F(marked)-f,high,marked))
        groups.append((n,high_marked,cats))
        expanded += [[d for mul,d,_,_ in cats for _ in range(mul)]]*n
    reported_groups = [(n,a,[(mul,F(d),hi,mark) for mul,d,hi,mark in cats])
                       for n,a,cats in row['groups']]
    require(groups==reported_groups, 'complete profile groups')
    flat = [cat for _,_,cats in groups for cat in cats]
    sizes = [n*mul for n,_,cats in groups for mul,_,_,_ in cats]
    expected = {}
    global_dual_orbits = 0
    for per_group in product(*(list(count_vectors(n,len(cats))) for n,_,cats in groups)):
        counts = sum(per_group,())
        layer = sum(c*cat[2] for c,cat in zip(counts,flat))
        marked = sum(c*cat[3] for c,cat in zip(counts,flat))
        if layer not in (k,k+1):
            continue
        potential=[cat[1]/T for cat in flat]
        linear=sum(T*hh*hh*count for hh,count in zip(potential,counts))
        square=sum(hh*count for hh,count in zip(potential,counts))**2
        quadratic=T*sum(hh*hh*count for hh,count in zip(potential,counts))-square
        require(linear-quadratic==square and linear>=quadratic,
                'dual inequality on every active cell orbit')
        global_dual_orbits += 1
        if marked != int(T*f):
            continue
        cardinality = 1
        for counts_in_group,(n,_,cats) in zip(per_group,groups):
            cardinality *= factorial(n)
            for count,(mul,_,_,_) in zip(counts_in_group,cats):
                cardinality //= factorial(count)
                cardinality *= mul**count
        expected[counts]=(layer,marked,cardinality)
    reported = {}
    for orbit in row['orbits']:
        counts = tuple(orbit['counts'])
        require(counts not in reported, 'duplicate orbit')
        reported[counts]=(orbit['layer'],F(orbit['marked']),orbit['cardinality'])
    require(reported==expected and expected, 'complete zero-sum orbits')
    orbits=row['orbits']
    A,b=[],[]
    for layer in (k,k+1):
        for i,(_,_,high,_) in enumerate(flat):
            A.append([F(o['counts'][i]) if o['layer']==layer else F(0) for o in orbits])
            probability = u[high] if layer==k else 1-u[high]
            b.append(sizes[i]*probability)
    require([[F(x) for x in line] for line in row['A']]==A, 'marginal matrix')
    require(list(map(F,row['b']))==b, 'separate layer margins')
    N0 = T*m*f*(1-f)
    p,beta=F(r,m),F(h,m)
    c = T*p*(1-p)/(T*T*p*(1-p)-beta*(1-beta))
    require(F(row['N0'])==N0 and F(row['E'])==N0/T, 'scalar norm and energy')
    require(F(row['c'])==c and F(row['C'])==c*c*f*(1-f)/2, 'IG normalization')
    solution=row['solution']
    if not solution['feasible']:
        y=list(map(F,solution['dual']))
        require(len(y)==len(b), 'Farkas length')
        require(all(sum(y[i]*A[i][j] for i in range(len(b)))>=0
                    for j in range(len(orbits))), 'Farkas nonnegative on entire zero face')
        gap=sum(yy*bb for yy,bb in zip(y,b))
        require(gap==F(solution['dual_value']) and gap<0, 'strict Farkas separation')
        return dict(name=row['name'], feasible=False, farkas_gap=str(gap),
                    orbits=len(orbits))
    weights=list(map(F,solution['weights']))
    require(len(weights)==len(orbits) and min(weights)>=0, 'primal weights')
    require(all(sum(a*w for a,w in zip(line,weights))==rhs for line,rhs in zip(A,b)),
            'primal separate layer margins')
    require(sum(weights)==m, 'total polytope mass')
    for layer,mass in ((k,m-h),(k+1,h)):
        require(sum(w for w,o in zip(weights,orbits) if o['layer']==layer)==mass,
                'layer mass')
    delta=[cat[1] for cat in flat]
    potential=[d/T for d in delta]
    # On every positive orbit S_delta=0, so L_B delta=T delta. The scalar
    # lower bound N/T is achieved. Global LP dual costs y_(layer,i)=T h_i^2
    # dominate every cell, including cells outside the zero face, because
    # y.c-Q_cell(h)=(sum c_i h_i)^2 >= 0.
    require(sum(size*d*d for size,d in zip(sizes,delta))==N0, 'nearest rounding norm')
    for orbit,w in zip(orbits,weights):
        S=sum(count*d for count,d in zip(orbit['counts'],delta))
        require(S==0, 'support zero sum')
        q=T*sum(count*hh*hh for count,hh in zip(orbit['counts'],potential))
        require(sum(T*hh*hh*count for hh,count in zip(potential,orbit['counts']))==q,
                'dual equality on primal support')
    dual_objective=sum(bb*T*hh*hh for bb,hh in zip(b,potential*2))
    require(dual_objective==N0/T, 'global energy dual value')
    require([[F(x) for x in line] for line in row['delta']]==expanded, 'expanded profile')
    require(all(sum(line)==0 for line in expanded), 'mode centering')
    require(sum(sum(line[low:]) for line in expanded)==0, 'high centering expanded')
    bounds=[F(2*m*T)]
    for line in expanded:
        for i,d in enumerate(line):
            high=int(i>=low)
            if u[high]>0:
                bounds.append((-v[high]-d)/u[high])
            if u[high]<1:
                bounds.append((v[high]+d-high)/(1-u[high]))
    bound=max(bounds)
    Q=-((-bound.numerator)//bound.denominator)
    require(Q==row['threshold'], 'CP threshold')
    realizations=row['realizations']
    require(len(realizations)==2 and realizations[1]['q']-realizations[0]['q']==period,
            'two consecutive degree periods')
    for realization in realizations:
        q=realization['q']
        require(q>=Q and q%period==s, 'seed residue and threshold')
        degree0=[[int(u[int(i>=low)]*q+v[int(i>=low)]+d)
                  for i,d in enumerate(line)] for line in expanded]
        degree1=[[q+int(i>=low)-g for i,g in enumerate(line)] for line in degree0]
        require(realization['lower_degrees']==degree0 and realization['upper_degrees']==degree1,
                'integer prescribed degrees')
        require(all(g>=0 for degrees in (degree0,degree1) for line in degrees for g in line),
                'nonnegative seed degrees')
        recount=[[[0]*m for _ in range(T)] for _ in range(2)]
        masses=[0,0]
        seen=set()
        for cell,multiplicity in realization['cells']:
            require(len(cell)==T and all(isinstance(i,int) and 0<=i<m for i in cell),
                    'integer seed cell')
            require(isinstance(multiplicity,int) and multiplicity>0, 'positive seed multiplicity')
            require(tuple(cell) not in seen, 'unique seed cells')
            seen.add(tuple(cell))
            layer=sum(i>=low for i in cell)
            require(layer in (k,k+1), 'central layer support')
            masses[layer-k]+=multiplicity
            for t,i in enumerate(cell):
                recount[layer-k][t][i]+=multiplicity
        require(recount==[degree0,degree1], 'seed direct recount')
        require(masses==realization['layer_masses']==
                [(m-h)*q+r*(k+1-T),h*q+r*(T-k)], 'seed layer masses')
    return dict(name=row['name'], feasible=True, E=str(N0/T), C=str(c*c*f*(1-f)/2),
                orbits=len(orbits), positive_orbits=sum(w>0 for w in weights),
                global_dual_orbits=global_dual_orbits,
                threshold=Q, seed_q=[v['q'] for v in realizations])


def verify(data, dependencies=True):
    require(data['kind']=='equal_fraction_selected_cases_v1', 'certificate kind')
    if dependencies:
        for relative,digest in data['source_sha256'].items():
            require(hashlib.sha256((ROOT/relative).read_bytes()).hexdigest()==digest,
                    'source dependency hash '+relative)
    expected_names=['m9_balanced','m8_balanced','m9_extreme','m9_other','m10_forced']
    require([v['name'] for v in data['cases']]==expected_names, 'bounded selection')
    minimal=[list(j) for j in combinations_with_replacement(range(1,5),3) if sum(j)==8]
    require(data['first_class_minimal_profiles']==minimal, 'all first-class minimal profiles')
    require(sorted(data['cases'][i]['high_counts'] for i in (0,2,3))==minimal,
            'exact first-class profile coverage')
    results=[verify_case(row) for row in data['cases']]
    require([v['feasible'] for v in results]==[True,True,False,False,True], 'claimed outcomes')
    return results


def mutation_checks(data):
    def changed(case,path,value):
        altered=deepcopy(data)
        target=altered['cases'][case]
        for key in path[:-1]:
            target=target[key]
        target[path[-1]]=value
        return altered
    tests=[
        ('negative_primal',changed(0,['solution','weights',0],'-1')),
        ('wrong_primal_margin',changed(0,['solution','weights',1],'0')),
        ('omitted_orbit',changed(0,['orbits'],data['cases'][0]['orbits'][1:])),
        ('wrong_mark_total',changed(1,['orbits',0,'marked'],'3')),
        ('wrong_cp_multiplicity',changed(0,['realizations',0,'cells',0,1],999)),
        ('wrong_farkas_sign',changed(2,['solution','dual'],
                                    [str(-F(x)) for x in data['cases'][2]['solution']['dual']])),
        ('missing_minimal_profile',dict(data,first_class_minimal_profiles=[[2,2,4],[2,3,3]])),
        ('wrong_ig_constant',changed(4,['C'],'1')),
    ]
    outcomes=[]
    for name,altered in tests:
        try:
            verify(altered,dependencies=False)
        except AssertionError as error:
            outcomes.append(dict(name=name,rejected=True,reason=str(error)))
        else:
            raise AssertionError('invalid mutation accepted: '+name)
    return outcomes


def main(path):
    started=time.monotonic()
    data=json.loads(path.read_text())
    results=verify(data)
    mutations=mutation_checks(data)
    print(json.dumps(dict(status='PASS',cases=results,invalid_mutations=mutations,
                          seconds=time.monotonic()-started),sort_keys=True))


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('certificate',type=Path)
    args=parser.parse_args()
    signal.signal(signal.SIGALRM,lambda *_: (_ for _ in ()).throw(TimeoutError('470seconds')))
    signal.alarm(470)
    main(args.certificate)
