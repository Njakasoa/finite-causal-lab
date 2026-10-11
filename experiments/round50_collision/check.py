"""Independent pair-difference model, Pascal coefficients, inverse, faces, scales.

Does not import the root builder, scalar model, count model or its converter.
It reconstructs all records from the explicit collision pair model.
"""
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
from pair_model import build, ROOT
from pascal_coefficients import direct_coefficients

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'experiments/round39_central'))
from polynomial_exact import divide_linear, evaluate
from bernstein_exact import affine_integer, integer_from_bernstein
sys.path.insert(0,str(ROOT/'experiments/round40_central'))
from certificate_tools import digest, polynomial_digest


def require(condition,message):
    if not condition:raise ValueError(message)


def change_interval(poly):
    out={}
    for key,value in poly.items():
        for j in range(key[4]+1):
            target=key[:4]+(j,)
            out[target]=out.get(target,F(0))+value*comb(key[4],j)*F(1,3)**(key[4]-j)*F(2,3)**j
    return {key:value for key,value in out.items() if value}


def parameter_faces(coefficients,degree,vertices):
    supports=[{i for i,power in enumerate((degree-sum(key[:4]),)+key[:4]) if power}
              for key,value in coefficients.items() if value>0]
    null=[]
    for mask in range(1,32):
        face={i for i in range(5) if mask>>i&1}
        if not any(support<=face for support in supports):null.append(mask)
    maximal=[mask for mask in null if not any(mask!=other and mask&other==mask for other in null)]
    rows=[]
    for mask in maximal:
        ids=[i for i in range(5) if mask>>i&1]
        vanishes=[]
        for name,row in [('p',(0,0,1,0)),('q',(0,0,0,1)),
                         ('2p-q',(0,0,2,-1)),('2q-p',(0,0,-1,2))]:
            if all(sum(F(a)*x for a,x in zip(row,vertices[i]))==0 for i in ids):vanishes.append(name)
        rows.append(dict(vertices=ids,excluded_by_strict_size_or_ratio=vanishes))
    require(all(row['excluded_by_strict_size_or_ratio'] for row in rows),'unexcluded null parameter face')
    return rows


def coefficient_row(raw,vertices):
    require((max(sum(k[:4]) for k in raw),max(k[4] for k in raw))==(8,8),'source degrees')
    power,scale=affine_integer(change_interval(raw),vertices,8)
    coefficients,base_scale=direct_coefficients(power,8,8)
    require(integer_from_bernstein(coefficients,8,8)==power,'inverse polynomial identity')
    require(all(value>0 for value in coefficients.values()),'negative Bernstein coefficient')
    faces=parameter_faces(coefficients,8,vertices)
    count=comb(12,4)*9
    record=dict(parameter_degree=8,lambda_degree=8,basis_count=count,positive_count=len(coefficients),
                negative_count=0,zero_count=count-len(coefficients),positive_scale=[scale,base_scale],
                power_digest=digest([(list(k),v) for k,v in sorted(power.items())]),
                coefficient_digest=digest([(list(k),v) for k,v in sorted(coefficients.items())]),
                negative_examples=[],interior_zero_faces=faces,lower_endpoint_zero_faces=[],
                strict_for_positive_sizes_and_strict_ratio=True)
    # Barycentric center with lambda=2/3, checked independently of signs.
    parameters=tuple(sum(vertex[j] for vertex in vertices)/5 for j in range(4))
    expected=evaluate(raw,parameters+(F(2,3),))
    numerator=0
    for key,coefficient in coefficients.items():
        exponents=(8-sum(key[:4]),)+key[:4]
        multinomial=factorial(8)
        for exponent in exponents:multinomial//=factorial(exponent)
        numerator+=coefficient*multinomial*comb(8,key[4])
    actual=F(numerator,scale*base_scale*5**8*2**8)
    require(actual==expected,'rational Bernstein scale evaluation')
    return record,str(expected)


def expected():
    domains=json.loads((HERE/'domains.json').read_text())['domains']
    require([(d['s'],len(d['simplices'])) for d in domains]==[(-1,35),(1,2)],'all37collision charts')
    records,values,sources=[],[],[]
    for domain in domains:
        model=build(domain['s'])
        scalar,remainder=divide_linear(model['J'],2,3)
        require(not remainder,'exact total factor')
        _,extra=divide_linear(scalar,2,3)
        require(bool(extra),'only one documented total factor')
        sources.append(dict(s=domain['s'],J=polynomial_digest(model['J']),J_over_T=polynomial_digest(scalar)))
        for i,ids in enumerate(domain['simplices']):
            vertices=[tuple(map(F,domain['vertices'][j])) for j in ids]
            record,value=coefficient_row(scalar,vertices)
            records.append(dict(s=domain['s'],simplex=i,certificate=record))
            values.append(dict(s=domain['s'],simplex=i,J_over_T=value))
    document=dict(version=1,theorem='LC50',status='BUILT_PENDING_INDEPENDENT_CHECK',
                motif='1000',triangle='low',collision='u=z,w=x',
                strict_low_triangle=False,signs=[-1,1],domain_digests=[digest(d) for d in domains],
                lambda_interval=['1/3','1'],removed_positive_factor='p+q',
                form='J=3q lambda C-2B(1-lambda)^2 Q',
                critical_definition='C=2Bprime A-B Aprime',
                scalar_relations=['X A=B','X Aprime=2Bprime','A>=0','B>=0','Q>=0'],
                stationarity_projection='W={u=z,w=x}; free theta,eta,kappa retained',
                normalized_matrix='Mhat=9pq(p+q) M',normalized_linear='B=3(p+q) bhat dot a',
                records=records,basis_count=164835,
                scope='Both signs, full four-line collision support, null masses and contained supports; closed low triangle. No global rationality or CP sufficiency asserted.')
    return document,values,sources


def inventory():
    document=json.loads((HERE/'manifest.json').read_text())
    owned=sorted(path.relative_to(ROOT).as_posix() for path in HERE.rglob('*')
                 if path.is_file() and '__pycache__' not in path.parts and path.name!='manifest.json')
    owned.append('proofs/low_collision_obstruction.md')
    require(sorted(owned)==sorted(row['path'] for row in document['files'] if row['role']=='owned'),'owned inventory completeness')
    for row in document['files']:
        require(hashlib.sha256((ROOT/row['path']).read_bytes()).hexdigest()==row['sha256'],'manifest mismatch: '+row['path'])
    return len(document['files'])


def main():
    signal.alarm(530)
    parser=argparse.ArgumentParser()
    parser.add_argument('--certificate',type=Path,default=HERE/'certificate.json')
    parser.add_argument('--output',type=Path,default=HERE/'verification.json')
    parser.add_argument('--baseline',action='store_true')
    args=parser.parse_args();start=time.monotonic()
    actual=json.loads(args.certificate.read_text())
    if args.baseline:
        files=inventory()
        require(actual['theorem']=='LC50' and actual['basis_count']==164835,'baseline scientific contract')
        print(json.dumps(dict(status='PASS',mode='frozen_inventory',files=files,elapsed_seconds=time.monotonic()-start),sort_keys=True));return
    wanted,values,sources=expected()
    require(actual==wanted,'independently reconstructed certificate differs')
    reference=json.loads((ROOT/'experiments/round50_scalar/check_J_charts.json').read_text())
    require(reference['records']==wanted['records'],'independent comparison to root37records')
    from check_reduction import audit_domain, audit_model
    domains=json.loads((HERE/'domains.json').read_text())['domains']
    geometry=[audit_domain(domain) for domain in domains]
    identities=[audit_model(s,compare=False) for s in (-1,1)]
    mutations=[
        ('wrong motif',lambda d:d.__setitem__('motif','1110')),
        ('wrong triangle',lambda d:d.__setitem__('triangle','high')),
        ('lost collision',lambda d:d.__setitem__('collision','lambda<nu')),
        ('lost negative sign',lambda d:d.__setitem__('signs',[1])),
        ('lost positive sign',lambda d:d.__setitem__('signs',[-1])),
        ('omitted chart',lambda d:d['records'].pop()),
        ('wrong simplex',lambda d:d['records'][0].__setitem__('simplex',35)),
        ('wrong scalar sign',lambda d:d.__setitem__('form','J=3q lambda C+2B(1-lambda)^2 Q')),
        ('wrong critical factor',lambda d:d.__setitem__('critical_definition','C=Bprime A-B Aprime')),
        ('lost total factor',lambda d:d.__setitem__('removed_positive_factor','1')),
        ('wrong lambda interval',lambda d:d.__setitem__('lambda_interval',['0','1'])),
        ('lost free mass',lambda d:d.__setitem__('stationarity_projection','kappa=0')),
        ('wrong stationarity scale',lambda d:d.__setitem__('normalized_linear','B=bhat dot a')),
        ('wrong matrix scale',lambda d:d.__setitem__('normalized_matrix','Mhat=3pq M')),
        ('changed domain',lambda d:d['domain_digests'].__setitem__(0,'0'*64)),
        ('wrong parameter degree',lambda d:d['records'][0]['certificate'].__setitem__('parameter_degree',7)),
        ('wrong lambda degree',lambda d:d['records'][0]['certificate'].__setitem__('lambda_degree',7)),
        ('changed normalization',lambda d:d['records'][0]['certificate']['positive_scale'].__setitem__(0,1)),
        ('changed coefficient',lambda d:d['records'][0]['certificate'].__setitem__('coefficient_digest','0'*64)),
        ('changed inverse',lambda d:d['records'][0]['certificate'].__setitem__('power_digest','0'*64)),
        ('unjustified strictness',lambda d:d['records'][0]['certificate'].__setitem__('interior_zero_faces',[])),
        ('lost semidefinite case',lambda d:d['scalar_relations'].__setitem__(2,'A>0 required')),
    ]
    rejected=[]
    for name,change in mutations:
        bad=deepcopy(actual);change(bad)
        try:require(bad==wanted,name)
        except ValueError:rejected.append(name)
        else:raise AssertionError('mutation survived: '+name)
    records=wanted['records']
    report=dict(status='PASS',theorem='LC50',certificate_digest=digest(wanted),
                basis_count=164835,positive_count=sum(r['certificate']['positive_count'] for r in records),
                zero_count=sum(r['certificate']['zero_count'] for r in records),charts=37,
                parameter_faces_checked=37*31,geometric_domains=geometry,
                polynomial_identities=identities,marginal_identities=32,
                rational_evaluations=values,independent_source_digests=sources,
                constructor_records_digest=digest(reference['records']),mutations_rejected=rejected,
                scope='Pair model independent of count45; exact Pascal reconstruction, inverse, faces and scales. No A,D or mass division.',
                elapsed_seconds=time.monotonic()-start)
    args.output.write_text(json.dumps(report,indent=2,sort_keys=True)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k not in ('rational_evaluations','polynomial_identities')},sort_keys=True))


if __name__=='__main__':main()
