"""Replay only the new77 auxiliary checks, all offline and sequential."""
from pathlib import Path
import json
import signal
import tempfile
import time
from .replay_common import ROOT,frozen,replay


def main():
    signal.alarm(540);started=time.monotonic();before=frozen();checks=[]
    final='experiments/round77_review/final_auxiliary'
    with tempfile.TemporaryDirectory(prefix='finite-causal-round77-aux-') as name:
        folder=Path(name)
        checks.append(replay('experiments.round77_review.exposure',
            folder/'exposure/exposure_verification.json',
            final+'/exposure/exposure_verification.json',directory=True))
        certificates=tuple(v for group in ('g48','g109','g162') for v in (
            '--certificate',ROOT/f'experiments/round77_construct/certificate_{group}.json'))
        checks.append(replay('experiments.round77_review.mutations',
            folder/'mutations/mutation_verification.json',
            final+'/mutation_verification.json',certificates,directory=True))
        checks.append(replay('experiments.round77_review.connectivity',
            folder/'connectivity/connectivity_verification.json',
            final+'/connectivity/connectivity_verification.json',directory=True))
        config=json.loads((ROOT/'experiments/round77/freeze_config.json').read_text())
        for item in config['additional_auxiliary_checks']:
            checks.append(replay(item['module'],folder/(item['module'].rsplit('.',1)[-1]+'.json'),
                                 item['expected']))
    assert frozen()==before
    result={'status':'PASS','part':'auxiliary','checks':checks,
            'actual_checks_replayed':len(checks),'sha256':before,
            'private_claude74_transmitted':False,'major_breakthrough_established':False,
            'elapsed_seconds':time.monotonic()-started}
    print(json.dumps(result,indent=2,sort_keys=True))


if __name__=='__main__':main()
