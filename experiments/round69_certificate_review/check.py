"""Independent exact audit of fourteen non-above10 contexts114/115.

The categorical model is local. Affine expansion uses explicit multinomial
sums; Bernstein conversion uses falling factorials; inversion uses separable
signed binomial sums. No root moments, transform, Bernstein, discovery or LP
module is imported, including transitively. One process; alarm540seconds.
"""
import argparse
from fractions import Fraction as F
from functools import lru_cache
import hashlib
from itertools import product
import json
from math import comb, factorial, lcm, prod
from pathlib import Path
import signal
import sys
import time
from experiments.round62_pure_cube.universal_polynomial import Poly, variable
from experiments.round64_review.coverage import verify as verify_coverage
from .algebra import mass_polynomials, high_bounds, CONTEXTS

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
DEFAULT_CANDIDATE = ROOT/'experiments/round69/certificate_below.json'
ZERO4 = (0,0,0,0)

def cleaned(poly):
    return {key: value for key, value in poly.items() if value}

def add_term(poly, key, value):
    poly[key] = poly.get(key, 0) + value

def combine(polys, scalars):
    assert len(polys) == len(scalars)
    out = {}
    for poly, scalar in zip(polys, scalars):
        if scalar:
            for key, value in poly.items():
                add_term(out, key, scalar * value)
    return cleaned(out)

def evaluate(poly, point):
    return sum((coefficient * prod(x ** k for x, k in zip(point, powers))
                for powers, coefficient in poly.items()), F(0))

@lru_cache(None)
def compositions(total, length):
    if length == 1:
        return ((total,),)
    return tuple((first,) + rest for first in range(total + 1)
                 for rest in compositions(total - first, length - 1))

@lru_cache(None)
def simplex_indices(degree):
    return tuple(key for total in range(degree + 1) for key in compositions(total, 4))

def affine_expansion(poly, vertices, degree):
    """Substitute x_j=v0_j+sum_i(vi_j-v0_j)*u_i by multinomial sums.

    Multiply by a positive common denominator. A profile monomial of total
    degree k is multiplied by vertex_denominator^(degree-k), hence every
    monomial has the same final scale. The four u variables are independent
    simplex coordinates; lambda0=1-sum(u_i).
    """
    assert len(vertices) == 5 and all(len(point) == 4 for point in vertices)
    vertex_denominator = lcm(*(value.denominator for point in vertices for value in point))
    coefficient_denominator = lcm(*(value.denominator for value in poly.values()))
    forms = [tuple(int((vertices[i][axis] - vertices[0][axis] if i else vertices[0][axis])
                       * vertex_denominator) for i in range(5)) for axis in range(4)]

    @lru_cache(None)
    def linear_power(axis, exponent):
        terms = {}
        for powers in compositions(exponent, 5):
            coefficient = factorial(exponent) // prod(factorial(k) for k in powers)
            coefficient *= prod(c ** k for c, k in zip(forms[axis], powers))
            if coefficient:
                terms[powers[1:]] = coefficient
        return terms

    @lru_cache(None)
    def profile_power(exponents):
        result = {ZERO4: 1}
        for axis, exponent in enumerate(exponents):
            if exponent:
                answer = {}
                for left, a in result.items():
                    for right, b in linear_power(axis, exponent).items():
                        add_term(answer, tuple(i + j for i, j in zip(left, right)), a * b)
                result = cleaned(answer)
        return result

    answer = {}
    for key, coefficient in poly.items():
        assert sum(key[:4]) <= degree
        factor = int(coefficient * coefficient_denominator) * vertex_denominator ** (degree - sum(key[:4]))
        for powers, value in profile_power(key[:4]).items():
            add_term(answer, powers + key[4:], factor * value)
    return cleaned(answer), coefficient_denominator * vertex_denominator ** degree

@lru_cache(None)
def falling(n, k):
    return factorial(n) // factorial(n - k) if 0 <= k <= n else 0

@lru_cache(None)
def profile_weights(exponents, degree):
    """D! times the Bernstein coefficient of u^k on a D-simplex."""
    total = sum(exponents)
    return tuple((beta, factorial(degree - total) * prod(falling(b, k) for b, k in zip(beta, exponents)))
                 for beta in simplex_indices(degree) if all(b >= k for b, k in zip(beta, exponents)))

@lru_cache(None)
def interval_weights(exponent, degree):
    """degree! times the Bernstein coefficient of x^exponent."""
    return tuple((j, factorial(degree - exponent) * falling(j, exponent))
                 for j in range(exponent, degree + 1))

def monomials_to_bernstein(poly, degree, contrast_degree, parameter_degree=1):
    """Direct falling-factorial conversion, with positive factorial scale.

    For a monomial u^k*tau^r*v^s, the coefficient indexed by beta,j,e is
    prod_i(beta_i)_ki/(D)_(sum k) * (j)_r/(A)_r * (e)_s/(V)_s.
    Factorials below multiply all these coefficients by D!*A!*V!.
    """
    out = {}
    for key, coefficient in poly.items():
        assert sum(key[:4]) <= degree and key[4] <= contrast_degree and key[5] <= parameter_degree
        for (beta, w1), (j, w2), (e, w3) in product(
                profile_weights(key[:4], degree), interval_weights(key[4], contrast_degree),
                interval_weights(key[5], parameter_degree)):
            add_term(out, beta + (j, e), coefficient * w1 * w2 * w3)
    return cleaned(out), factorial(degree) * factorial(contrast_degree) * factorial(parameter_degree)

def rational_hash(poly, scale=1):
    records = [[list(key), str(F(value, scale))] for key, value in sorted(poly.items()) if value]
    return hashlib.sha256(json.dumps(records, separators=(',', ':')).encode()).hexdigest()

def source_polynomials(index, sign, eh, lh, exported_order):
    model_order = 0 if (eh,lh)==(1,1) else exported_order
    data = mass_polynomials(index,sign,eh,lh,model_order)
    alpha,rho,p,q,a,t = map(variable,range(6))
    S,C,R = p+q,data['c_scale'],data['r_scale']
    rows=data['mass_numerators']
    names=[f"mass{row['layer']}:{row['kind']}{row['cell']}" for row in rows]
    inequalities=[row['reduced_numerator'] for row in rows]
    high= S*C*(6*p*t+(2*S if exported_order>0 and (eh,lh)!=(1,1) else 3*p))-p*R
    inequalities += [R,data['scale_bounds']['X'],data['scale_bounds']['w'],
                     S*C*(4*a*S+2*(2*q-p))-q*R,high]
    names += ['R','X<=1/2','w<=1/2','CO_S_low','CO_S_high']
    if (eh,lh)==(1,0):
        inequalities += [1+a-a*a-t]
        names += ['weak_exposure_t<=1+d']
    exact=high_bounds(data)
    inequalities += [exact['lower'],exact['upper']]
    names += ['CO_S_high_exact_soft_lower','CO_S_high_exact_soft_upper']
    raw=[data['angular'].terms,data['radial'].terms]+[P.terms for P in inequalities]
    assert all(key[5]<=1 for poly in raw for key in poly)
    return names,raw,data,exact


def interval_substitution(poly,eh,lh,order):
    """Multiply by the interval denominator, then expand a=(1+tau)/2.

    Input is affine in t. The listed shifts are direct monomial products;
    no historical substitution/interval/converter implementation is called.
    """
    pre={}
    for key,value in poly.items():
        assert key[5] in (0,1)
        if (eh,lh)==(1,1):
            pieces=((0,1,0,0,6),) if key[5]==0 else (
                (0,1,0,0,3),(1,0,1,1,4),(1,0,0,1,-2),
                (0,1,1,1,4),(0,1,0,1,1))
        elif order>0:
            pieces=((0,1,0,0,6),) if key[5]==0 else (
                (0,1,0,0,6),(1,0,1,1,4),(0,1,1,1,4),
                (1,0,0,1,-2),(0,1,0,1,-2))
        elif lh:
            pieces=((0,0,0,0,1),) if key[5]==0 else (
                (0,0,0,0,1),(0,0,1,0,-1),(0,0,2,0,1),
                (0,0,1,1,1),(0,0,2,1,-1))
        else:
            pieces=((0,0,0,0,1),) if key[5]==0 else (
                (0,0,0,0,F(1,2)),(0,0,0,1,F(1,2)))
        for pp,qq,aa,vv,factor in pieces:
            power=key[:2]+(key[2]+pp,key[3]+qq,key[4]+aa,vv)
            add_term(pre,power,value*factor)
    out={}
    for key,value in cleaned(pre).items():
        for j in range(key[4]+1):
            add_term(out,key[:4]+(j,key[5]),value*F(comb(key[4],j),2**key[4]))
    return cleaned(out)


def interval_values(point,eh,lh,order):
    tau,v=point[4:];a=(1+tau)/2;p,q=point[2:4]
    if (eh,lh)==(1,1):
        den=6*q;num=3*q+((4*a-2)*p+(4*a+1)*q)*v
    elif order>0:
        den=6*q;num=6*q+(4*a-2)*(p+q)*v
    elif lh:
        den=F(1);num=1-a+a*a+(a-a*a)*v
    else:
        den=F(1);num=F(1,2)+v/2
    return a,num/den,den


def check_transformation(raw,transformed,eh,lh,order):
    count=0
    for point in ((F(2,7),F(3,11),F(1,13),F(1,17),F(0),F(0)),
                  (F(5,9),F(4,13),F(2,19),F(3,23),F(2,5),F(3,7)),
                  (F(3,5),F(2,3),F(1,4),F(1,6),F(1),F(1))):
        a,t,den=interval_values(point,eh,lh,order)
        assert evaluate(raw,point[:4]+(a,t))*den==evaluate(transformed,point)
        count+=1
    return count


@lru_cache(None)
def inverse_plan(degree,adegree,vdegree):
    keys=tuple(k+(j,e) for k in simplex_indices(degree)
               for j in range(adegree+1) for e in range(vdegree+1))
    index={k:i for i,k in enumerate(keys)}
    passes=[]
    for axis in range(6):
        rows=[]
        for key in keys:
            targets=[]
            for n in range(key[axis]+1):
                source=key[:axis]+(n,)+key[axis+1:]
                targets.append((index[source],(-1)**(key[axis]-n)*comb(key[axis],n)))
            rows.append(tuple(targets))
        passes.append(tuple(rows))
    factors=tuple(factorial(degree)//(factorial(degree-sum(k[:4]))*prod(factorial(n) for n in k[:4]))
                  *comb(adegree,k[4])*comb(vdegree,k[5]) for k in keys)
    return keys,tuple(passes),factors


def inverse_bernstein(coefficients,degree,adegree,vdegree=1):
    """Independent inverse through separable signed binomial sums.

    Each pass transforms b_k to sum_{i<=k}(-1)^(k-i)C(k,i)b_i
    along one coordinate. All lower profile indices remain in the simplex.
    Multiplication by the multinomial and interval binomials then returns
    monomial coefficients. Integer arithmetic is retained throughout.
    """
    keys,passes,factors=inverse_plan(degree,adegree,vdegree)
    work=[coefficients.get(key,0) for key in keys]
    for rows in passes:
        work=[sum(work[i]*weight for i,weight in row) for row in rows]
    return {key:value*factor for key,value,factor in zip(keys,work,factors) if value}


def strict_faces(coefficients,vertices,degree,endpoint):
    anchors=[]
    for key,value in sorted(coefficients.items()):
        if value>0 and key[4]==0 and key[5]==endpoint:
            support=frozenset(i for i,n in enumerate((degree-sum(key[:4]),)+key[:4]) if n)
            anchors.append((support,key))
    excluded,witnesses=[],[]
    tests=(('p',(0,0,1,0)),('q',(0,0,0,1)),('h',(0,0,2,-1)),('c',(0,0,-1,2)))
    for mask in range(1,32):
        face=frozenset(i for i in range(5) if mask>>i&1)
        witness=next((key for support,key in anchors if support<=face),None)
        if witness is not None:
            witnesses.append({'face':sorted(face),'positive_anchor':witness})
        else:
            zeros=[name for name,row in tests
                   if all(sum(x*y for x,y in zip(row,vertices[i]))==0 for i in face)]
            assert zeros,('unresolved physical strictness face',sorted(face),endpoint)
            excluded.append({'face':sorted(face),'physical_zero_coordinates':zeros})
    assert len(excluded)+len(witnesses)==31
    return excluded,witnesses


def validate_header(cert):
    expected=[(i,s,*ctx) for i in (114,115) for ctx in CONTEXTS[i] if ctx!=(1,0,1) for s in (-1,1)]
    expected=[(i,s,eh,lh,-1 if (eh,lh)==(1,1) else order) for i,s,eh,lh,order in expected]
    assert [(c['index'],c['sign'],c['eh'],c['lh'],c['order']) for c in cert['cases']]==expected
    assert len(expected)==14 and sum(len(c['cells']) for c in cert['cases'])==290
    assert cert['status']=='RATIONAL_WITNESSES_FOR_EXACT_CHECK'
    assert cert['equations']==['angular','radial']
    assert cert['combination']=='orientation*angular+c*radial-sum(d_i*N_i)'
    assert cert['exact_soft_conditional_means'] is True and cert['a_low_conditional_mean'] is False
    assert cert['summed_pair_count']==1
    pair_count=0
    for case in cert['cases']:
        context=tuple(case[k] for k in ('index','sign','eh','lh','order'))
        assert [r['simplex'] for r in case['cells']]==case['domain']['simplices']
        for n,row in enumerate(case['cells']):
            assert row['number']==n
            count=row['summed_witness_count'];assert count in (1,2)
            if count==2:
                assert context+(n,row['orientation'])==(114,-1,1,0,-1,6,0)
                pair_count+=1
            else: assert row['orientation'] in (-1,1)
            dd=list(map(F,row['d']))
            assert len(dd)==len(case['nonnegative_polynomials']) and all(d>=0 for d in dd)
    assert pair_count==1


def compare_root(report,path):
    root=json.loads(path.read_text())
    assert root['status']=='PASS_EXACT_NON_ABOVE10_CONTRADICTION'
    assert root['certificate_sha256']==report['candidate_sha256']
    root_rows={(c['index'],c['sign'],c['eh'],c['lh'],c['order'],r['number'],tuple(r['simplex'])):r
               for c in root['cases'] for r in c['cells']}
    assert len(root_rows)==len(report['rows'])
    for row in report['rows']:
        ref=root_rows[tuple(row[k] for k in ('index','sign','eh','lh','order','number'))+(tuple(row['simplex']),)]
        for key in ('orientation','coefficient_slots','positive_coefficients','rational_coefficient_sha256'):
            assert row[key]==ref[key],('root disagreement',key,row['index'],row['sign'],row['number'])
        for endpoint in (0,1):
            ours=row['excluded_faces_by_v_endpoint'][endpoint]
            theirs=ref['excluded_faces_by_v_endpoint'][endpoint]
            assert len(ours)==len(theirs)
            for a,b in zip(ours,theirs):
                assert a['face']==b['face']
                assert set(a['physical_zero_coordinates'])==set(b.get('physical_zero_coordinates',b.get('zero_constraints',())))
    for key in ('cells','coefficient_slots','positive_coefficients','excluded_faces'):
        assert root[key]==report[key]
    return {'status':'PASS_PAIRED_290_ROWS','rational_hashes_agree':len(root_rows),
            'root_verification_sha256':hashlib.sha256(path.read_bytes()).hexdigest()}


def provenance_and_pair(cert):
    """Check archived rational provenance and reconstruct both exceptional rows.

    Discovery metadata are retained as provenance only. Positivity and the
    complementary physical faces are computed again with local arithmetic.
    """
    archived={};digests={}
    for source in cert['discovery_sources']:
        path=ROOT/source['path']
        assert path.resolve() in ((ROOT/'experiments/round68/cover114_below_exact.json').resolve(),
                                  (ROOT/'experiments/round68/cover115_below_exact.json').resolve())
        digest=hashlib.sha256(path.read_bytes()).hexdigest()
        assert digest==source['sha256'];digests[source['path']]=digest
        data=json.loads(path.read_text())
        assert data['exact_soft_conditional_means'] is True and data['family']=='exclude_above10'
        for case in data['cases']:
            key=tuple(case[k] for k in ('index','sign','eh','lh','order'))
            assert key not in archived
            archived[key]=case
    pair_attempts=None;pair_case=None;pair_row=None;selected_count=0
    for case in cert['cases']:
        context=tuple(case[k] for k in ('index','sign','eh','lh','order'))
        old=archived[context]
        for key in ('domain','profile_degree','a_degree','v_degree','nonnegative_polynomials'):
            assert case[key]==old[key]
        assert len(case['cells'])==len(old['rows'])==old['tested_cells']==old['total_cells']
        for row,oldrow in zip(case['cells'],old['rows']):
            assert row['number']==oldrow['number'] and row['simplex']==oldrow['simplex']
            good=[a for a in oldrow['attempts'] if a.get('strict_continuous_anchors')]
            selected=good[:1] if good else [a for a in oldrow['attempts'] if a['feasible']]
            assert len(selected)==row['summed_witness_count']
            assert sum(a['orientation'] for a in selected)==row['orientation']
            assert sum((F(a['c']) for a in selected),F(0))==F(row['c'])
            assert [sum((F(a['d'][i]) for a in selected),F(0)) for i in range(len(row['d']))]==list(map(F,row['d']))
            selected_count+=len(selected)
            if len(selected)==2:
                assert context+(row['number'],)==(114,-1,1,0,-1,6)
                pair_attempts,pair_case,pair_row=selected,case,row
    assert selected_count==291 and pair_attempts is not None
    context=tuple(pair_case[k] for k in ('index','sign','eh','lh','order'))
    names,raw,data,exact=source_polynomials(*context)
    polys=[interval_substitution(P,*context[2:]) for P in raw]
    degree,adegree=pair_case['profile_degree'],pair_case['a_degree']
    points=[tuple(map(F,p)) for p in pair_case['domain']['vertices']]
    vertices=[points[i] for i in pair_row['simplex']]
    coefficient_rows=[];details=[]
    for attempt in pair_attempts:
        dd=list(map(F,attempt['d']));assert all(d>=0 for d in dd)
        combined=combine(polys,[F(attempt['orientation']),F(attempt['c'])]+[-d for d in dd])
        affine,scale=affine_expansion(combined,vertices,degree)
        co,extra=monomials_to_bernstein(affine,degree,adegree)
        assert all(v>=0 for v in co.values())
        assert inverse_bernstein(co,degree,adegree)=={k:v*extra for k,v in affine.items()}
        rational={key:F(value,scale*extra) for key,value in co.items()}
        coefficient_rows.append(rational)
        no_anchor=[];identically_zero=[]
        for endpoint in (0,1):
            absent=[];zero=[]
            for mask in range(1,32):
                face=frozenset(i for i in range(5) if mask>>i&1)
                def support(key):return frozenset(i for i,n in enumerate((degree-sum(key[:4]),)+key[:4]) if n)
                if not any(v>0 and k[4]==0 and k[5]==endpoint and support(k)<=face for k,v in co.items()):
                    absent.append(sorted(face))
                if not any(v>0 and k[5]==endpoint and support(k)<=face for k,v in co.items()):
                    zero.append(sorted(face))
            no_anchor.append(absent);identically_zero.append(zero)
        details.append({'orientation':attempt['orientation'],'c':attempt['c'],'d':attempt['d'],
            'positive_coefficients':len(co),'rational_coefficient_sha256':rational_hash(co,scale*extra),
            'no_tau0_anchor_faces_by_v_endpoint':no_anchor,
            'identically_zero_faces_by_v_endpoint':identically_zero})
    summed=combine(coefficient_rows,[F(1),F(1)])
    combined=combine(polys,[F(pair_row['orientation']),F(pair_row['c'])]+[-F(d) for d in pair_row['d']])
    affine,scale=affine_expansion(combined,vertices,degree)
    co,extra=monomials_to_bernstein(affine,degree,adegree)
    assert summed=={k:F(v,scale*extra) for k,v in co.items()}
    assert len(co)==comb(degree+4,4)*(adegree+1)*2==3300
    for endpoint in (0,1):
        assert not (set(map(tuple,details[0]['no_tau0_anchor_faces_by_v_endpoint'][endpoint]))
                    & set(map(tuple,details[1]['no_tau0_anchor_faces_by_v_endpoint'][endpoint])))
    return {'archived_sources_sha256':digests,'selected_witnesses':selected_count,
        'exported_cells':290,'pair_context_and_cell':list(context)+( [pair_row['number']] ),
        'pair_summed_orientation':pair_row['orientation'],'pair_summed_positive_coefficients':len(co),
        'pair_summed_rational_coefficient_sha256':rational_hash(co,scale*extra),
        'pair_exact_coefficient_addition':'PASS','pair_complementary_anchor_faces':'PASS','pair_witnesses':details}


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--candidate',type=Path,default=DEFAULT_CANDIDATE)
    ap.add_argument('--output',type=Path,default=HERE/'verification.json')
    ap.add_argument('--root-verification',type=Path)
    args=ap.parse_args()
    signal.alarm(540);started=time.monotonic()
    cert=json.loads(args.candidate.read_text());validate_header(cert)
    records,geometries,sources=[],[],[];evaluations=0
    for case in cert['cases']:
        context=tuple(case[k] for k in ('index','sign','eh','lh','order'))
        index,sign,eh,lh,order=context
        names,raw,data,exact=source_polynomials(*context)
        assert names==case['nonnegative_polynomials']
        polys=[interval_substitution(P,eh,lh,order) for P in raw]
        evaluations+=sum(check_transformation(P,Q,eh,lh,order) for P,Q in zip(raw,polys))
        degree=max(sum(k[:4]) for P in polys for k in P)
        adegree=max(k[4] for P in polys for k in P)
        assert (degree,adegree,1)==(case['profile_degree'],case['a_degree'],case['v_degree'])
        geometry=verify_coverage(case['domain'],data['margin_rows'])
        geometries.append(dict(zip(('index','sign','eh','lh','order'),context),**geometry))
        sources.append(dict(zip(('index','sign','eh','lh','order'),context),sources=names,
            model_order=data['context'][2],raw_polynomial_sha256=[rational_hash(P) for P in raw],
            transformed_polynomial_sha256=[rational_hash(P) for P in polys],
            soft_conditional_numerator_sha256=rational_hash(exact['soft_numerator'].terms),
            soft_conditional_denominator_sha256=rational_hash(exact['soft_denominator'].terms),
            hard_negative_difference_range=exact['hard_range']))
        points=[tuple(map(F,p)) for p in case['domain']['vertices']]
        for row in case['cells']:
            orientation,c,dd=row['orientation'],F(row['c']),list(map(F,row['d']))
            combined=combine(polys,[F(orientation),c]+[-d for d in dd]);assert combined
            vertices=[points[i] for i in row['simplex']]
            vertices += [vertices[0]]*(5-len(vertices))
            affine,affine_scale=affine_expansion(combined,vertices,degree)
            coefficients,bernstein_scale=monomials_to_bernstein(affine,degree,adegree)
            assert all(v>=0 for v in coefficients.values())
            assert inverse_bernstein(coefficients,degree,adegree)=={k:v*bernstein_scale for k,v in affine.items()}
            u=(F(1,7),F(2,7),F(1,7),F(1,7));weights=(1-sum(u),)+u
            profile=tuple(sum(w*v[i] for w,v in zip(weights,vertices)) for i in range(4))
            assert evaluate(combined,profile+(F(2,5),F(3,7)))==F(evaluate(affine,u+(F(2,5),F(3,7))),affine_scale)
            evaluations+=1
            exclusions,anchors=[],[]
            for endpoint in (0,1):
                ex,an=strict_faces(coefficients,vertices,degree,endpoint)
                exclusions.append(ex);anchors.append(an)
            records.append(dict(zip(('index','sign','eh','lh','order'),context),number=row['number'],simplex=row['simplex'],
                orientation=orientation,c=str(c),d=list(map(str,dd)),summed_witness_count=row['summed_witness_count'],
                coefficient_slots=comb(degree+4,4)*(adegree+1)*2,positive_coefficients=len(coefficients),
                rational_coefficient_sha256=rational_hash(coefficients,affine_scale*bernstein_scale),
                excluded_faces_by_v_endpoint=exclusions,strict_anchor_witnesses_by_v_endpoint=anchors,
                inverse_basis_identity='PASS'))
        print(*context,len(case['cells']),'PASS',flush=True)
    assert len(records)==290
    provenance=provenance_and_pair(cert)
    forbidden=('experiments.round62_pure_cube.probe_universal','experiments.round63_review.transforms',
               'experiments.round40_central.rational_lp','experiments.round64_double.strict_probe',
               'experiments.round64_review.check','experiments.round66_review.model',
               'experiments.round68_review.full_stationarity','experiments.round68.probe',
               'experiments.round68.transform','experiments.round68.model','experiments.round68.inequalities')
    assert not any(m in sys.modules for m in forbidden)
    mutations=[]
    import copy
    for name in ('negative_mass_multiplier','missing_cell','altered_context','wrong_pair_orientation'):
        bad=copy.deepcopy(cert)
        if name=='negative_mass_multiplier':bad['cases'][0]['cells'][0]['d'][0]='-1'
        elif name=='missing_cell':bad['cases'][0]['cells'].pop()
        elif name=='altered_context':bad['cases'][0]['order']=1
        else:next(r for c in bad['cases'] for r in c['cells'] if r['summed_witness_count']==2)['orientation']=1
        try:validate_header(bad)
        except AssertionError:mutations.append(name)
        else:raise AssertionError(('accepted mutation',name))
    dependencies=('experiments/round69_certificate_review/check.py','experiments/round69_certificate_review/algebra.py',
        'experiments/round64_review/coverage.py','experiments/round64_review/inventory.py',
        'experiments/round62_pure_cube/universal_polynomial.py','experiments/round51/soft_orders.json',
        'experiments/round68/cover114_below_exact.json','experiments/round68/cover115_below_exact.json')
    report={'status':'PASS_INDEPENDENT_EXACT_NON_ABOVE10_114_115',
        'scope':'T3; IG/CP/PB; strict hard1000; eight positive integer populations; seven soft columns tight; zero masses and singular matrices allowed; excludes14contexts, not hard10,t>1',
        'candidate_path':str(args.candidate.resolve()),'candidate_sha256':hashlib.sha256(args.candidate.read_bytes()).hexdigest(),
        'cells':len(records),'coefficient_slots':sum(r['coefficient_slots'] for r in records),
        'positive_coefficients':sum(r['positive_coefficients'] for r in records),
        'excluded_faces':sum(len(z) for r in records for z in r['excluded_faces_by_v_endpoint']),
        'strict_anchor_faces':sum(len(z) for r in records for z in r['strict_anchor_witnesses_by_v_endpoint']),
        'arithmetic_exceptional_faces':0,'direct_exact_evaluation_checks':evaluations,'inverse_basis_identities':len(records),
        'geometry_method':'local rank-six affine margins; pairwise projection; complete vertex sets; facet and positive oriented chain audit64',
        'geometries':geometries,'source_polynomials':sources,'rows':records,'rejected_mutations':mutations,
        'provenance_and_special_pair':provenance,'special_zero_orientation_location':[114,-1,1,0,-1,6],'a_upper_endpoint_excluded':True,
        'no_root_model_transform_Bernstein_or_LP_imported':True,'forbidden_modules_confirmed_absent':list(forbidden),
        'compiled_formalization':False,'dependencies_sha256':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in dependencies},
        'elapsed_seconds':time.monotonic()-started}
    # Reconstruction and all scientific tests precede any optional root read.
    args.output.write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n')
    if args.root_verification:
        comparison=compare_root(report,args.root_verification)
        args.output.with_name(args.output.stem+'_root_comparison.json').write_text(json.dumps(comparison,indent=2)+'\n')
    print(json.dumps({k:report[k] for k in ('status','cells','coefficient_slots','positive_coefficients','excluded_faces','strict_anchor_faces','inverse_basis_identities','elapsed_seconds')}),flush=True)


if __name__=='__main__':main()
