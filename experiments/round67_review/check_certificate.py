"""Independent exact audit of all-mass separators, geometry and arithmetic faces."""
import argparse
from fractions import Fraction as F
import hashlib
import json
from math import comb
from pathlib import Path
import signal
import time

from experiments.round62_pure_cube.probe_universal import affine_integer, bernstein
from experiments.round63_review.transforms import direct_affine, invert_bernstein
from experiments.round64_review.coverage import verify as verify_coverage
from experiments.round66_review.model import reconstruct, margin_rows
from experiments.round67_review.full_stationarity import mass_polynomials
from experiments.round67_review.strict_faces import verify as verify_strict_faces

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
CERTIFICATE = ROOT / 'experiments/round67_co/certificate.json'


def independent_co_substitution(poly):
    """Direct binomials: a=(1+tau)/2 and 6q*t=3q+(3q+2tau(p+q))*v.

    All input polynomials have t-degree at most one. No Poly substitution
    or root67 transform is used. The result is exactly 6q times the input.
    """
    answer = {}
    for powers, value in poly.items():
        assert powers[5] in (0, 1)
        for exponent in range(powers[4] + 1):
            coefficient = value * F(comb(powers[4], exponent), 2 ** powers[4])
            if powers[5] == 0:
                options = ((0, 1, 0, 0, 6),)
            else:
                options = ((0, 1, 0, 0, 3), (0, 1, 0, 1, 3),
                           (1, 0, 1, 1, 2), (0, 1, 1, 1, 2))
            for dp, dq, da, dv, scale in options:
                key = powers[:2] + (powers[2] + dp, powers[3] + dq, exponent + da, dv)
                answer[key] = answer.get(key, F(0)) + coefficient * scale
    return {key: value for key, value in answer.items() if value}


def combine(polys, multipliers):
    out = {}
    for poly, scalar in zip(polys, multipliers):
        if not scalar:
            continue
        for key, value in poly.items():
            out[key] = out.get(key, F(0)) + scalar * value
    return {key: value for key, value in out.items() if value}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, default=HERE / 'certificate_verification.json')
    args = parser.parse_args()
    signal.alarm(540)
    started = time.monotonic()
    cert = json.loads(CERTIFICATE.read_text())
    assert cert['equations'] == ['angular', 'radial']
    assert cert['combination'] == 'orientation*angular+c*radial-sum(d_i*N_i)'
    assert cert['multipliers_nonnegative'] is True
    assert cert['contrast_interval'] == ['1/2', '1'] and cert['upper_endpoint_excluded'] is True
    assert cert['t_interval'] == ['1/2', '(2*a*(p+q)+2*q-p)/(3*q)']
    assert cert['positive_denominator_cleared'] == '6*q' and cert['parameter_interval'] == ['0', '1']
    assert cert['exceptional_profile_policy'] == '56+ only: singleton noninteger profile or CP obstruction, verified from coordinates'
    assert [(case['index'], case['sign']) for case in cert['cases']] == [(56, -1), (56, 1), (57, 1)]
    records, geometries = [], []
    for case in cert['cases']:
        index, sign = case['index'], case['sign']
        data = mass_polynomials(index, sign)
        original = reconstruct(index, sign, 0, 0, 0)
        domain = case['domain']
        geometry = verify_coverage(domain, margin_rows(original, sign))
        geometries.append({'index': index, 'sign': sign, **geometry})
        names = [f"mass{row['layer']}:{row['kind']}{row['cell']}" for row in data['mass_numerators']]
        names += ['r_w', 'X<=1/2', 'w<=1/2']
        assert names == case['nonnegative_polynomials']
        raw = [data['angular'], data['radial']]
        raw += [row['reduced_numerator'] for row in data['mass_numerators']]
        raw += [data['r_w'], data['scale_bounds']['X'], data['scale_bounds']['w']]
        polys = [independent_co_substitution(P.terms) for P in raw]
        degree = max(sum(k[:4]) for P in polys for k in P)
        adegree = max(k[4] for P in polys for k in P)
        assert (degree, adegree, case['v_degree']) == (case['profile_degree'], case['a_degree'], 1)
        assert (degree, adegree) == (8, 4)
        points = [tuple(map(F, point)) for point in domain['vertices']]
        expected = {tuple(simplex) for simplex in domain['simplices']}
        seen = set()
        for cell in case['cells']:
            simplex = tuple(cell['simplex'])
            assert simplex in expected and simplex not in seen
            seen.add(simplex)
            orientation = cell['orientation']
            assert orientation in (-1, 1)
            c = F(cell['c'])
            multipliers = list(map(F, cell['d']))
            assert len(multipliers) == 17 and all(d >= 0 for d in multipliers)
            P = combine(polys, [F(orientation), c] + [-d for d in multipliers])
            assert P
            vertices = [points[i] for i in simplex]
            vertices += [vertices[0]] * (5 - len(vertices))
            direct, scale = direct_affine(P, vertices, degree)
            forward, other_scale = affine_integer(P, vertices, degree)
            assert direct == forward and scale == other_scale
            coefficients, extra = bernstein(forward, degree, (adegree, 1))
            assert invert_bernstein(coefficients, degree, (adegree, 1)) == {k: v * extra for k, v in direct.items()}
            assert all(value >= 0 for value in coefficients.values())
            faces = [verify_strict_faces({k: v for k, v in coefficients.items() if k[5] == endpoint},
                                        vertices, degree, index, sign) for endpoint in (0, 1)]
            rational = [[list(k), str(F(v, scale * extra))] for k, v in sorted(coefficients.items()) if v]
            records.append({'index': index, 'sign': sign, 'simplex': simplex,
                            'orientation': orientation, 'c': str(c), 'd': list(map(str, multipliers)),
                            'coefficient_slots': comb(degree + 4, 4) * (adegree + 1) * 2,
                            'positive_coefficients': len(rational), 'excluded_faces_by_v_endpoint': faces,
                            'rational_coefficient_sha256': hashlib.sha256(json.dumps(rational, separators=(',', ':')).encode()).hexdigest()})
        assert seen == expected
        print(index, sign, len(seen), 'PASS', flush=True)
    assert len(records) == 80
    exceptional = [dict(index=row['index'], sign=row['sign'], simplex=row['simplex'], v_endpoint=endpoint, **face)
                   for row in records for endpoint, faces in enumerate(row['excluded_faces_by_v_endpoint'])
                   for face in faces if 'arithmetic_exception' in face]
    assert len(exceptional) == 3 and all(e['v_endpoint'] == 0 for e in exceptional)
    report = {'status': 'PASS_INDEPENDENT_EXACT_FULL_MASS_CERTIFICATE',
              'scope': 'hard00, strict1000; T3; eight positive integer CP populations; all endpoint masses and singular matrices retained',
              'geometries': geometries, 'cells': len(records),
              'coefficient_slots': sum(row['coefficient_slots'] for row in records),
              'positive_coefficients': sum(row['positive_coefficients'] for row in records),
              'excluded_faces': sum(len(faces) for row in records for faces in row['excluded_faces_by_v_endpoint']),
              'arithmetic_exceptional_faces': exceptional, 'rows': records,
              'certificate_sha256': hashlib.sha256(CERTIFICATE.read_bytes()).hexdigest(),
              'elapsed_seconds': time.monotonic() - started}
    args.output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + '\n')
    print(json.dumps({k: v for k, v in report.items() if k not in ('rows', 'geometries', 'arithmetic_exceptional_faces')}, ensure_ascii=False))


if __name__ == '__main__':
    main()
