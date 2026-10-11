"""Independent moments and elementary marginal obstructions for pure lines."""
from fractions import Fraction as F
from pathlib import Path
import argparse, hashlib, json, signal, time
from experiments.round62_pure_cube.universal_polynomial import variable, Poly
from experiments.round64_review.coverage import vertices
from .model import reconstruct, margin_rows, CONTEXTS, SOURCE

HERE = Path(__file__).resolve().parent


def mass(data, layer, kind, ix):
    cells, masses = (data['hard_cells'], data['hard_mass']) if layer == 1 else (data['soft_cells'], data['soft_mass'])
    return masses[cells.index((kind, ix))]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, default=HERE / 'models_verification.json')
    args = parser.parse_args()
    signal.alarm(540)
    started = time.monotonic()
    # Comparison is performed only after the category reconstruction.
    from experiments.round66_line.model import moments as root_moments
    records = []
    for index in (166, 194, 195, 56, 57, 54, 55, 114, 115):
        for eh, lh, order in CONTEXTS[index]:
            for sign in (-1, 1):
                own = reconstruct(index, sign, eh, lh, order)
                other = root_moments(index, sign, eh, lh, order or 1)
                for key in ('A', 'B', 'Ga', 'Gt'):
                    assert own[key].terms == other[key].terms
                assert all(x.terms == y.terms for x, y in zip(own['V'], other['V']))
                assert own['annihilated'] == [1, 2]
                records.append({'index': index, 'sign': sign, 'hard': [eh, lh], 'order': order,
                                'A_terms': len(own['A'].terms), 'Ga_terms': len(own['Ga'].terms),
                                'Gt_terms': len(own['Gt'].terms)})
    alpha, rho, p, q, a, t = map(variable, range(6))
    d = reconstruct(57, -1, 0, 0, 0)
    H = mass(d, 1, 'line', (0, 0)) + mass(d, 1, 'cube', (0, 1, 0))
    L = mass(d, 2, 'line', (0, 1)) + mass(d, 2, 'line', (1, 0))
    C = mass(d, 2, 'cube', (0, 1, 1)) * F(1, 2)
    assert H.terms == (3 - 6 * alpha - rho - 2 * p + q).terms
    assert L.terms == (2 - alpha - 4 * rho - p).terms
    assert C.terms == (alpha + rho - q - 1).terms
    assert (3 * H + 5 * L + 23 * C).terms == (-4 - 11 * p - 20 * q).terms
    assert not vertices(margin_rows(d, -1))
    d = reconstruct(195, -1, 1, 0, 1)
    H = mass(d, 1, 'line', (1, 0)) + mass(d, 1, 'cube', (0, 0, 1))
    C = mass(d, 2, 'cube', (0, 1, 1)) * F(1, 2)
    assert H.terms == (4 - 4 * alpha - 4 * rho + 2 * q).terms
    assert C.terms == (alpha + rho - q - 1).terms
    assert (H + 4 * C).terms == (-2 * q).terms
    segment = vertices(margin_rows(d, -1))
    assert segment == {(F(2, 5), F(3, 5), F(0), F(0)), (F(1, 2), F(1, 2), F(0), F(0))}
    assert len(records) == 38
    result = {'status': 'PASS_INDEPENDENT_38_MODELS_AND_MARGINAL_OBSTRUCTIONS',
              'signed_contexts': len(records), 'cases': records,
              'card57_minus': 'empty closed marginal relaxation:3H+5L+23C=-4-11p-20q',
              'card195_minus': 'H+4C=-2q;segment p=q=0,alpha in[2/5,1/2]',
              'card195_minus_vertices': [[str(v) for v in point] for point in sorted(segment)],
              'source_sha256': hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
              'elapsed_seconds': time.monotonic() - started}
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({k: v for k, v in result.items() if k != 'cases'}))


if __name__ == '__main__': main()
