"""Independent audit of the four p10/A<B closed necessary domains."""
import argparse
from pathlib import Path
import copy, json, signal, sys, time
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'experiments/round40'))
from check_domains import audit

def main():
    parser=argparse.ArgumentParser(); parser.add_argument("--output",type=Path); args=parser.parse_args()
    signal.alarm(550)
    start = time.monotonic()
    domains = json.loads((ROOT / 'experiments/round39/line_domains.json').read_text())['domains']
    selected = [d for d in domains if d['event'] == 'p10' and d['ordering'] == 'A<B']
    assert len(selected) == 4
    results = [audit(d) for d in selected]
    mutations = []
    for name, mutate in [
        ('shifted vertex', lambda d: d['vertices'][0].__setitem__(0, '1/997')),
        ('missing simplex', lambda d: d['simplices'].pop()),
        ('duplicate simplex', lambda d: d['simplices'].append(d['simplices'][0])),
        ('false inequality', lambda d: d['inequalities'][0][1].__setitem__(0, '-1')),
    ]:
        d = copy.deepcopy(selected[0]); mutate(d)
        try:
            audit(d)
        except (AssertionError, IndexError):
            mutations.append(name)
        else:
            raise AssertionError('mutation survived: ' + name)
    report = dict(status='PASS', domains=results, mutations_rejected=mutations,
                  scope='Closed necessary domains; no sufficiency or stationarity assertion',
                  elapsed_seconds=time.monotonic()-start)
    (args.output or Path(__file__).with_name('domain_verification.json')).write_text(json.dumps(report, indent=2, sort_keys=True)+'\n')
    print(json.dumps(report, indent=2, sort_keys=True))

if __name__ == '__main__':
    main()
