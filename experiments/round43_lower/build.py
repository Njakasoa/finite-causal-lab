"""TG43: deterministic endpoint gap certificate, producer model40."""
from fractions import Fraction as F
from math import comb
from pathlib import Path
import argparse, json, signal, sys, time

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT/'experiments/round40_central'))
from line_symbolic import full_model
from polynomial_exact import plus, scaled
from bernstein_exact import affine_integer, integer_to_bernstein, integer_from_bernstein
from certificate_tools import digest, polynomial_digest, strip_positive_size, zero_faces
from classify_zeros import corner_substitution

NORMALIZATION = {'Mhat':'9pq(p+q)M', 'bhat':'3pq b',
                 'P':'(X,X-lambda U,lambda X,U,X)',
                 'G':'NU-NX', 'critical':'Nprime D-N Dprime'}


def endpoint(poly):
    result = {}
    for key,value in poly.items():
        k = key[:4]+(0,)
        result[k] = result.get(k,F(0))+value
    return {k:v for k,v in result.items() if v}


def chart(poly,domain,index):
    ids = domain['simplices'][index]
    vertices = [tuple(map(F,domain['vertices'][i])) for i in ids]
    n = max(sum(k[:4]) for k in poly)
    power,a = affine_integer(poly,vertices,n)
    bern,b = integer_to_bernstein(power,n,0)
    assert integer_from_bernstein(bern,n,0) == power
    assert all(v>0 for v in bern.values())
    faces = zero_faces(bern,n,vertices)
    corners = []
    for face in faces:
        if face['excluded_by_strict_size_or_ratio']:
            continue
        global_ids = [ids[i] for i in face['vertices']]
        for i in global_ids:
            alpha,rho,p,q = map(F,domain['vertices'][i])
            s = domain['s']
            assert 2*alpha+rho-F(2*s,3)*p+F(s,3)*q-1 == 0
            assert 1-alpha-2*rho+F(s,3)*p-F(2*s,3)*q == 0
        assert domain['event'] == 'p00'
        corners.append({'local_vertices':face['vertices'], 'global_vertices':global_ids,
                        'mu1_minus_one':'0', 'one_minus_mu2':'0'})
    count = comb(n+4,4)
    return {'simplex':index, 'vertex_indices':ids, 'parameter_degree':n,
            'lambda_degree':0, 'basis_count':count, 'positive_count':len(bern),
            'zero_count':count-len(bern), 'negative_count':0,
            'positive_scale':[a,b],
            'power_digest':digest([(list(k),v) for k,v in sorted(power.items())]),
            'coefficient_digest':digest([(list(k),str(F(v,a*b))) for k,v in sorted(bern.items())]),
            'maximal_zero_faces':faces, 'legitimate_corner_faces':corners}


def make_record(domain):
    s,event = domain['s'],domain['event']
    model = full_model(s,'low','A<B',event)
    gap,removed = strip_positive_size(endpoint(plus(model['NU'],scaled(model['NX'],-1))))
    assert removed == 1 and max(sum(k[:4]) for k in gap) == 6
    identities = None
    if event == 'p00':
        critical = endpoint(model['critical'])
        assert not corner_substitution(critical,s)
        assert not corner_substitution(gap,s)
        identities = {'substitution':{'alpha':'(1+s p)/3','rho':'(1-s q)/3'},
                      'critical_endpoint_digest':polynomial_digest(critical),
                      'critical_corner_zero':True, 'gap_corner_zero':True}
    rows = [chart(gap,domain,i) for i in range(len(domain['simplices']))]
    return {'s':s, 'event':event, 'phase':0 if event=='zero' else 2,
            'triangle':'low', 'ordering':'both', 'domain_digest':digest(domain),
            'removed_positive_size_factors':removed,
            'terminal_gap_digest':polynomial_digest(gap), 'corner_identities':identities,
            'charts':rows, 'basis_count':sum(r['basis_count'] for r in rows),
            'positive_count':sum(r['positive_count'] for r in rows),
            'zero_count':sum(r['zero_count'] for r in rows),
            'legitimate_corner_faces':sum(len(r['legitimate_corner_faces']) for r in rows)}


def make_certificate():
    domains = json.loads((ROOT/'experiments/round41/lower_domains.json').read_text())['domains']
    rows = [make_record(domain) for domain in domains]
    return {'version':1, 'status':'EXACT_TERMINAL_GAP_CERTIFICATE',
            'scope':'hard1000/P10; soft contained in lower zero or p00; eight positive integer categories, c,h>0',
            'normalization':NORMALIZATION, 'endpoint':'1',
            'strict_size_and_ratio':['p>0','q>0','2p-q>0','2q-p>0'],
            'conclusion':'G(1)>=0; C(1)<0 implies G(1)>0',
            'records':rows, 'charts':sum(len(r['charts']) for r in rows),
            'basis_count':sum(r['basis_count'] for r in rows),
            'positive_count':sum(r['positive_count'] for r in rows),
            'zero_count':sum(r['zero_count'] for r in rows)}


def main():
    signal.alarm(520)
    parser = argparse.ArgumentParser()
    parser.add_argument('--output',type=Path,default=HERE/'certificate.json')
    args = parser.parse_args()
    started = time.monotonic()
    certificate = make_certificate()
    args.output.write_text(json.dumps(certificate,sort_keys=True,indent=2)+'\n')
    print(json.dumps({'status':'BUILT', 'charts':certificate['charts'],
                      'basis_count':certificate['basis_count'],
                      'elapsed_seconds':time.monotonic()-started},sort_keys=True))


if __name__ == '__main__':
    main()
