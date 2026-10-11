"""Diagnose the unique terminal coefficient, without scanning profiles."""
from fractions import Fraction as F
from pathlib import Path
from math import comb
import argparse
import json
import signal
import sys
import time

from critical_model import model, ROOT

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'experiments/round40_central'))
from certificate_tools import chart_certificate, strip_positive_size, digest, polynomial_digest
from polynomial_exact import plus, scaled, times, variable, constant, evaluate


def terminal(poly):
    out = {}
    for key, value in poly.items():
        target = key[:4] + (0,)
        out[target] = out.get(target, F(0)) + value
    return {key: value for key, value in out.items() if value}


def encoded(poly):
    return [[list(key), str(value)] for key, value in sorted(poly.items())]


def main():
    signal.alarm(540)
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, default=HERE / 'terminal_structure.json')
    args = parser.parse_args()
    start = time.monotonic()
    data = model()
    domain = next(d for d in json.loads((ROOT / 'experiments/round39/line_domains.json').read_text())['domains']
                  if d['s'] == 1 and d['triangle'] == 'low' and d['event'] == 'p10' and d['ordering'] == 'A<B')
    ids = domain['simplices'][1]
    vertices = [tuple(map(F, domain['vertices'][i])) for i in ids]
    bary = (F(5, 23), F(12, 23), F(5, 23), F(1, 23), F(0))
    parameters = tuple(sum(weight * vertex[j] for weight, vertex in zip(bary, vertices)) for j in range(4))
    point = parameters + (F(1),)
    al, rho, p, q, nu = [variable(i) for i in range(5)]
    v0 = plus(scaled(al, 6), scaled(rho, 3), scaled(p, -2), q, constant(-3))
    den = times(data['source']['hardfactor'], data['NX'])
    obstruction = plus(scaled(data['R'][4], -1), scaled(times(v0, den), -1))
    values = {name: evaluate(poly, point) for name, poly in {
        'critical': data['critical'], 'D': data['D'], 'NX': data['NX'], 'NZ': data['NZ'],
        'nuNX_minus_NZ': data['order'], 'line11_obstruction': obstruction,
    }.items()}
    values['lambda'] = values['NZ'] / values['NX']
    values['physical_X'] = 3 * (parameters[2] + parameters[3]) * values['NX'] / values['D']
    values['line11_mass'] = -values['line11_obstruction'] / evaluate(den, point)
    raw = terminal(data['critical'])
    reduced, total_factors = strip_positive_size(raw)
    minima = tuple(min(key[i] for key in reduced) if i < 4 else 0 for i in range(5))
    native = {tuple(key[i] - minima[i] for i in range(5)): value for key, value in reduced.items()}
    chart = chart_certificate(native, vertices, F(0), F(1), False)
    # Restriction beta4=0 is obtained by retaining only zero powers of beta4
    # in the ordinary affine polynomial; use a repeated fifth vertex so the
    # same four-dimensional converter gives exactly that face polynomial.
    face_vertices = vertices[:4] + [vertices[0]]
    face_chart = chart_certificate(native, face_vertices, F(0), F(1), False)
    result = {
        'status': 'STRUCTURAL_DIAGNOSTIC',
        'scope': 'One prescribed barycentric point and the exact terminal polynomial; no exclusion from mixed coefficients.',
        'domain_digest': digest(domain), 'vertex_indices': ids,
        'barycentric_point': list(map(str, bary)), 'parameter_point': list(map(str, parameters)),
        'nu': '1', 'values': {name: str(value) for name, value in values.items()},
        'terminal_source_digest': polynomial_digest(raw),
        'positive_total_factors': total_factors, 'positive_monomial': list(minima),
        'native_terminal_degree': max(sum(key[:4]) for key in native),
        'native_terminal_terms': len(native), 'native_terminal_chart': chart,
        'shared_face_vertex_indices': ids[:4], 'shared_face_chart': face_chart,
        'elapsed_seconds': time.monotonic() - start,
    }
    args.output.write_text(json.dumps(result, sort_keys=True, indent=2) + '\n')
    print(json.dumps({key: value for key, value in result.items() if key not in ('native_terminal_chart', 'shared_face_chart')}, sort_keys=True))
    print(json.dumps({'native_negative_count': chart['basis_count'] - chart['positive_count'] - chart['zero_count'],
                      'face_negative_count': face_chart['basis_count'] - face_chart['positive_count'] - face_chart['zero_count'],
                      'native_negative_examples': chart.get('negative_examples'),
                      'face_negative_examples': face_chart.get('negative_examples')}, sort_keys=True))


if __name__ == '__main__':
    main()
