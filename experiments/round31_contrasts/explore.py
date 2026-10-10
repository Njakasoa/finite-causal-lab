"""One positive-category clone of an archived non-scalar canonical class.

Floating iterates are discovery only. The rational final LP enclosure is
preserved, and is not labelled an exact optimum.
"""
from pathlib import Path
import json
import signal
import sys
import time

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from experiments.round29_canonical.explore import build
from experiments.round21_escape.search import instance, optimize


def main():
    start = time.monotonic()
    parameters = (22, 3, 8, 29)
    initial = build(*parameters)
    doc = instance(*parameters, sorted(initial['groups'], key=lambda g: -g[0]))
    result = optimize(doc, list(range(len(doc['orbits']))), iterations=220)
    result['discovery_only'] = (
        'Floating Frank-Wolfe iterates; rational final primal/LP enclosure, '
        'not an exact optimum certificate.')
    result['seconds'] = time.monotonic()-start
    target = Path(sys.argv[1])
    target.write_text(json.dumps(dict(instance=doc, result=result), default=str,
                                 indent=2, sort_keys=True)+'\n')
    h = result['h']
    print(json.dumps(dict(seconds=result['seconds'],
        upper=float(result['value']), lower=float(result['lower']),
        potential=list(map(float, h)),
        contrasts=[float(h[1]-h[0]), float(h[5]-h[4]),
                   float(h[3]-h[2]), float(h[7]-h[6])],
        iterations=result['iterations']), sort_keys=True))


if __name__ == '__main__':
    signal.alarm(460)
    main()
