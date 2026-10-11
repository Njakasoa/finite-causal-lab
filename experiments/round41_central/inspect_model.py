"""Exact endpoint and sparse-factor inspection of the p01 event model."""
from fractions import Fraction as F
from pathlib import Path
import json, signal, sys, time

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'experiments/round40_central'))
from line_symbolic import full_model, plus, scaled
from certificate_tools import strip_positive_size, polynomial_digest


def endpoint(poly, value):
    out = {}
    for key, coefficient in poly.items():
        k = key[:4]
        out[k] = out.get(k, F(0)) + coefficient * value ** key[4]
    return {key: coefficient for key, coefficient in out.items() if coefficient}


def lambda_factor(poly, root):
    out = {}; remainder = {}
    groups = {}
    for key, value in poly.items():
        groups.setdefault(key[:4], {})[key[4]] = value
    for prefix, coefficients in groups.items():
        n = max(coefficients); carry = coefficients.get(n, F(0))
        for j in range(n - 1, -1, -1):
            if carry: out[prefix + (j,)] = carry
            carry = coefficients.get(j, F(0)) + root * carry
        if carry: remainder[prefix] = carry
    return out, remainder


def main():
    signal.alarm(530); started = time.monotonic(); rows = []
    for s in (-1, 1):
        for triangle in ('low', 'high'):
            model = full_model(s, triangle, 'A>B', 'p01')
            polynomials = {'gap': plus(model['NU'], scaled(model['NX'], -1)),
                           'critical': model['critical'],
                           **{'mass_' + str(i): p for i, p in enumerate(model['hard_mass_nums'])}}
            record = {'s': s, 'triangle': triangle, 'phase': model['phase'], 'polynomials': {}}
            for name, poly in polynomials.items():
                stripped, power = strip_positive_size(poly)
                quotient, remainder = lambda_factor(stripped, F(1))
                record['polynomials'][name] = {'terms': len(stripped), 'size_factors_removed': power,
                    'parameter_degree': max(sum(k[:4]) for k in stripped),
                    'lambda_degree': max(k[4] for k in stripped),
                    'vanishes_at_lambda_one': not remainder,
                    'lambda_zero_terms': len(endpoint(stripped, F(0))),
                    'lambda_one_terms': len(endpoint(stripped, F(1))),
                    'digest': polynomial_digest(stripped)}
            record['soft_weights'] = [[(list(k), str(v)) for k, v in sorted(p.items())]
                                      for p in model['soft_weights']]
            rows.append(record)
    result = {'scope': 'exact algebraic inspection only; no exclusion certificate',
              'rows': rows, 'elapsed_seconds': time.monotonic() - started}
    Path(__file__).with_name('model_inspection.json').write_text(json.dumps(result, indent=2, sort_keys=True) + '\n')
    print(json.dumps(result, sort_keys=True))


if __name__ == '__main__': main()
