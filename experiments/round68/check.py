"""Check the rational conditional-mean contradiction, with no LP or search."""
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256
from math import comb
import argparse, copy, json, signal, time
from experiments.round62_pure_cube.probe_universal import affine_integer, bernstein
from experiments.round64_double.strict_probe import faces
from experiments.round66_line.domain import domain
from .inequalities import sources
from .transform import clear

HERE = Path(__file__).resolve().parent

def plain(value):
    return json.loads(json.dumps(value, default=str))

def verify(cert):
    assert cert['equations'] == ['angular', 'radial']
    assert cert['combination'] == 'orientation*angular+c*radial-sum(d_i*N_i)'
    assert cert['multipliers_nonnegative'] is True
    assert cert['contrast_interval'] == ['1/2', '1'] and cert['upper_endpoint_excluded'] is True
    assert cert['t_interval'] == ['1/2', '1-a+a^2']
    assert cert['parameter_interval'] == ['0', '1'] and cert['positive_denominator_cleared'] == '1'
    assert cert['exact_soft_conditional_means'] is True and cert['a_low_conditional_mean'] is False
    assert cert['exceptional_profile_policy'] == 'none; only p,q,2p-q,2q-p zero faces'
    assert [(c['index'], c['sign']) for c in cert['cases']] == [(54, -1), (54, 1), (55, -1), (55, 1)]
    cases = []
    for case in cert['cases']:
        index, sign = case['index'], case['sign']
        assert (case['eh'], case['lh'], case['order']) == (0, 1, -1)
        data = domain(index, sign, 0, 1, -1)
        assert plain(data) == case['domain']
        assert [tuple(c['simplex']) for c in case['cells']] == list(data['simplices'])
        names, raw = sources(index, sign, 0, 1, -1, exact_co=True)
        assert names == case['nonnegative_polynomials'] and len(names) == 21
        polys = [clear(P, index, 0, 1, -1) for P in raw]
        degree = max(sum(k[:4]) for P in polys for k in P.terms)
        adegree = max(k[4] for P in polys for k in P.terms)
        assert (degree, adegree, 1) == (case['profile_degree'], case['a_degree'], case['v_degree']) == (7, 4, 1)
        cells = []
        for number, cell in enumerate(case['cells']):
            assert cell['number'] == number
            orientation = cell['orientation']
            assert orientation in (-1, 1)
            c, dd = F(cell['c']), list(map(F, cell['d']))
            assert len(dd) == len(names) and all(d >= 0 for d in dd)
            assert all(d == 0 for d in dd[14:]), 'Only mass signs enter these witnesses.'
            P = orientation * polys[0] + c * polys[1]
            for d, poly in zip(dd, polys[2:]):
                P -= d * poly
            assert P.terms
            vertices = [data['vertices'][i] for i in cell['simplex']]
            vertices += [vertices[0]] * (5 - len(vertices))
            transformed, scale = affine_integer(P.terms, vertices, degree)
            coefficients, extra = bernstein(transformed, degree, (adegree, 1))
            assert all(value >= 0 for value in coefficients.values())
            excluded = []
            for endpoint in (0, 1):
                zeros, bad = faces({k: v for k, v in coefficients.items() if k[5] == endpoint}, vertices, degree)
                assert not bad, (index, sign, number, endpoint, bad)
                excluded.append(zeros)
            rational = [[list(k), str(F(v, scale * extra))] for k, v in sorted(coefficients.items()) if v]
            cells.append(dict(number=number, simplex=cell['simplex'], orientation=orientation, c=str(c),
                              d=list(map(str, dd)), coefficient_slots=comb(degree + 4, 4) * (adegree + 1) * 2,
                              positive_coefficients=len(rational), excluded_faces_by_v_endpoint=excluded,
                              rational_coefficient_sha256=sha256(json.dumps(rational, separators=(',', ':')).encode()).hexdigest()))
        cases.append(dict(index=index, sign=sign, profile_degree=degree, a_degree=adegree, cells=cells))
    return cases

def main():
    signal.alarm(540)
    started = time.monotonic()
    ap = argparse.ArgumentParser()
    ap.add_argument('--output', type=Path, default=HERE / 'verification.json')
    args = ap.parse_args()
    certificate = HERE / 'certificate.json'
    cert = json.loads(certificate.read_text())
    cases = verify(cert)
    mutations = []
    for name in ('negative_mass_multiplier', 'missing_cell', 'wrong_t_interval', 'altered_conditional_flag'):
        bad = copy.deepcopy(cert)
        if name == 'negative_mass_multiplier': bad['cases'][0]['cells'][0]['d'][0] = '-1'
        elif name == 'missing_cell': bad['cases'][0]['cells'].pop()
        elif name == 'wrong_t_interval': bad['t_interval'][1] = '1+a-a^2'
        else: bad['exact_soft_conditional_means'] = False
        try: verify(bad)
        except AssertionError: mutations.append(name)
        else: raise AssertionError(('accepted mutation', name))
    cells = [row for case in cases for row in case['cells']]
    out = dict(status='PASS_EXACT_CONDITIONAL_MASS_CONTRADICTION', cases=cases, cells=len(cells),
               coefficient_slots=sum(row['coefficient_slots'] for row in cells),
               positive_coefficients=sum(row['positive_coefficients'] for row in cells),
               excluded_faces=sum(len(faces) for row in cells for faces in row['excluded_faces_by_v_endpoint']),
               arithmetic_exceptional_faces=0, rejected_mutations=mutations,
               certificate_sha256=sha256(certificate.read_bytes()).hexdigest(), elapsed_seconds=time.monotonic()-started)
    args.output.write_text(json.dumps(out, indent=2) + '\n')
    print(json.dumps({k: v for k, v in out.items() if k != 'cases'}))

if __name__ == '__main__':
    main()
