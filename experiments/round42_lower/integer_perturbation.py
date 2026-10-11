"""Targeted integer perturbations of the exact c=0 negative endpoint.

This is an exact finite diagnostic, not an exhaustion of profiles or a CP
certificate. Families are fixed before evaluating their critical polynomials.
"""
from fractions import Fraction as F
from pathlib import Path
import json, signal, sys, time

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'experiments/round39_central'))
from stationarity import (parameters, reduction, evaluate, full_candidate,
                          reconstruction_polynomials)
from polynomial_roots import isolate, root_sign, interval_evaluate


def encode(value):
    if isinstance(value, F):
        return str(value)
    if isinstance(value, dict):
        return {str(k): encode(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [encode(v) for v in value]
    return value


def ratio_interval(numerator, denominator, box):
    na, nb = interval_evaluate(numerator, box)
    da, db = interval_evaluate(denominator, box)
    if da <= 0 <= db:
        return None
    values = [n / d for n in (na, nb) for d in (da, db)]
    return [min(values), max(values)]


def main():
    signal.alarm(530)
    started = time.monotonic()
    domains = json.loads((ROOT / 'experiments/round41/lower_domains.json').read_text())['domains']
    profiles = []
    for k in (1, 2, 4):
        profiles.append(('minus_c_one', k, (28*k, 56*k-1, 15*k, 2*k, -1)))
        profiles.append(('plus_c_one_parity_control', k, (26*k, 52*k-1, 14*k, k, 1)))
    records = []
    output = Path(__file__).with_name('integer_perturbation.json')
    for family, k, profile in profiles:
        l, r, a, b, s = profile
        pars = parameters(*profile)
        point = [F(1), F(a,l), F(b,r), F(1,l), F(1,r)]
        domain = next(d for d in domains if d['event'] == 'zero' and d['s'] == s)
        inequalities = [(name, sum(F(v)*x for v, x in zip(row, point)))
                        for name, row in domain['inequalities']]
        doc = reduction(pars, '1000', 'A<B', 'low', 0)
        rec = reconstruction_polynomials(doc)
        assert not doc['soft']['kernel']
        assert all(m['xi_coefficient'] == [0] for m in rec['masses'])
        boxes = isolate(doc['critical'], bits=40)
        roots = []
        for box in boxes:
            signs = {}
            for name, poly in doc['checks'].items():
                signs[name], box = root_sign(poly, doc['critical'], box)
            mass_signs = []
            for m in rec['masses']:
                sign, box = root_sign(m['constant'], doc['critical'], box)
                mass_signs.append({'layer': m['layer'], 'kind': m['kind'],
                                   'indices': m['indices'], 'sign': sign})
            residual_signs = []
            for poly in rec['residual_numerators']:
                sign, box = root_sign(poly, doc['critical'], box)
                residual_signs.append(sign)
            candidate = full_candidate(doc, sum(box)/2)
            roots.append({'box': box, 'check_signs': signs,
                          'mass_signs': mass_signs, 'residual_signs': residual_signs,
                          'X_interval': ratio_interval(doc['NX'], doc['D'], box),
                          'nu_interval': ratio_interval(doc['NU'], doc['NX'], box),
                          'rational_midpoint_diagnostic': candidate})
        record = {'family': family, 'k': k, 'profile': profile,
                  'parameters': pars, 'c': 2*l-r, 'h': 2*r-l,
                  'parity_necessary_IG': (3*a-s) % 2 == 0 or l % 2 == 1,
                  'domain_inequalities': inequalities,
                  'domain_contains_profile': all(v >= 0 for _, v in inequalities),
                  'soft_masses': doc['soft'],
                  'critical': doc['critical'],
                  'critical_zero': evaluate(doc['critical'], F(0)),
                  'critical_one': evaluate(doc['critical'], F(1)),
                  'D': doc['D'], 'NX': doc['NX'], 'NU': doc['NU'],
                  'root_count_open_unit': len(roots), 'roots': roots}
        records.append(record)
        result = {'scope': 'six fixed integer perturbations; exact Sturm and signs, not CP certification',
                  'command': 'python3 experiments/round42_lower/integer_perturbation.py',
                  'records': records, 'elapsed_seconds': time.monotonic()-started}
        output.write_text(json.dumps(encode(result), sort_keys=True, indent=2)+'\n')
        print(json.dumps(encode({'profile': profile,
              'domain_contains_profile': record['domain_contains_profile'],
              'critical_zero': record['critical_zero'], 'critical_one': record['critical_one'],
              'root_count': len(roots),
              'roots': [{'box': z['box'], 'check_signs': z['check_signs'],
                         'hard_mass_signs': [m['sign'] for m in z['mass_signs'][:8]],
                         'residual_signs': z['residual_signs'],
                         'X_interval': z['X_interval'], 'nu_interval': z['nu_interval']}
                        for z in roots]}), sort_keys=True), flush=True)


if __name__ == '__main__':
    main()
