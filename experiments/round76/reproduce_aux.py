"""Replay round76 duals, mutations, support reduction and classical guards."""
from pathlib import Path
import json
import signal
import tempfile
import time
from .replay_common import ROOT, frozen, replay


def main():
    signal.alarm(540)
    started = time.monotonic()
    before = frozen()
    checks = []
    final = 'experiments/round76_review/final_auxiliary'
    with tempfile.TemporaryDirectory(prefix='finite-causal-round76-aux-') as name:
        folder = Path(name)
        checks.append(replay('experiments.round76_review.exposure',
            folder / 'target/exposure_verification.json',
            final + '/exposure_target/exposure_verification.json', directory=True))
        other = (48, 49, 51, 109, 110, 111, 112, 162)
        checks.append(replay('experiments.round76_review.exposure',
            folder / 'other/exposure_verification.json',
            final + '/exposure_other/exposure_verification.json',
            tuple(v for i in other for v in ('--index', i)), directory=True))
        certificates = tuple(v for group in ('g190', 'g206') for v in (
            '--certificate', ROOT / f'experiments/round76_construct/certificate_{group}.json'))
        checks.append(replay('experiments.round76_review.mutations',
            folder / 'mutations/mutation_verification.json',
            final + '/mutation_verification.json', certificates, directory=True))
        for module, expected in (
            ('experiments.round76_independent.check_inventory',
             'experiments/round76_independent/inventory_verification.json'),
            ('experiments.round76_independent.check_reduction',
             'experiments/round76_independent/reduction_verification.json'),
            ('experiments.round76_independent.search_cp',
             'experiments/round76_independent/cp_search.json'),
            ('experiments.round76_independent.check_local_obstruction',
             'experiments/round76_independent/local_obstruction_verification.json'),
            ('experiments.round76_classical.check',
             'experiments/round76_classical/verification.json'),
            ('experiments.round76.check_public_review',
             'experiments/round76/public_review_verification.json')):
            accepted_status = ('BOUNDED_EXACT_DIAGNOSTIC'
                               if module == 'experiments.round76_independent.search_cp'
                               else None)
            checks.append(replay(module, folder / (module.rsplit('.', 1)[-1] + '.json'),
                                expected, accepted_status=accepted_status))
    assert frozen() == before
    exposure = json.loads((ROOT / final / 'exposure_target/exposure_verification.json').read_text())
    mutations = json.loads((ROOT / final / 'mutation_verification.json').read_text())
    inventory = json.loads((ROOT / 'experiments/round76_independent/inventory_verification.json').read_text())
    reduction = json.loads((ROOT / 'experiments/round76_independent/reduction_verification.json').read_text())
    local = json.loads((ROOT / 'experiments/round76_independent/local_obstruction_verification.json').read_text())
    assert exposure['checked_domains'] == 44 and exposure['checked_missing_columns'] == 308
    assert exposure['extra_diagonal_columns'] == 8
    assert inventory['summary']['remaining_support_labels'] == 154
    result = {'status': 'PASS', 'part': 'auxiliary', 'checks': checks,
              'actual_checks_replayed': len(checks),
              'target_dual_domains': exposure['checked_domains'],
              'target_missing_columns': exposure['checked_missing_columns'],
              'target_diagonal_columns': exposure['extra_diagonal_columns'],
              'rejected_certificate_mutations': mutations['count'],
              'independent_support_inventory': inventory['summary'],
              'threshold_equivalence_diagnostics': reduction['threshold_equivalence_checks'],
              'primary_projection_checks': reduction['primary_projection_checks'],
              'local_obstruction_status': local['status'],
              'claude76_status': 'SUCCESS_SCOPED_PUBLIC_REVIEW_AUDITED_WITH_CORRECTION',
              'private_claude74_transmitted': False,
              'sha256': before, 'major_breakthrough_established': False,
              'elapsed_seconds': time.monotonic() - started}
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
