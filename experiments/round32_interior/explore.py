"""One prescribed interior canonical dilation; discovery is not a proof."""
from pathlib import Path
from fractions import Fraction as F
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
    parameters = (32, 3, 20, 19)
    initial = build(*parameters)
    doc = instance(*parameters, sorted(initial['groups'], key=lambda g: -g[0]))
    all_ids = list(range(len(doc['orbits'])))
    face_ids = [i for i, orbit in enumerate(doc['orbits']) if orbit['face']]
    results = {}
    for name, ids in (('full', all_ids), ('arithmetic_face', face_ids)):
        result = optimize(doc, ids, iterations=240)
        h = result['h']
        result['contrasts'] = dict(x=h[1]-h[0], u=h[5]-h[4],
                                   z=h[3]-h[2], w=h[7]-h[6],
                                   y=h[2]-h[0]-h[6]+h[4])
        results[name] = result
        print(json.dumps(dict(region=name, upper=float(result['value']),
             lower=float(result['lower']),
             potential=list(map(float, h)),
             contrasts={key:float(value) for key,value in result['contrasts'].items()},
             positive=[i for i,w in enumerate(result['weights']) if w]), sort_keys=True), flush=True)
    result = dict(parameters=parameters, instance=doc, results=results,
                  seconds=time.monotonic()-start,
                  discovery_only='Floating iterates with final rational enclosures; no optimum claimed.',
                  original_SA_energy=F(1021,1065), direct_clone_energy=F(4084,1065))
    Path(sys.argv[1]).write_text(json.dumps(result, default=str, indent=2, sort_keys=True)+'\n')


if __name__ == '__main__':
    signal.alarm(460)
    main()
