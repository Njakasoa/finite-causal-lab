"""Independent necessary-domain and oriented-boundary audit for P01H49."""
from pathlib import Path
import copy
import argparse
import json
import signal
import sys
import time

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'experiments/round40'))
from check_domains import audit


def main():
    signal.alarm(530)
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',type=Path,default=Path(__file__).with_name('domain_verification.json'))
    args=parser.parse_args()
    start = time.monotonic()
    source = json.loads((ROOT / 'experiments/round39/line_domains.json').read_text())
    selected = [d for d in source['domains'] if d['event'] == 'p01'
                and d['ordering'] == 'A<B' and d['s'] in (-1,1) and d['triangle'] == 'high' and d['status'] == 'CLOSED_RELAXATION']
    assert len(selected) == 2
    assert sum(len(d['simplices']) for d in selected) == 17
    results = [audit(d) for d in selected]
    rejected = []
    for name, mutate in [
        ('shifted vertex', lambda d: d['vertices'][0].__setitem__(0, '1/997')),
        ('missing simplex', lambda d: d['simplices'].pop()),
        ('duplicate simplex', lambda d: d['simplices'].append(d['simplices'][0])),
        ('false inequality', lambda d: d['inequalities'][0][1].__setitem__(0, '-1')),
    ]:
        domain = copy.deepcopy(selected[0])
        mutate(domain)
        try:
            audit(domain)
        except (AssertionError, IndexError):
            rejected.append(name)
        else:
            raise AssertionError('mutation survived: ' + name)
    result = dict(status='PASS', domains=results, mutations_rejected=rejected,
                  scope='Necessary closed domains and contained supports only; no CP sufficiency',
                  elapsed_seconds=time.monotonic() - start)
    target = args.output
    target.write_text(json.dumps(result, indent=2, sort_keys=True) + '\n')
    print(json.dumps(result, sort_keys=True))


if __name__ == '__main__':
    main()
