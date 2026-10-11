"""Exact certificate serialization and invertible Bernstein identities.

Model construction is deliberately supplied by each caller.  The builder
uses pair differences40; the checker uses the frozen outer-product39 model.
"""
from fractions import Fraction as F
from math import comb
from pathlib import Path
import hashlib,json,sys

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'experiments/round39_central'))
from polynomial_exact import plus,scaled,divide_linear
from bernstein_exact import affine_integer,integer_to_bernstein,integer_from_bernstein


def canonical(value):return json.dumps(value,default=str,sort_keys=True,separators=(',',':')).encode()
def digest(value):return hashlib.sha256(canonical(value)).hexdigest()
def polynomial_digest(poly):return digest([(list(k),str(v)) for k,v in sorted(poly.items())])


def get_domain(s,triangle):
    doc=json.loads((ROOT/'experiments/round39/line_domains.json').read_text())
    return next(d for d in doc['domains'] if d['s']==s and d['triangle']==triangle and d['ordering']=='A>B' and d['event']=='p10')


def strip_positive_size(poly):
    removed=0
    while poly:
        quotient,remainder=divide_linear(poly,2,3)
        if remainder:break
        poly=quotient;removed+=1
    return poly,removed


def interval_lambda(poly,lower,upper):
    out={}
    for key,value in poly.items():
        for j in range(key[4]+1):
            k=key[:4]+(j,)
            out[k]=out.get(k,F(0))+value*comb(key[4],j)*lower**(key[4]-j)*(upper-lower)**j
    return {k:v for k,v in out.items() if v}


def zero_faces(bern,degree,vertices,endpoint=False):
    supports=[]
    for key,value in bern.items():
        if not value or endpoint and key[4]:continue
        exponents=(degree-sum(key[:4]),)+key[:4]
        supports.append(sum(1<<i for i,v in enumerate(exponents) if v))
    masks=[mask for mask in range(1,32) if not any(support&mask==support for support in supports)]
    maximal=[mask for mask in masks if not any(mask!=other and mask&other==mask for other in masks)]
    rows=[]
    for mask in maximal:
        ids=[i for i in range(5) if mask>>i&1];face=[vertices[i] for i in ids];vanishes=[]
        for name,row in [('p',(0,0,1,0)),('q',(0,0,0,1)),('2p-q',(0,0,2,-1)),('2q-p',(0,0,-1,2))]:
            if all(sum(F(a)*v for a,v in zip(row,vertex))==0 for vertex in face):vanishes.append(name)
        rows.append({'vertices':ids,'excluded_by_strict_size_or_ratio':vanishes})
    return rows


def chart_certificate(poly,vertices,lower,upper,include_lower_endpoint):
    degree=max(sum(k[:4]) for k in poly);ldegree=max(k[4] for k in poly)
    transformed=interval_lambda(poly,lower,upper)
    power,a=affine_integer(transformed,vertices,degree);bern,b=integer_to_bernstein(power,degree,ldegree)
    if integer_from_bernstein(bern,degree,ldegree)!=power:raise AssertionError('Bernstein inverse identity')
    negatives=[(list(k),v) for k,v in sorted(bern.items()) if v<0]
    faces=zero_faces(bern,degree,vertices) if not negatives else []
    endpoint=zero_faces(bern,degree,vertices,True) if include_lower_endpoint and not negatives else []
    strict=not negatives and all(row['excluded_by_strict_size_or_ratio'] for row in faces+endpoint)
    count=comb(degree+4,4)*(ldegree+1)
    return {'parameter_degree':degree,'lambda_degree':ldegree,'basis_count':count,
            'positive_count':sum(v>0 for v in bern.values()),'negative_count':len(negatives),'zero_count':count-len(bern),
            'positive_scale':[a,b],'power_digest':digest([(list(k),v) for k,v in sorted(power.items())]),
            'coefficient_digest':digest([(list(k),v) for k,v in sorted(bern.items())]),'negative_examples':negatives[:6],
            'interior_zero_faces':faces,'lower_endpoint_zero_faces':endpoint,
            'strict_for_positive_sizes_and_strict_ratio':strict}


def make_certificate(doc,s,triangle):
    domain=get_domain(s,triangle)
    critical,cpower=strip_positive_size(doc['critical'])
    gap,gpower=strip_positive_size(plus(doc['NU'],scaled(doc['NX'],-1)))
    rows=[]
    for i,indices in enumerate(domain['simplices']):
        vertices=[tuple(map(F,domain['vertices'][j])) for j in indices]
        assert len(vertices)==5,'full-dimensional domain required'
        c=chart_certificate(critical,vertices,F(1,3),F(1,2),False)
        g=chart_certificate(gap,vertices,F(1,2),F(1),True)
        rows.append({'simplex':i,'vertex_indices':indices,'critical':c,'gap':g})
    success=all(row[key]['strict_for_positive_sizes_and_strict_ratio'] for row in rows for key in ('critical','gap'))
    return {'version':1,'status':'BUILT_STRICT_CERTIFICATE_PENDING_INDEPENDENT_CHECK' if success else 'SIGN_OR_STRICTNESS_CERTIFICATE_FAILED',
            'scope':'hard1000/P10, soft contained in p10 A>B support, eight positive integer categories, c/h>0; complement by TP39',
            's':s,'triangle':triangle,'ordering':'A>B','event':'p10','phase':domain['phase'],
            'domain_digest':digest(domain),'critical_digest':polynomial_digest(critical),'gap_digest':polynomial_digest(gap),
            'removed_positive_size_factors':{'critical':cpower,'gap':gpower},
            'critical_lambda_interval':['1/3','1/2'],'gap_lambda_interval':['1/2','1'],'charts':rows,
            'total_basis_count':sum(row[key]['basis_count'] for row in rows for key in ('critical','gap'))}
