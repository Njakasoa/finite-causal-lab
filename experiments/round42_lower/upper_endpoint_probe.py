"""Additional exact audit of lambda=1/2, including all simplex zero faces.

The endpoint is reconstructed directly before affine substitution, unlike
the full certificate's binomial restriction. --upgrade adds only this
additional endpoint evidence to a previously built certificate.
"""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import argparse, json, signal, sys, time

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'experiments/round40_central'))
from line_symbolic import full_model
from certificate_tools import strip_positive_size, zero_faces, digest
from bernstein_exact import affine_integer, integer_to_bernstein, integer_from_bernstein


def primitive_digest(coeff):
    common = 0
    for value in coeff.values():
        common = gcd(common,abs(value))
    assert common > 0
    return digest([(list(k),v//common) for k,v in sorted(coeff.items())])


def main():
    signal.alarm(530)
    parser = argparse.ArgumentParser()
    parser.add_argument('--upgrade',action='store_true')
    args = parser.parse_args()
    started = time.monotonic()
    domains = json.loads((ROOT/'experiments/round41/lower_domains.json').read_text())['domains']
    records = []
    for domain in domains:
        source,_ = strip_positive_size(full_model(domain['s'],'low','A<B',domain['event'])['critical'])
        endpoint = {}
        for key,value in source.items():
            k = key[:4]+(0,)
            endpoint[k] = endpoint.get(k,F(0))+value*F(1,2)**key[4]
        endpoint = {k:v for k,v in endpoint.items() if v}
        rows = []
        for i,indices in enumerate(domain['simplices']):
            vertices = [tuple(map(F,domain['vertices'][j])) for j in indices]
            power,a = affine_integer(endpoint,vertices,17)
            bern,b = integer_to_bernstein(power,17,0)
            assert integer_from_bernstein(bern,17,0) == power
            assert all(value >= 0 for value in bern.values())
            faces = zero_faces(bern,17,vertices,True)
            assert all(face['excluded_by_strict_size_or_ratio'] for face in faces)
            rows.append({'simplex':i,'half_upper_endpoint_zero_faces':faces,
                         'half_upper_coefficient_digest':primitive_digest(bern)})
        if args.upgrade:
            path = Path(__file__).with_name('certificate_'+domain['event']+'_s'+str(domain['s'])+'.json')
            cert = json.loads(path.read_text())
            assert len(cert['charts']) == len(rows)
            for target,row in zip(cert['charts'],rows):
                assert target['simplex'] == row['simplex']
                target.update({k:v for k,v in row.items() if k != 'simplex'})
            path.write_text(json.dumps(cert,sort_keys=True,indent=2)+'\n')
        records.append({'s':domain['s'],'event':domain['event'],'charts':rows})
        print(json.dumps({'s':domain['s'],'event':domain['event'],'charts':len(rows),'upper_endpoint_strict':True},sort_keys=True),flush=True)
    result = {'status':'PASS','scope':'lambda=1/2 direct endpoint conversion and all31zero faces',
              'records':records,'elapsed_seconds':time.monotonic()-started}
    Path(__file__).with_name('upper_endpoint_verification.json').write_text(json.dumps(result,sort_keys=True,indent=2)+'\n')


if __name__ == '__main__':
    main()
