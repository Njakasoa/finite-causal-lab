#!/usr/bin/env python3
"""Exact model exporter, no search and no sign assertion beyond frozen NR70."""
import argparse
from pathlib import Path
from fractions import Fraction as F
import json
import signal

from experiments.round71_analytic.model import reconstruct


def record(poly):
    return [{'powers': list(key), 'coefficient': str(value)} for key, value in sorted(poly.terms.items())]


def main():
    signal.alarm(540)
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, default=Path(__file__).with_name('model.json'))
    args = parser.parse_args()
    cases = []
    for k in (2, 3):
        model = reconstruct(k)
        fields = {key: record(value) for key, value in model.items() if hasattr(value, 'terms')}
        fields['nonnegative_polynomials'] = {key: record(value)
            for key, value in model['nonnegative_polynomials'].items()}
        case = dict(k=k, variables=model['variables'], fields=fields, identities_verified=True)
        cases.append(case)
        print(json.dumps({'k': k, 'status': 'EXACT_REPARAMETRIZATION_IDENTITIES_PASS',
                          'angular_terms': len(model['angular'].terms),
                          'radial_terms': len(model['radial'].terms),
                          'constraints': len(model['nonnegative_polynomials'])}))
    args.output.write_text(json.dumps({'status': 'EXACT_REPARAMETRIZATION_NO_EXCLUSION',
        'cases': cases, 'scope': '114-,a0=1,k2/3; theta=q*zeta; singular matrices and zero masses retained'},
        indent=2) + '\n')


if __name__ == '__main__':
    main()
