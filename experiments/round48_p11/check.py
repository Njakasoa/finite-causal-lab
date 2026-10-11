"""Independent count model and Pascal check of p11 critical positivity."""
from copy import deepcopy
from fractions import Fraction as F
from math import comb,factorial
from pathlib import Path
import argparse,json,signal,sys,time
from independent_critical import source
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'experiments/round47_critical'))
from pascal_coefficients import direct_coefficients
sys.path.insert(0,str(ROOT/'experiments/round39_central'))
from polynomial_exact import divide_linear,evaluate
from bernstein_exact import affine_integer,integer_from_bernstein
sys.path.insert(0,str(ROOT/'experiments/round40_central'))
from certificate_tools import digest,polynomial_digest
sys.path.insert(0,str(ROOT/'experiments/round40'))
from check_domains import audit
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
    poly = raw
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
               strict_for_positive_sizes_and_strict_ratio=True)
    # The barycentric center and t=1/2 are independent of all coefficient signs.
    parameters = tuple(sum(vertex[j] for vertex in vertices) / 5 for j in range(4))
    value = evaluate(raw, parameters + (F(1,2),))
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



def main():
 signal.alarm(540);start=time.monotonic();p=argparse.ArgumentParser();p.add_argument('--output',type=Path,default=HERE/'verification.json');args=p.parse_args()
 actual=json.loads((HERE/'critical_full.json').read_text())['records'];domains=json.loads((HERE/'domains.json').read_text())['domains'];wanted=[];values=[];geometry=[];hashes={}
 require([(d['s'],len(d['simplices'])) for d in domains]==[(-1,7),(1,3)],'domain signs and counts')
 for d in domains:
  for ordering in ('A<B','A>B'):
   c=deepcopy(d);c['ordering']=ordering;geometry.append(audit(c))
  raw=source(d['s']);poly=remove_total_once(raw);hashes[str(d['s'])]=polynomial_digest(raw)
  require((max(sum(k[:4]) for k in poly),max(k[4] for k in poly))==(17,6),'critical degrees')
  for j,ids in enumerate(d['simplices']):
   vs=[tuple(map(F,d['vertices'][i])) for i in ids];cert,val=coefficient_row(poly,vs,17,6,'critical')
   wanted.append(dict(s=d['s'],form='critical',simplex=j,positive_size_factors=1,certificate=cert));values.append(dict(s=d['s'],simplex=j,value=val))
   print(d['s'],j,'independent PASS',flush=True)
 require(actual==wanted,'independent certificate mismatch')
 rejected=[]
 for name,change in [('sign',lambda x:x[0].__setitem__('s',1)),('missing chart',lambda x:x.pop()),('chart index',lambda x:x[0].__setitem__('simplex',1)),('positive factor',lambda x:x[0].__setitem__('positive_size_factors',0)),('coefficient',lambda x:x[0]['certificate'].__setitem__('coefficient_digest','0'*64)),('degree',lambda x:x[0]['certificate'].__setitem__('parameter_degree',16)),('false strictness',lambda x:x[0]['certificate'].__setitem__('strict_for_positive_sizes_and_strict_ratio',False)),('missing zero face',lambda x:x[0]['certificate'].__setitem__('interior_zero_faces',[]))]:
  bad=deepcopy(actual);change(bad)
  try:require(bad==wanted,name)
  except ValueError:rejected.append(name)
  else:raise AssertionError(name)
 for name,change in [('shifted vertex',lambda d:d['vertices'][0].__setitem__(0,'1/997')),('missing simplex',lambda d:d['simplices'].pop()),('duplicate simplex',lambda d:d['simplices'].append(d['simplices'][0])),('false inequality',lambda d:d['inequalities'][0][1].__setitem__(0,'-1'))]:
  bad=deepcopy(domains[0]);change(bad)
  try:audit(bad)
  except (AssertionError,IndexError,ValueError):rejected.append(name)
  else:raise AssertionError(name)
 result=dict(status='PASS',theorem='P1148',basis_count=sum(r['certificate']['basis_count'] for r in wanted),positive_count=sum(r['certificate']['positive_count'] for r in wanted),zero_count=sum(r['certificate']['zero_count'] for r in wanted),parameter_faces_checked=310,geometry=geometry,source_digests=hashes,rational_evaluations=values,mutations_rejected=rejected,certificate_digest=digest(actual),scope='Independent category-count p11 model, reverse envelope and no-division identities, ten full-interval critical certificates, all parameter faces and both-order necessary-domain geometry; no claim of general central rationality.',elapsed_seconds=time.monotonic()-start)
 args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n');print(json.dumps(result,sort_keys=True))
if __name__=='__main__':main()
