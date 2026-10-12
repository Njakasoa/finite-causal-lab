"""Replay one round76 family, with independent reconstruction, below 540s."""
from pathlib import Path
import argparse
import json
import signal
import tempfile
import time
from .replay_common import ROOT, frozen, replay


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--group', choices=('g188', 'g190', 'g206'), required=True)
    args = ap.parse_args()
    signal.alarm(540)
    started = time.monotonic()
    before = frozen()
    certificate = ROOT / f'experiments/round76_construct/certificate_{args.group}.json'
    checks = []
    with tempfile.TemporaryDirectory(prefix='finite-causal-round76-group-') as name:
        folder = Path(name)
        checks.append(replay('experiments.round76_construct.check', folder / 'construct.json',
                            f'experiments/round76_construct/verification_{args.group}.json',
                            ('--certificate', certificate)))
        review = folder / 'review'
        checks.append(replay('experiments.round76_review.check', review / 'verification.json',
                            f'experiments/round76_review/final_{args.group}/verification.json',
                            ('--certificate', certificate), directory=True))
        assert (review / 'coefficients.json').read_bytes() == (
            ROOT / f'experiments/round76_review/final_{args.group}/coefficients.json').read_bytes()
    assert frozen() == before
    document = json.loads(certificate.read_text())
    summary = {key: document[key] for key in
               ('cells', 'coefficient_slots', 'positive_coefficients', 'excluded_zero_faces')}
    result = {'status': 'PASS', 'part': args.group, 'actual_checks_replayed': len(checks),
              'checks': checks, 'new_signed_obligations': document['obligations'],
              **summary, 'sha256': before, 'major_breakthrough_established': False,
              'elapsed_seconds': time.monotonic() - started}
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
