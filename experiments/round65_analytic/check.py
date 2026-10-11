"""Independent exact card196- audit on three exhaustive integer branches."""
from fractions import Fraction as F
from pathlib import Path
import argparse
import hashlib
import json
import signal
import time
from experiments.round62_pure_cube.universal_polynomial import Poly, variable
from experiments.round62_pure_cube.probe_universal import affine_integer, bernstein
from experiments.round63_review.transforms import direct_affine, invert_bernstein
from experiments.round64_review.check import reconstruct, independent_rows, strict_faces, digest
from experiments.round64_review.coverage import verify as verify_coverage
from .conditional import cells, counts

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
CATALOGUE = ROOT / 'experiments/round51/soft_orders.json'
SEPARATOR = ROOT / 'experiments/round65_separator/certificate.json'
RAW = ((0, 0, 0, 0, 0), (1, 0, 0, 0, 0), (0, 1, 0, 0, 0),
       (0, 1, 1, 0, 0), (0, 0, 0, 0, 0), (0, 0, 0, 1, 0),
       (0, 0, 0, 0, 0), (0, 0, 0, 0, 1))


def independent_numerator(data):
    alpha, rho, p, q, a, unused = [variable(i) for i in range(6)]
    als, rhs, size = alpha + p, rho - q, p + q
    V = data['V']
    pars = {'alpha': alpha, 'rho': rho, 'alpha_s': als, 'rho_s': rhs}
    hard, soft = cells(pars)
    assert next(mass[0] for kind, ix, mass in hard if (kind, ix) == ('cube', (0, 1, 1))) == 0
    row_x = [Poly(0) for unused in range(5)]

    def add_outer(row, weight):
        for j in range(5):
            row_x[j] += weight * row[0] * row[j]

    population_pq = (q * (1 - alpha), q * alpha, p * (1 - rho), p * rho,
                     q * (1 - als), q * als, p * (1 - rhs), p * rhs)
    for i, row in enumerate(RAW):
        add_outer(row, 27 * size * population_pq[i] * (2 if i < 4 else 1))
    derivatives = [Poly(0), Poly(0), Poly(0)]
    for layer, source, slope in ((1, hard, 2 * q - p), (2, soft, 2 * p - q)):
        for kind, ix, mass in source:
            col = counts(layer, kind, ix)
            row = tuple(sum(col[k] * RAW[k][j] for k in range(8)) for j in range(5))
            factor = -3 * size * slope
            add_outer(row, factor * mass[0])
            value = sum((r * v for r, v in zip(row, V)), Poly(0))
            for j in range(3):
                derivatives[j] += factor * mass[j + 1] * row[0] * value
    add_outer((q * alpha, p, p * rho, -q * als, -p * rhs), -18)
    add_outer((-2 * alpha, Poly(2), 2 * rho, -als, rhs), -2 * size * size)
    row_x_value = sum((r * v for r, v in zip(row_x, V)), Poly(0))
    expected = 3 * size * (2 * q - p) * (1 + a * a)
    assert derivatives[0].terms == expected.terms
    assert not derivatives[1].terms and not derivatives[2].terms
    charge_x = 6 * q * alpha * (1 - alpha - p * F(1, 3))
    numerator = data['A'] * charge_x - data['B'] * row_x_value
    # This final comparison occurs only after reconstruction with theta=0.
    from experiments.round64_double.hard_mass import numerator as root_numerator
    assert numerator.terms == root_numerator(-1).terms
    return numerator, expected


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, default=HERE / 'verification.json')
    args = parser.parse_args()
    signal.alarm(540)
    started = time.monotonic()
    source = json.loads(CATALOGUE.read_text())
    data = reconstruct(196, -1, source)
    Ntheta, DhVx = independent_numerator(data)
    certificate = json.loads(SEPARATOR.read_text())
    assert certificate['index'] == 196 and certificate['sign'] == -1
    assert list(map(F, certificate['contrast_interval'])) == [F(1, 2), F(1)]
    assert certificate['upper_endpoint_excluded']
    assert (certificate['profile_degree'], certificate['contrast_degree']) == (7, 4)
    assert [branch['branch'] for branch in certificate['branches']] == ['many', 'one_k1', 'one_kmany']
    extra_rows = {'many': [(0, 1, 0, -2, 0)],
                  'one_k1': [(0, 1, 0, -1, 0), (0, -1, 0, 1, 0),
                             (1, 0, -1, 0, -1), (-1, 0, 1, 0, 1)],
                  'one_kmany': [(0, 1, 0, -1, 0), (0, -1, 0, 1, 0),
                                (1, 0, -1, 0, -2)]}
    expected_geometry = {'many': (4, 25), 'one_k1': (2, 2), 'one_kmany': (3, 6)}
    reports, branches = [], []
    raw = data['G']
    replacement = [variable(i) if i != 4 else (1 + variable(4)) * F(1, 2) for i in range(6)]
    transformed_G = raw.substitute(replacement).terms
    degree, contrasts = 7, (4, 0)
    for branch in certificate['branches']:
        name = branch['branch']
        domain = branch['domain']
        domain['inequalities'] = [tuple(map(F, row)) for row in domain['inequalities']]
        domain['vertices'] = [tuple(map(F, row)) for row in domain['vertices']]
        rows = independent_rows(data, -1) + [tuple(map(F, row)) for row in extra_rows[name]]
        geometry = verify_coverage(domain, rows)
        assert (geometry['dimension'], geometry['simplices']) == expected_geometry[name]
        simplices = {tuple(cell) for cell in domain['simplices']}
        seen = set()
        for leaf in branch['cells']:
            cell = tuple(leaf['simplex'])
            assert cell in simplices and cell not in seen
            seen.add(cell)
            coefficient = F(leaf['c'])
            assert coefficient <= 0
            combination = raw + coefficient * Ntheta
            transformed = combination.substitute(replacement).terms
            assert max(sum(k[:4]) for k in transformed) <= degree
            assert max(k[4] for k in transformed) <= contrasts[0]
            vertices = [domain['vertices'][i] for i in cell]
            # Repeating the apex gives a surjective affine pullback of Delta4
            # onto the original lower-dimensional simplex. No injectivity is
            # required for the polynomial identity or the strict sign proof.
            vv = vertices + [vertices[0]] * (5 - len(vertices))
            assert len(vv) == 5
            direct, scale = direct_affine(transformed, vv, degree)
            forward, other_scale = affine_integer(transformed, vv, degree)
            assert direct == forward and scale == other_scale
            coefficients, extra = bernstein(forward, degree, contrasts)
            assert invert_bernstein(coefficients, degree, contrasts) == {k: v * extra for k, v in direct.items()}
            assert all(v >= 0 for v in coefficients.values())
            zeros = strict_faces(coefficients, vv, degree)
            raw_affine, unused_scale = affine_integer(transformed_G, vv, degree)
            G_coefficients, unused_extra = bernstein(raw_affine, degree, contrasts)
            reports.append({'branch': name, 'simplex': cell, 'c': str(coefficient),
                            'coefficient_sha256': digest(coefficients),
                            'positive_coefficients': sum(v > 0 for v in coefficients.values()),
                            'G_alone_negative_coefficients': sum(v < 0 for v in G_coefficients.values()),
                            'excluded_zero_faces': zeros})
        assert seen == simplices
        branches.append({'branch': name, 'geometry': geometry, 'extra_inequalities': extra_rows[name]})
    assert len(reports) == 33
    result = {'status': 'PASS_INDEPENDENT_196_MINUS_EXHAUSTIVE_INTEGER_BRANCHES',
              'scope': 'strict one-hard-pair1000, eight positive categories, masses may vanish',
              'branches': branches, 'G_sha256': digest(raw.terms),
              'Ntheta_sha256': digest(Ntheta.terms), 'DhVx_sha256': digest(DhVx.terms),
              'Ntheta_identity': 'A*charge_x-B*(M0V)_x=B*theta*3*(p+q)*(2*q-p)*(1+a^2)',
              'coefficient_total': len(reports) * 330 * 5,
              'positive_coefficients': sum(row['positive_coefficients'] for row in reports),
              'negative_G_alone_cells': sum(bool(row['G_alone_negative_coefficients']) for row in reports),
              'rows': reports,
              'dependencies': [{'path': str(path.relative_to(ROOT)), 'sha256': hashlib.sha256(path.read_bytes()).hexdigest()}
                               for path in (CATALOGUE, SEPARATOR, ROOT / 'experiments/round64_double/hard_mass.py')],
              'elapsed_seconds': time.monotonic() - started}
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({k: v for k, v in result.items() if k not in ('rows', 'dependencies')}))


if __name__ == '__main__':
    main()
