"""Independent exact audit of pure-line separators, domains and faces."""
from fractions import Fraction as F
from pathlib import Path
from math import comb
import argparse, hashlib, json, signal, time
from experiments.round62_pure_cube.probe_universal import affine_integer, bernstein
from experiments.round63_review.transforms import direct_affine, invert_bernstein
from experiments.round64_review.check import strict_faces
from experiments.round64_review.coverage import verify as verify_coverage
from .model import reconstruct, margin_rows

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
CERTIFICATE = ROOT / 'experiments/round66_line/certificate.json'


def independent_substitution(terms, index):
    """Expand a=(1+tau)/2, t=lower+v directly by binomial coefficients.

    For194/195, lower=1+a-a^2=(5-tau^2)/4. This does not call Poly.substitute.
    """
    out = {}
    for powers, value in terms.items():
        m, n = powers[4:]
        for i in range(m + 1):
            ca = value * F(comb(m, i), 2 ** m)
            for j in range(n + 1):
                cv = ca * comb(n, j)
                if index == 166:
                    options = [(0, F(1, 2) ** (n - j))]
                else:
                    options = [(2 * k, comb(n - j, k) * F(5, 4) ** (n - j - k) * F(-1, 4) ** k)
                               for k in range(n - j + 1)]
                for exponent, coefficient in options:
                    key = powers[:4] + (i + exponent, j)
                    out[key] = out.get(key, F(0)) + cv * coefficient
    return {k: v for k, v in out.items() if v}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, default=HERE / 'verification.json')
    args = parser.parse_args()
    signal.alarm(540)
    started = time.monotonic()
    cert = json.loads(CERTIFICATE.read_text())
    assert cert['contrast_interval'] == ['1/2', '1'] and cert['upper_endpoint_excluded']
    assert cert['unbounded_parameter'] == 'v=t-t_lower >= 0'
    expected = [(166, -1), (166, 1), (194, -1), (194, 1), (195, 1)]
    assert [(d['index'], d['sign']) for d in cert['cases']] == expected
    records, geometries = [], []
    for case in cert['cases']:
        index, sign = case['index'], case['sign']
        eh, lh, order = (1, 1, 0) if index == 166 else (1, 0, 1)
        assert case['hard'] == [eh, lh] and case['order'] == (-1 if index == 166 else 1)
        assert case['t_lower'] == ('1/2' if index == 166 else '1+a-a^2')
        data = reconstruct(index, sign, eh, lh, order)
        domain = case['domain']
        geometry = verify_coverage(domain, margin_rows(data, sign))
        geometries.append({'index': index, 'sign': sign, **geometry})
        domain['vertices'] = [tuple(map(F, p)) for p in domain['vertices']]
        simplices = {tuple(cell) for cell in domain['simplices']}
        seen = set()
        Ga, Gt = (independent_substitution(data[key].terms, index) for key in ('Ga', 'Gt'))
        degree = max(sum(k[:4]) for P in (Ga, Gt) for k in P)
        adegree = max(k[4] for P in (Ga, Gt) for k in P)
        assert (degree, adegree) == (case['degree'], case['a_degree'])
        for cell in case['cells']:
            simplex = tuple(cell['simplex'])
            assert simplex in simplices and simplex not in seen
            seen.add(simplex)
            c = F(cell['c'])
            P = {k: Ga.get(k, F(0)) + c * Gt.get(k, F(0)) for k in Ga.keys() | Gt.keys()}
            P = {k: v for k, v in P.items() if v}
            assert P
            vertices = [domain['vertices'][i] for i in simplex]
            vertices += [vertices[0]] * (5 - len(vertices))
            values = {}
            vdegree = max(k[5] for k in P)
            for power in range(vdegree + 1):
                group = {k[:5] + (0,): value for k, value in P.items() if k[5] == power}
                if not group: continue
                direct, scale = direct_affine(group, vertices, degree)
                forward, other_scale = affine_integer(group, vertices, degree)
                assert direct == forward and scale == other_scale
                coefficients, extra = bernstein(forward, degree, (adegree, 0))
                assert invert_bernstein(coefficients, degree, (adegree, 0)) == {k: v * extra for k, v in direct.items()}
                assert all(v >= 0 for v in coefficients.values())
                values.update({k[:5] + (power,): F(v, scale * extra) for k, v in coefficients.items()})
            zeros = strict_faces({k: v for k, v in values.items() if k[5] == 0}, vertices, degree)
            rational = [[list(k), str(v)] for k, v in sorted(values.items()) if v]
            records.append({'index': index, 'sign': sign, 'simplex': simplex,
                            'c': str(c), 'v_degree': vdegree,
                            'coefficient_slots': comb(degree + 4, 4) * (adegree + 1) * (vdegree + 1),
                            'positive_coefficients': len(rational), 'excluded_faces': zeros,
                            'rational_coefficient_sha256': hashlib.sha256(json.dumps(rational, separators=(',', ':')).encode()).hexdigest()})
        assert seen == simplices
        print(index, sign, len(seen), 'PASS', flush=True)
    assert len(records) == 133
    out = {'status': 'PASS_INDEPENDENT_PURE_LINE_HALF_LINE_CERTIFICATE',
           'scope': 'strict hard1000 one usable hard pair;T3;eight positive populations;masses may vanish',
           'geometries': geometries, 'cells': len(records),
           'coefficient_slots': sum(d['coefficient_slots'] for d in records),
           'positive_coefficients': sum(d['positive_coefficients'] for d in records),
           'excluded_faces': sum(len(d['excluded_faces']) for d in records),
           'rows': records,
           'certificate_sha256': hashlib.sha256(CERTIFICATE.read_bytes()).hexdigest(),
           'elapsed_seconds': time.monotonic() - started}
    args.output.write_text(json.dumps(out, indent=2) + '\n')
    print(json.dumps({k: v for k, v in out.items() if k not in ('rows', 'geometries')}))


if __name__ == '__main__': main()
