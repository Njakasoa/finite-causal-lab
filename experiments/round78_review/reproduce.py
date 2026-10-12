"""One bounded, sequential replay of the complete independent round78 review."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import signal
import time

from . import aligned, boundary, independent, mutations
from .exact import encode

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
IC = ROOT/'experiments/round78_independent'


def scientific(value):
    if isinstance(value, dict):
        return {key: scientific(item) for key, item in value.items()
                if key not in ('elapsed_seconds', 'source_sha256')}
    if isinstance(value, list):
        return [scientific(item) for item in value]
    return value


def stage_consistency():
    paths = [IC/name for name in ('margin_certificates.json', 'finite_profile_reduction.json',
                                  'tightened_profile_reduction.json', 'finite_stationarity.json')]
    docs = [json.loads(path.read_text()) for path in paths]
    for old, new, path in zip(docs, docs[1:], paths):
        assert new['input_sha256'] == sha256(path.read_bytes()).hexdigest()
    assert all(len(doc['records']) == 664 for doc in docs)
    changed_bounds = 0
    stationarity_additions = 0
    for m, f, t, s in zip(*(doc['records'] for doc in docs)):
        for key in ('source_index', 'rank', 'cells', 'context', 'sign'):
            assert m[key] == f[key] == t[key] == s[key]
        source = independent.source_rows(independent.cells_key(m['cells']), tuple(m['context']), m['sign'])
        if m['certificate'] is not None:
            assert f['certificate'] == m['certificate']
        if 'bound' in f:
            independent.check_multiplier(f['bound'], source, bound=True)
        if f['status'] == 'FINITE_BOUND_NOT_ENUMERATED':
            changed_bounds += 1
            assert t['prior_proven_bound'] == f['bound'] and t['bound_tightening_attempted'] is True
            for key, value in f.items():
                if key not in ('bound', 'status'):
                    assert t[key] == value
        else:
            assert t == f
        if t['status'] == 'CP_MARGIN_PROFILES_REMAIN':
            stationarity_additions += 1
            plain = dict(s)
            plain.pop('stationarity_checks')
            plain['status'] = t['status']
            assert plain == t
        else:
            assert s == t
    assert changed_bounds == 7 and stationarity_additions == 25
    return dict(status='PASS_COMPLETE_IC78_STAGE_CONSISTENCY', complete_records_per_stage=664,
                exact_prior_bounds_rechecked=True, tightened_prior_bounds=7,
                finite_stationarity_additions=25, all_four_input_hash_links_equal=True)


def read_sources():
    paths = sorted(HERE.glob('*.py'))
    paths.extend(ROOT/name for name in (
        'experiments/round51/soft_orders.json',
        'experiments/round78_boundary/verification.json',
        'experiments/round78_aligned/verification.json',
        'experiments/round78_independent/margin_certificates.json',
        'experiments/round78_independent/finite_profile_reduction.json',
        'experiments/round78_independent/tightened_profile_reduction.json',
        'experiments/round78_independent/finite_stationarity.json'))
    return {str(path.relative_to(ROOT)): sha256(path.read_bytes()).hexdigest() for path in paths}


def package(checks):
    assert all(check['status'].startswith('PASS') for check in checks.values())
    return dict(status='PASS_INDEPENDENT_ROUND78_REVIEW_REPRODUCTION',
                scientific_checks=checks, real_check_groups=5,
                arithmetic='Python standard library / Fraction',
                one_process_sequential=True, max_seconds=540,
                read_sha256=read_sources(),
                scope='SG78 analytic boundary theorem, existing D6 bridge, 18 IC78 uniform exclusions; no novelty or global degree improvement.')


def run():
    sg = json.loads((ROOT/'experiments/round78_boundary/verification.json').read_text())
    d6 = json.loads((ROOT/'experiments/round78_aligned/verification.json').read_text())
    checks = dict(boundary=boundary.review(sg), aligned=aligned.check(d6),
                  independent=independent.verify(IC/'finite_stationarity.json'),
                  stage_consistency=stage_consistency(), mutations=mutations.run())
    return package(checks)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    signal.alarm(540)
    started = time.monotonic()
    result = run()
    result['elapsed_seconds'] = time.monotonic()-started
    output = args.output/'reproduction_verification.json' if not args.output.suffix else args.output
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(encode(result), indent=2, sort_keys=True)+'\n')
    print(json.dumps({k: result[k] for k in ('status', 'real_check_groups', 'elapsed_seconds')}))


if __name__ == '__main__':
    main()
