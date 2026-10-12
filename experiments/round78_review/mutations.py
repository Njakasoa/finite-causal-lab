"""Targeted corruptions of the actual SG/D6/IC78 proof certificates."""
import argparse
from copy import deepcopy
from fractions import Fraction as F
import json
from pathlib import Path
import signal
import time

from . import aligned, boundary, independent
from .exact import encode

ROOT = Path(__file__).resolve().parents[2]


def run():
    source = json.loads((ROOT/'experiments/round78_independent/finite_stationarity.json').read_text())
    farkas = next(row for row in source['records'] if row['status'] == 'EXCLUDED_BY_MARGIN_FARKAS')
    finite = min((row for row in source['records'] if row['status'] == 'EXCLUDED_BY_FINITE_STATIONARITY'),
                 key=lambda row: row['bound']['max_l_and_r'])
    nontrivial = next(row for row in source['records'] if row.get('stationarity_checks')
                      and any(p['status'] == 'EXCLUDED_INTERIOR_NECESSARY_SIGN' for p in row['stationarity_checks']))
    pencil = next(p for p in nontrivial['stationarity_checks'] if p['status'] == 'EXCLUDED_INTERIOR_NECESSARY_SIGN')
    singleton_row = next(row for row in source['records'] if any(p['status'] == 'EXCLUDED_SINGLETON'
                                                               for p in row.get('stationarity_checks', [])))
    singleton = next(p for p in singleton_row['stationarity_checks'] if p['status'] == 'EXCLUDED_SINGLETON')
    rows = independent.source_rows(independent.cells_key(farkas['cells']), tuple(farkas['context']), farkas['sign'])
    finite_rows = independent.source_rows(independent.cells_key(finite['cells']), tuple(finite['context']), finite['sign'])
    rejected = []
    def reject(name, action):
        try:
            action()
        except AssertionError:
            rejected.append(name)
        else:
            raise AssertionError('mutation escaped: '+name)
    def changed(document, edit):
        result = deepcopy(document)
        edit(result)
        return result
    reject('negative_Farkas_multiplier', lambda: independent.check_multiplier(
        changed(farkas['certificate'], lambda d: d['weights'].__setitem__(0, '-1')), rows))
    reject('altered_original_margin_row', lambda: independent.check_multiplier(
        changed(farkas['certificate'], lambda d: d['active'][0]['row'].__setitem__(0, '99')), rows))
    reject('no_strict_row_in_constant_zero_contradiction', lambda: independent.check_multiplier(
        farkas['certificate'], tuple((name, form, False) for name, form, strict in rows)))
    reject('altered_population_bound_K', lambda: independent.check_multiplier(
        changed(finite['bound'], lambda d: d.__setitem__('K', str(F(d['K'])+1))), finite_rows, bound=True))
    reject('weakened_strict_integer_ceiling', lambda: independent.check_multiplier(
        changed(finite['bound'], lambda d: d.__setitem__('max_l_and_r', d['max_l_and_r']+1)), finite_rows, bound=True))
    reject('omitted_exhaustive_CP_profile', lambda: independent.enumerate_bound(
        changed(finite, lambda d: d['enumeration']['CP_margin_feasible'].pop())))
    reject('altered_CRT_residue', lambda: independent.enumerate_bound(changed(
        finite, lambda d: d['enumeration']['CP_margin_feasible'][0]['CP'].__setitem__(
            'residue', d['enumeration']['CP_margin_feasible'][0]['CP']['residue']+1))))
    reject('declared_zero_mass_columns_dropped', lambda: independent.check_stationarity(
        nontrivial, changed(pencil, lambda d: d['endpoints'][0].__setitem__('declared_zero_mass_cells_remain_tight', False))))
    reject('hard_endpoint_circuit_replaced_by_zero', lambda: independent.check_stationarity(
        nontrivial, changed(pencil, lambda d: d['endpoints'][0].__setitem__('hard_circuit', '0'))))
    reject('singleton_endpoint_omitted', lambda: independent.check_stationarity(
        singleton_row, changed(singleton, lambda d: d['endpoints'].clear())))
    reject('Cramer_determinant_corrupted', lambda: independent.check_stationarity(
        nontrivial, changed(pencil, lambda d: d['determinant'].__setitem__(0, str(F(d['determinant'][0])+1)))))
    reject('critical_sextic_corrupted', lambda: independent.check_stationarity(
        nontrivial, changed(pencil, lambda d: d['critical_polynomial'].__setitem__(0, str(F(d['critical_polynomial'][0])+1)))))
    reject('root_isolator_outside_mass_interval', lambda: independent.check_stationarity(
        nontrivial, changed(pencil, lambda d: d['root'].__setitem__('interval', ['-2', '-1']))))
    reject('necessary_branch_failure_falsely_positive', lambda: independent.check_stationarity(
        nontrivial, changed(pencil, lambda d: d['classification']['checks'][-1].__setitem__('sign', 1))))
    sg = json.loads((ROOT/'experiments/round78_boundary/verification.json').read_text())
    reject('population_boundary_cut_omitted', lambda: boundary.review(
        changed(sg, lambda d: d['presence_patterns'][0]['cuts'].pop())))
    reject('fixed_PD5_claim_at_N4', lambda: boundary.review(
        changed(sg, lambda d: d['rational_profile_controls'][0].__setitem__('physical_dimension', 5))))
    d6 = json.loads((ROOT/'experiments/round78_aligned/verification.json').read_text())
    reject('D6_complete_dual_price_corrupted', lambda: aligned.check(
        changed(d6, lambda d: d['dual_prices']['1'][0].__setitem__(0, str(F(d['dual_prices']['1'][0][0])+1)))))
    reject('D6_rational_ED_target_corrupted', lambda: aligned.check(
        changed(d6, lambda d: d['rational_ED_target'].__setitem__(0, '0'))))
    assert len(rejected) == 18
    return dict(status='PASS_TARGETED_ROUND78_MUTATIONS', rejected_mutations=rejected,
                count=len(rejected), scope='Actual certificate obligations; no general corruption-resistance claim.')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    signal.alarm(540)
    started = time.monotonic()
    result = run()
    result['elapsed_seconds'] = time.monotonic()-started
    output = args.output/'mutation_verification.json' if not args.output.suffix else args.output
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(encode(result), indent=2, sort_keys=True)+'\n')
    print(json.dumps({k: result[k] for k in ('status', 'count', 'elapsed_seconds')}))


if __name__ == '__main__':
    main()
