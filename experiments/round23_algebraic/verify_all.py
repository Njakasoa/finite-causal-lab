"""Sequential independent checks and deliberate certificate corruptions."""
from pathlib import Path
from fractions import Fraction as F
import json,hashlib,time,copy,signal,sys
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))
from experiments.round23_algebraic.verify_closures import check
from experiments.round23_algebraic.archive_io import load_json,archive_bytes
FILES=[('experiments/round23_algebraic/closures30.json','certificates'),('experiments/round23_algebraic/all_old_faces.json','successes'),('experiments/round23_algebraic/support_closures.json','certificates'),('experiments/round23_algebraic/boundary_case.json','certificates')]
def main():
    start=time.monotonic();results=[]
    for path,key in FILES:
        p=ROOT/path;d=load_json(p);results.append(dict(path=path,sha256=hashlib.sha256(archive_bytes(p)).hexdigest(),verified=[check(c) for c in d[key]]))
    c=json.loads((ROOT/'experiments/round23_algebraic/boundary_case.json').read_text())['certificates'][0];bad=[]
    def corruption(name,change):
        d=copy.deepcopy(c);change(d)
        try:check(d)
        except (AssertionError,ValueError,IndexError,KeyError,ZeroDivisionError):bad.append(dict(name=name,rejected=True));return
        raise AssertionError('accepted corruption '+name)
    corruption('energy',lambda d:d.update(energy='1'))
    corruption('potential',lambda d:d['potential'].__setitem__(0,'0'))
    corruption('primal_weight',lambda d:d['weights'].__setitem__(0,'0'))
    corruption('global_dual',lambda d:d['global_dual'].__setitem__(0,'0'))
    corruption('variance_dual',lambda d:d['variance_dual'].__setitem__(0,'0'))
    corruption('support',lambda d:d['support_ids'].pop())
    corruption('circuit_factor',lambda d:d['circuits'][0]['u'].__setitem__(0,'13'))
    corruption('layer_incidence',lambda d:d['instance']['A'][0].__setitem__(0,'17'))
    print(json.dumps(dict(verified=sum(len(r['verified']) for r in results),documents=results,corruptions=bad,seconds=time.monotonic()-start),sort_keys=True,indent=2))
if __name__=='__main__':
    signal.signal(signal.SIGALRM,lambda *_: (_ for _ in ()).throw(TimeoutError('590 seconds')));signal.alarm(590);main()
