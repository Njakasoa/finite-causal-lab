"""Replay the six MM75 certificate checks, one bounded child at a time."""
from pathlib import Path
import json
import signal
import tempfile
import time
from .replay_common import ROOT, frozen, replay


def main():
    signal.alarm(540)
    start = time.monotonic()
    before = frozen()
    checks = []
    with tempfile.TemporaryDirectory(prefix='finite-causal-round75-mass-') as name:
        out = Path(name)
        for family, module in (('216_217', 'check'), ('126_129', 'family_check')):
            certificate = ROOT / f'experiments/round75_construct/certificate_{family}.json'
            checks.append(replay(f'experiments.round75_construct.{module}',
                out / f'construct_{family}.json',
                f'experiments/round75_construct/verification_{family}.json',
                ('--certificate', certificate)))
            directory = out / f'review_{family}'
            checks.append(replay('experiments.round75_review.check', directory / 'verification.json',
                f'experiments/round75_review/final_{family}/verification.json',
                ('--certificate', certificate), directory=True))
            assert (directory / 'coefficients.json').read_bytes() == (
                ROOT / f'experiments/round75_review/final_{family}/coefficients.json').read_bytes()
        indices = (126, 127, 128, 129, 216, 217)
        flags = tuple(v for index in indices for v in ('--index', index))
        directory = out / 'exposure'
        checks.append(replay('experiments.round75_review.exposure', directory / 'exposure_verification.json',
            'experiments/round75_review/final_auxiliary/exposure_verification.json', flags, directory=True))
        directory = out / 'mutations'
        checks.append(replay('experiments.round75_review.mutations', directory / 'mutation_verification.json',
            'experiments/round75_review/final_auxiliary/mutation_verification.json',
            ('--family-certificate', ROOT / 'experiments/round75_construct/certificate_126_129.json'), directory=True))
    assert frozen() == before
    mass = [json.loads((ROOT / f'experiments/round75_construct/certificate_{f}.json').read_text())
            for f in ('216_217', '126_129')]
    totals = {k: sum(d[k] for d in mass) for k in
              ('cells', 'coefficient_slots', 'positive_coefficients', 'excluded_zero_faces')}
    assert totals == dict(cells=228, coefficient_slots=1059960,
                          positive_coefficients=935023, excluded_zero_faces=371)
    remaining = json.loads((ROOT / 'experiments/round75/remaining_after.json').read_text())
    mutations = json.loads((ROOT / 'experiments/round75_review/final_auxiliary/mutation_verification.json').read_text())
    result = {'status': 'PASS', 'part': 'mass', 'checks': checks,
              'actual_checks_replayed': len(checks), 'fully_excluded_labels': list(indices),
              **totals, 'independent_dual_domains': 28, 'missing_columns_checked': 196,
              'strict_missing_columns': 192, 'explicit_diagonal_zero_columns': 4,
              'rejected_certificate_mutations': mutations['count'],
              'remaining_mixed_labels': remaining['remaining_mixed_labels'],
              'remaining_signed_obligations': remaining['remaining_signed_obligations'],
              'sha256': before, 'major_breakthrough_established': False,
              'elapsed_seconds': time.monotonic() - start}
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
