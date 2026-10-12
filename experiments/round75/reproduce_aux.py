"""Two bounded parts cover PB47 and the scoped public method audit."""
from pathlib import Path
import argparse
import json
import signal
import subprocess
import sys
import tempfile
import time
from .replay_common import ROOT, frozen, replay


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--part', choices=('first', 'second'), required=True)
    args = parser.parse_args()
    signal.alarm(540)
    start = time.monotonic()
    before = frozen()
    lo, hi = (0, 24) if args.part == 'first' else (24, 47)
    canonical = json.loads((ROOT / 'experiments/round75_pb/pb_swap_verification.json').read_text())
    checks = []
    with tempfile.TemporaryDirectory(prefix=f'finite-causal-round75-{args.part}-') as name:
        out = Path(name)
        dest = out / 'slice.json'
        module = 'experiments.round75_pb.check_swap_slice'
        subprocess.run([sys.executable, '-B', '-m', module, '--start', str(lo),
                        '--stop', str(hi), '--output', str(dest)], cwd=ROOT,
                       check=True, capture_output=True, text=True, timeout=540)
        part = json.loads(dest.read_text())
        assert part['status'] == 'PASS_EXACT_PB_SWAP_SELECTED_PART_NO_NEW_EXCLUSION'
        assert part['records'] == canonical['records'][lo:hi]
        assert part['selected_context_keys'] == [[r['index'], r['sign']] for r in part['records']]
        assert part['signed_contexts'] == hi-lo and part['new_exclusions'] == []
        assert part['start'] == lo and part['stop'] == hi
        checks.append({'module': module, 'status': part['status'], 'start': lo, 'stop': hi})
        if args.part == 'first':
            checks.append(replay('experiments.round75_pb.check_primary_subgradient', out / 'primary.json',
                'experiments/round75_pb/primary_subgradient_verification.json'))
        else:
            checks.append(replay('experiments.round75.check_bernstein_boundary', out / 'boundary.json',
                'experiments/round75/bernstein_boundary_verification.json'))
            checks.append(replay('experiments.round75.check_public_review', out / 'public.json',
                'experiments/round75/public_review_verification.json'))
    assert frozen() == before
    result = {'status': 'PASS', 'part': args.part, 'checks': checks,
              'actual_checks_replayed': len(checks), 'selected_context_keys': part['selected_context_keys'],
              'records': part['records'], 'signed_contexts': hi-lo,
              'full_catalogue_context_keys': part['full_catalogue_context_keys'],
              'pb_supplies_new_exclusion': False, 'private_claude74_transmitted': False,
              'claude75_status': 'SUCCESS_SCOPED_PUBLIC_REVIEW_AUDITED',
              'claude75_timeout_seconds': 3600, 'claude75_api_replayed': False,
              'compiled_formalization': False, 'major_breakthrough_established': False,
              'sha256': before, 'elapsed_seconds': time.monotonic()-start}
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
