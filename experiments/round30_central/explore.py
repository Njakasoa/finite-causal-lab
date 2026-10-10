"""One new canonical central class; numerical discovery is explicitly tagged."""
from pathlib import Path
import json, signal, sys, time
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from experiments.round29_canonical.explore import build
from experiments.round21_escape.search import optimize, instance


if __name__ == '__main__':
    signal.alarm(460); start=time.monotonic()
    parameters=tuple(map(int,sys.argv[2:])) if len(sys.argv)>2 else (7,3,3,5)
    assert parameters in ((7,3,3,5),(11,3,4,26)), 'only the two authorized targeted classes'
    old=build(*parameters)
    doc=instance(*parameters,sorted(old['groups'],key=lambda g:-g[0]))
    result=optimize(doc,list(range(len(doc['orbits']))),iterations=180)
    result['discovery_only']='Floating Frank-Wolfe iterates; rational final enclosure, not an exact optimum.'
    output=dict(instance=doc,result=result)
    Path(sys.argv[1]).write_text(json.dumps(output,default=str,indent=2,sort_keys=True)+'\n')
    print(json.dumps(dict(seconds=time.monotonic()-start,
        upper=float(result['value']),lower=float(result['lower']),
        potential=list(map(float,result['h'])),
        weights=list(map(float,result['weights'])),iterations=result['iterations']),sort_keys=True))
