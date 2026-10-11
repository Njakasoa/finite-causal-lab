"""Independent low-minus p01 category-count45 model, direct Pascal coefficients, inverse, faces, mutations."""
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


TARGET = list(range(17))
REQUIRED_IDS = [[0, 1, 2, 3, 7], [0, 1, 2, 7, 8], [0, 1, 2, 8, 9], [0, 1, 3, 4, 7], [0, 1, 4, 7, 8], [0, 1, 4, 8, 9], [0, 2, 5, 12, 13], [0, 2, 8, 9, 13], [0, 2, 8, 12, 13], [0, 4, 7, 8, 12], [0, 4, 7, 10, 11], [0, 4, 7, 10, 12], [0, 4, 8, 9, 13], [0, 4, 8, 12, 13], [0, 4, 10, 11, 13], [0, 4, 10, 12, 13], [0, 6, 7, 10, 11]]

def expected():
    data = sources()
    domain = next(d for d in json.loads((ROOT/'experiments/round39/line_domains.json').read_text())['domains']
                  if d['s']==-1 and d['triangle']=='low' and d['event']=='p01' and d['ordering']=='A<B')
    require([domain['simplices'][i] for i in TARGET] == REQUIRED_IDS, 'all seventeen p01 charts')
    combined = remove_total_once(data['combined'])
    require((max(sum(k[:4]) for k in combined),max(k[4] for k in combined))==(17,7),'combined degrees')
    charts, values = [], []
    for index, ids in zip(TARGET,REQUIRED_IDS):
        vertices = [tuple(map(F,domain['vertices'][i])) for i in ids]
        row, value = coefficient_row(combined,vertices,17,7,'(Cnu+3NXH/2)/T')
        charts.append(dict(simplex=index,vertex_indices=ids,records=[row]))
        values.append(dict(simplex=index,combined_over_T=value))
        print(json.dumps(dict(simplex=index,status='EXACT_PASS',positive_count=row['positive_count']),sort_keys=True),flush=True)
    doc = dict(version=1,theorem='P01L49',status='BUILT_PENDING_INDEPENDENT_CHECK',s=-1,triangle='low',event='p01',ordering='A<B',
               simplex_indices=TARGET,domain_digest=digest(domain),critical_sign=1,critical_identity='Cnu=2(NZ Ry-NX Ru)',
               removed_positive_factor='p+q',mass_square_identity='NX H=-tau NX^2 m11',multiplier='3 NX/2',
               raw_critical_digest=polynomial_digest(data['critical']),raw_H_digest=polynomial_digest(data['H']),raw_NX_digest=polynomial_digest(data['NX']),
               charts=charts,basis_count=sum(c['records'][0]['basis_count'] for c in charts),
               scope='All seventeen low-minus p01 simplexes. Cnu=0 and NX H=-tau NX^2 m11<=0 follow from full stationarity without division, including D=0 and NX=0. The positive certificate contradicts both simultaneously. No NZ sign is required.')
    return doc,values,data['identity_names']


REFERENCE = ROOT/'experiments/round49_p01/corrected_full.json'


def compare_root(wanted):
    raw=json.loads(REFERENCE.read_text())
    selected=[row for row in raw['records'] if row['s']==-1 and row['triangle']=='low']
    require(len(selected)==17 and [row['simplex'] for row in selected]==TARGET,'root constructor complete p01 low domain')
    for chart,row in zip(wanted['charts'],selected):
        require(row['corrector']=='-NX mass11_numerator' and row['coefficient']=='3/2','root mass-square convention')
        base={key:value for key,value in chart['records'][0].items() if key not in ('form','source_digest','nu_interval')}
        require(base==row['certificate'],'root constructor coefficient reconstruction')
    return dict(status='PASS',source='experiments/round49_p01/corrected_full.json',charts=17,low_records_digest=digest(selected))


def check_geometry():
    sys.path.insert(0,str(ROOT/'experiments/round40'))
    from check_domains import audit
    domain=next(d for d in json.loads((ROOT/'experiments/round39/line_domains.json').read_text())['domains']
                if d['s']==-1 and d['triangle']=='low' and d['event']=='p01' and d['ordering']=='A<B')
    result=audit(domain)
    saved=json.loads((HERE/'domain_verification.json').read_text())
    require(saved['status']=='PASS' and saved['domains']==[result],'independent geometric reconstruction')
    rejected=[]
    for name,change in [
        ('shifted vertex',lambda d:d['vertices'][0].__setitem__(0,'1/997')),
        ('missing simplex',lambda d:d['simplices'].pop()),
        ('duplicate simplex',lambda d:d['simplices'].append(d['simplices'][0])),
        ('false inequality',lambda d:d['inequalities'][0][1].__setitem__(0,'-1'))]:
        mutated=deepcopy(domain);change(mutated)
        try:audit(mutated)
        except (AssertionError,IndexError):rejected.append(name)
        else:raise AssertionError('accepted geometry mutation: '+name)
    return dict(status='PASS',domain=result,mutations_rejected=rejected)


def inventory():
    doc=json.loads((HERE/'manifest.json').read_text())
    owned=sorted(path.relative_to(ROOT).as_posix() for path in HERE.rglob('*')
                 if path.is_file() and '__pycache__' not in path.parts and path.name!='manifest.json')
    owned.append('proofs/p01_low_minus_obstruction.md')
    require(sorted(owned)==sorted(row['path'] for row in doc['files'] if row['role']=='owned'),'owned inventory completeness')
    for row in doc['files']:
        require(hashlib.sha256((ROOT/row['path']).read_bytes()).hexdigest()==row['sha256'],'manifest mismatch: '+row['path'])
    return len(doc['files'])


def main():
    signal.alarm(530)
    parser=argparse.ArgumentParser();parser.add_argument('--certificate',type=Path,default=HERE/'certificate.json')
    parser.add_argument('--output',type=Path,default=HERE/'verification.json');parser.add_argument('--baseline',action='store_true')
    args=parser.parse_args();start=time.monotonic();actual=json.loads(args.certificate.read_text())
    if args.baseline:
        files=inventory();require(actual['theorem']=='P01L49' and actual['basis_count']==813960,'baseline scientific contract')
        print(json.dumps(dict(status='PASS',mode='frozen_inventory',files=files,elapsed_seconds=time.monotonic()-start),sort_keys=True));return
    wanted,values,identities=expected()
    require(actual==wanted,'independently reconstructed certificate differs')
    construction=compare_root(wanted)
    geometry=check_geometry()
    changes=[
      ('wrong population sign',lambda d:d.__setitem__('s',1)),
      ('wrong soft triangle',lambda d:d.__setitem__('triangle','high')),
      ('wrong contrast order',lambda d:d.__setitem__('ordering','A>B')),
      ('wrong line event',lambda d:d.__setitem__('event','p10')),
      ('omitted remaining chart',lambda d:d['charts'].pop()),
      ('wrong remaining simplex list',lambda d:d['simplex_indices'].pop()),
      ('wrong simplex index',lambda d:d['charts'][0].__setitem__('simplex',17)),
      ('changed vertices',lambda d:d['charts'][0]['vertex_indices'].reverse()),
      ('wrong critical sign',lambda d:d.__setitem__('critical_sign',-1)),
      ('wrong envelope identity',lambda d:d.__setitem__('critical_identity','Cnu=2(NZ Ry+NX Ru)')),
      ('lost total factor',lambda d:d.__setitem__('removed_positive_factor','1')),
      ('wrong positive scalar',lambda d:d.__setitem__('multiplier','13 NX/8')),
      ('wrong square-mass sign',lambda d:d.__setitem__('mass_square_identity','NX H=+tau NX^2 m11')),
      ('wrong scalar positivity',lambda d:d.__setitem__('multiplier','-3 NX/2')),
      ('omitted combined record',lambda d:d['charts'][0]['records'].pop()),
      ('wrong nu interval',lambda d:d['charts'][0]['records'][0].__setitem__('nu_interval',['0','1'])),
      ('wrong parameter degree',lambda d:d['charts'][1]['records'][0].__setitem__('parameter_degree',16)),
      ('wrong nu degree',lambda d:d['charts'][1]['records'][0].__setitem__('lambda_degree',6)),
      ('changed coefficient normalization',lambda d:d['charts'][2]['records'][0]['positive_scale'].__setitem__(0,1)),
      ('changed coefficient',lambda d:d['charts'][3]['records'][0].__setitem__('coefficient_digest','0'*64)),
      ('changed inverse identity',lambda d:d['charts'][4]['records'][0].__setitem__('power_digest','0'*64)),
      ('false strict face',lambda d:d['charts'][5]['records'][0].__setitem__('interior_zero_faces',[])),
      ('changed critical source',lambda d:d.__setitem__('raw_critical_digest','0'*64)),
      ('changed mass source',lambda d:d.__setitem__('raw_H_digest','0'*64)),
      ('changed adjugate source',lambda d:d.__setitem__('raw_NX_digest','0'*64)),
    ]
    rejected=[]
    for name,change in changes:
        mutated=deepcopy(actual);change(mutated)
        try:require(mutated==wanted,name)
        except ValueError:rejected.append(name)
        else:raise AssertionError('accepted mutation: '+name)
    report=dict(status='PASS',theorem='P01L49',basis_count=wanted['basis_count'],forms=17,
                positive_count=sum(c['records'][0]['positive_count'] for c in wanted['charts']),
                zero_count=sum(c['records'][0]['zero_count'] for c in wanted['charts']),
                parameter_faces_checked=527,polynomial_identities=identities,rational_evaluations=values,
                mutations_rejected=rejected,certificate_digest=digest(actual),construction_comparison=construction,geometry=geometry,
                scope='Category-count model45, exact polynomial identities including hard line11 marginal, direct Pascal binomial coefficients, inverse identities,527parameter faces and17rational scale evaluations. No model40, reverse46 or builder imported. Square-mass sign is analytic without division.',
                elapsed_seconds=time.monotonic()-start)
    args.output.write_text(json.dumps(report,sort_keys=True,indent=2)+'\n');print(json.dumps(report,sort_keys=True))
if __name__=='__main__':main()
