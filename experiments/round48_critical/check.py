"""Independent high-plus45 model, direct Pascal coefficients, inverse, faces, mutations."""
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


def expected():
    data = sources()
    domain = next(d for d in json.loads((ROOT/'experiments/round39/line_domains.json').read_text())['domains']
                  if d['s']==1 and d['triangle']=='high' and d['event']=='p10' and d['ordering']=='A<B')
    required_ids = [[0,1,2,3,12],[0,1,2,9,14],[0,1,2,12,14],[0,1,8,9,14],
                    [0,1,8,11,13],[0,1,8,13,14],[0,1,12,13,14]]
    require(domain['simplices'][:7] == required_ids, 'all seven remaining charts')
    critical = remove_total_once(data['critical'])
    require((max(sum(k[:4]) for k in critical), max(k[4] for k in critical)) == (17,6), 'critical degrees')
    require((max(sum(k[:4]) for k in data['NZ']), max(k[4] for k in data['NZ'])) == (7,3), 'NZ degrees')
    charts, values = [], []
    for index, ids in enumerate(required_ids):
        vertices = [tuple(map(F, domain['vertices'][i])) for i in ids]
        nz, nv = coefficient_row(data['NZ'], vertices, 7, 3, 'NZ')
        c, cv = coefficient_row(critical, vertices, 17, 6, 'Cnu/T')
        charts.append(dict(simplex=index, vertex_indices=ids, records=[nz,c]))
        values.append(dict(simplex=index, NZ=nv, critical_over_T=cv))
        print(json.dumps(dict(simplex=index, status='EXACT_PASS', positive_count=nz['positive_count']+c['positive_count']), sort_keys=True), flush=True)
    doc = dict(version=1, theorem='MH48', s=1, triangle='high', event='p10', ordering='A<B',
               simplex_indices=list(range(7)), domain_digest=digest(domain),
               critical_sign=1, critical_identity='Cnu=2(NZ Ry-NX Ru)',
               removed_positive_factor='p+q', multiplier='1',
               raw_critical_digest=polynomial_digest(data['critical']), charts=charts,
               basis_count=sum(r['basis_count'] for c in charts for r in c['records']),
               scope='High-plus simplexes0..6 only. Cnu/T>0 contradicts the polynomial stationarity identity Cnu=0, including D=0. NZ is an auxiliary exact sign check. MS46 covers7..17 for the full domain; no mass corrector or critical inversion is used.')
    return doc, values, data['identity_names']


def inventory():
    doc = json.loads((HERE/'manifest.json').read_text())
    owned = sorted(path.relative_to(ROOT).as_posix() for path in HERE.rglob('*')
                   if path.is_file() and '__pycache__' not in path.parts and path.name != 'manifest.json')
    owned.append('proofs/middle_high_plus_obstruction.md')
    require(sorted(owned) == sorted(row['path'] for row in doc['files'] if row['role']=='owned'), 'owned inventory completeness')
    for row in doc['files']:
        require(hashlib.sha256((ROOT/row['path']).read_bytes()).hexdigest()==row['sha256'], 'manifest mismatch: '+row['path'])
    return len(doc['files'])


def main():
    signal.alarm(530)
    parser = argparse.ArgumentParser()
    parser.add_argument('--certificate',type=Path,default=HERE/'certificate.json')
    parser.add_argument('--output',type=Path,default=HERE/'verification.json')
    parser.add_argument('--baseline',action='store_true')
    args = parser.parse_args(); start = time.monotonic()
    actual = json.loads(args.certificate.read_text())
    if args.baseline:
        files=inventory()
        require(actual['theorem']=='MH48' and actual['basis_count']==302505, 'baseline scientific contract')
        print(json.dumps(dict(status='PASS',mode='frozen_inventory',files=files,elapsed_seconds=time.monotonic()-start),sort_keys=True))
        return
    wanted, values, identities = expected()
    require(actual == wanted, 'independently reconstructed certificate differs')
    changes = [
        ('wrong population sign', lambda d: d.__setitem__('s',-1)),
        ('wrong soft triangle', lambda d: d.__setitem__('triangle','low')),
        ('wrong contrast order', lambda d: d.__setitem__('ordering','A>B')),
        ('wrong line event', lambda d: d.__setitem__('event','p01')),
        ('omitted remaining chart', lambda d: d['charts'].pop()),
        ('wrong remaining simplex list', lambda d: d['simplex_indices'].pop()),
        ('wrong simplex index', lambda d: d['charts'][0].__setitem__('simplex',7)),
        ('changed vertices', lambda d: d['charts'][0]['vertex_indices'].reverse()),
        ('wrong critical sign', lambda d: d.__setitem__('critical_sign',-1)),
        ('wrong envelope identity', lambda d: d.__setitem__('critical_identity','Cnu=2(NZ Ry+NX Ru)')),
        ('lost total factor', lambda d: d.__setitem__('removed_positive_factor','1')),
        ('spurious nonconstant multiplier', lambda d: d.__setitem__('multiplier','1-nu')),
        ('omitted auxiliary NZ record', lambda d: d['charts'][0]['records'].pop(0)),
        ('wrong NZ interval', lambda d: d['charts'][0]['records'][0].__setitem__('nu_interval',['0','1'])),
        ('wrong critical interval', lambda d: d['charts'][0]['records'][1].__setitem__('nu_interval',['0','1'])),
        ('wrong degree', lambda d: d['charts'][1]['records'][1].__setitem__('parameter_degree',16)),
        ('changed coefficient normalization', lambda d: d['charts'][2]['records'][1]['positive_scale'].__setitem__(0,1)),
        ('changed NZ coefficient', lambda d: d['charts'][3]['records'][0].__setitem__('coefficient_digest','0'*64)),
        ('changed critical coefficient', lambda d: d['charts'][4]['records'][1].__setitem__('coefficient_digest','0'*64)),
        ('changed inverse identity', lambda d: d['charts'][5]['records'][1].__setitem__('power_digest','0'*64)),
        ('false strict face', lambda d: d['charts'][6]['records'][1].__setitem__('interior_zero_faces',[])),
        ('changed critical source', lambda d: d.__setitem__('raw_critical_digest','0'*64)),
    ]
    rejected=[]
    for name, change in changes:
        mutated=deepcopy(actual);change(mutated)
        try:
            require(mutated==wanted,name)
        except ValueError:
            rejected.append(name)
        else:
            raise AssertionError('accepted mutation: '+name)
    report=dict(status='PASS',theorem='MH48',basis_count=wanted['basis_count'],forms=14,
                positive_count=sum(r['positive_count'] for c in wanted['charts'] for r in c['records']),
                zero_count=sum(r['zero_count'] for c in wanted['charts'] for r in c['records']),
                parameter_faces_checked=434, polynomial_identities=identities,
                rational_evaluations=values,mutations_rejected=rejected,certificate_digest=digest(actual),
                scope='Category-count model45, 17 exact polynomial identities, direct Pascal binomial coefficients, inverse identities, 434 parameter faces and 14 rational scale evaluations. No model40, reverse46 or builder imported.',
                elapsed_seconds=time.monotonic()-start)
    args.output.write_text(json.dumps(report,sort_keys=True,indent=2)+'\n')
    print(json.dumps(report,sort_keys=True))


if __name__=='__main__':
    main()
