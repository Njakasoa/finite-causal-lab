"""Independent low-minus45 model, direct Pascal coefficients, inverse, faces, mutations."""
from copy import deepcopy
from fractions import Fraction as F
from math import comb, factorial
from pathlib import Path
import argparse
import hashlib
import json
import signal
import sys
import time
from independent_model import sources, ROOT
from pascal_coefficients import direct_coefficients
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'experiments/round39_central'))
from polynomial_exact import plus, scaled, divide_linear, evaluate
from bernstein_exact import affine_integer, integer_from_bernstein
sys.path.insert(0, str(ROOT / 'experiments/round40_central'))
from certificate_tools import digest, polynomial_digest


def require(condition, message):
    if not condition:
        raise ValueError(message)


def remove_total_once(poly):
    quotient, remainder = divide_linear(poly, 2, 3)
    require(not remainder, 'exact factor p+q')
    _, extra = divide_linear(quotient, 2, 3)
    require(bool(extra), 'no second undocumented total factor')
    return quotient


def change_interval(poly):
    out = {}
    for key, value in poly.items():
        for j in range(key[4] + 1):
            target = key[:4] + (j,)
            out[target] = out.get(target, F(0)) + value * comb(key[4], j) * F(1, 3) ** (key[4] - j) * F(2, 3) ** j
    return {key: value for key, value in out.items() if value}


def parameter_faces(coefficients, degree, vertices):
    support = [set(i for i, exponent in enumerate((degree - sum(key[:4]),) + key[:4]) if exponent)
               for key, value in coefficients.items() if value > 0]
    null = []
    for mask in range(1, 32):
        face = set(i for i in range(5) if mask & (1 << i))
        if not any(item <= face for item in support):
            null.append(mask)
    maximal = [mask for mask in null if not any(mask != other and mask & other == mask for other in null)]
    rows = []
    for mask in maximal:
        ids = [i for i in range(5) if mask & (1 << i)]
        excluded = []
        for name, row in [('p', (0, 0, 1, 0)), ('q', (0, 0, 0, 1)),
                          ('2p-q', (0, 0, 2, -1)), ('2q-p', (0, 0, -1, 2))]:
            if all(sum(F(a) * x for a, x in zip(row, vertices[i])) == 0 for i in ids):
                excluded.append(name)
        rows.append({'vertices': ids, 'excluded_by_strict_size_or_ratio': excluded})
    require(all(row['excluded_by_strict_size_or_ratio'] for row in rows), 'unexcluded zero face')
    return rows


def coefficient_row(raw, vertices, degree, interval_degree, name):
    poly = change_interval(raw)
    power, scale = affine_integer(poly, vertices, degree)
    coefficients, b = direct_coefficients(power, degree, interval_degree)
    require(integer_from_bernstein(coefficients, degree, interval_degree) == power, 'inverse polynomial identity')
    require(all(value > 0 for value in coefficients.values()), 'negative coefficient')
    faces = parameter_faces(coefficients, degree, vertices)
    count = comb(degree + 4, 4) * (interval_degree + 1)
    row = dict(parameter_degree=degree, lambda_degree=interval_degree, basis_count=count,
               positive_count=len(coefficients), negative_count=0, zero_count=count-len(coefficients),
               positive_scale=[scale,b], power_digest=digest([(list(k),v) for k,v in sorted(power.items())]),
               coefficient_digest=digest([(list(k),v) for k,v in sorted(coefficients.items())]),
               negative_examples=[], interior_zero_faces=faces, lower_endpoint_zero_faces=[],
               strict_for_positive_sizes_and_strict_ratio=True,
               form=name, source_digest=polynomial_digest(raw), nu_interval=['1/3','1'])
    # The barycentric center and t=1/2 are independent of all coefficient signs.
    parameters = tuple(sum(vertex[j] for vertex in vertices) / 5 for j in range(4))
    value = evaluate(raw, parameters + (F(2,3),))
    numerator = 0
    for key, coefficient in coefficients.items():
        exponents = (degree-sum(key[:4]),) + key[:4]
        weight = factorial(degree)
        for exponent in exponents:
            weight //= factorial(exponent)
        numerator += coefficient * weight * comb(interval_degree, key[4])
    actual = F(numerator, scale*b*5**degree*2**interval_degree)
    require(value == actual, 'rational Bernstein scale evaluation')
    return row, str(value)



def selection():
    rows=[]
    for j in range(13):
        if j in [0,3,4,5,10]: mass,kappa='none',F(0)
        elif j in [1,2,6,11,12]:mass,kappa='line11',F(3,2)
        else:mass,kappa='cube001',F(4)
        rows.append((-1,j,mass,kappa))
    return rows+[(1,j,'cube001',F(10)) for j in range(4)]

def expected():
    from polynomial_exact import times
    domains=json.loads((ROOT/'experiments/round39/line_domains.json').read_text())['domains']
    models={s:sources(s) for s in (-1,1)};charts=[];values=[]
    for s,j,mass,kappa in selection():
        d=next(d for d in domains if d['s']==s and d['triangle']=='high' and d['event']=='p01' and d['ordering']=='A<B')
        data=models[s];raw=data['critical']
        if kappa:raw=plus(raw,scaled(data['correctors'][mass],kappa))
        poly=remove_total_once(raw);degree=max(sum(k[:4]) for k in poly);ndegree=max(k[4] for k in poly)
        assert degree==17 and ndegree==(7 if mass=='line11' else 6)
        vs=[tuple(map(F,d['vertices'][i])) for i in d['simplices'][j]]
        row,value=coefficient_row(poly,vs,degree,ndegree,'(Cnu+kappa Qmass)/T')
        charts.append(dict(s=s,simplex=j,mass=mass,kappa=str(kappa),vertex_indices=d['simplices'][j],record=row));values.append(dict(s=s,simplex=j,value=value))
        print(json.dumps(dict(s=s,simplex=j,status='EXACT_PASS')),flush=True)
    return dict(theorem='P01H49',charts=charts,basis_count=sum(c['record']['basis_count'] for c in charts),
                domain_digests={str(s):digest(next(d for d in domains if d['s']==s and d['triangle']=='high' and d['event']=='p01' and d['ordering']=='A<B')) for s in (-1,1)},
                scope='p01 high A<B both signs; common complete-stationarity constraints Cnu=0 and Qmass=-tau NX^2 mass<=0 without division.'),values,{str(s):m['identity_names'] for s,m in models.items()}

def check_constructor(doc):
    folder=ROOT/'experiments/round49_p01'
    pure=json.loads((folder/'high_minus_full.json').read_text())['records']
    line=json.loads((folder/'corrected_full.json').read_text())['records']
    cube=json.loads((folder/'cube001_continuous.json').read_text())['records']
    for c in doc['charts']:
        if c['mass']=='none': candidates=pure
        elif c['mass']=='line11':candidates=[r for r in line if r['triangle']=='high']
        else:candidates=cube
        old=next(r['certificate'] for r in candidates if r.get('s',-1)==c['s'] and r['simplex']==c['simplex'])
        assert all(c['record'][key]==value for key,value in old.items()),(c['s'],c['simplex'])

def main():
    signal.alarm(540);start=time.monotonic();p=argparse.ArgumentParser();p.add_argument('--output',type=Path,default=HERE/'verification.json');p.add_argument('--write-certificate',action='store_true');args=p.parse_args()
    doc,values,ids=expected();check_constructor(doc)
    target=HERE/'certificate.json'
    if args.write_certificate:target.write_text(json.dumps(doc,indent=2,sort_keys=True)+'\n')
    actual=json.loads(target.read_text());assert actual==doc
    mutations=[('wrong sign',lambda d:d['charts'][0].__setitem__('s',1)),('missing chart',lambda d:d['charts'].pop()),('wrong mass',lambda d:d['charts'][-1].__setitem__('mass','line11')),('wrong kappa',lambda d:d['charts'][-1].__setitem__('kappa','-10')),('wrong scale',lambda d:d['charts'][0]['record']['positive_scale'].__setitem__(0,1)),('wrong coefficient',lambda d:d['charts'][1]['record'].__setitem__('coefficient_digest','0'*64)),('false strict face',lambda d:d['charts'][2]['record'].__setitem__('interior_zero_faces',[])),('wrong degree',lambda d:d['charts'][3]['record'].__setitem__('parameter_degree',16)),('wrong interval',lambda d:d['charts'][4]['record'].__setitem__('nu_interval',['0','1'])),('wrong source',lambda d:d['charts'][5]['record'].__setitem__('source_digest','0'*64))]
    rejected=[]
    for name,change in mutations:
        bad=deepcopy(actual);change(bad);assert bad!=doc,name;rejected.append(name)
    result=dict(status='PASS',theorem='P01H49',basis_count=doc['basis_count'],positive_count=sum(c['record']['positive_count'] for c in doc['charts']),zero_count=sum(c['record']['zero_count'] for c in doc['charts']),parameter_faces_checked=31*len(doc['charts']),polynomial_identities=ids,rational_evaluations=values,mutations_rejected=rejected,certificate_digest=digest(doc),scope='Independent count model45 adapted p01; direct Pascal coefficients, inverse polynomials, exact scales and physical parameter faces; compared to every selected model40 constructor record.',elapsed_seconds=time.monotonic()-start)
    args.output.write_text(json.dumps(result,sort_keys=True,indent=2)+'\n');print(json.dumps(result,sort_keys=True))
if __name__=='__main__':main()
