"""Try actual coordinate subfaces of one archived case; exact closure only."""
from pathlib import Path
import sys,json,time,signal,itertools,hashlib
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))
from experiments.round23_algebraic.close_supports import close_support
from experiments.round23_algebraic.archive_io import load_json,archive_bytes

def main(output=None):
    start=time.monotonic();path=Path('experiments/round23_algebraic/support_closures.json');D=load_json(path);row=D['failures'][0]['failure']['row'];ids=row['optimization']['face_ids'];attempts=[];closed=[]
    for removed_size in range(1,4):
        for removed in itertools.combinations(ids,removed_size):
            if time.monotonic()-start>560:break
            support=[j for j in ids if j not in removed]
            try:
                cert=close_support(row,support);closed.append(cert);print(json.dumps(dict(status='closed_rational',removed=removed,energy=cert['energy'],support=cert['support_ids'],seconds=time.monotonic()-start),default=str),flush=True);break
            except (ValueError,AssertionError,ArithmeticError) as exc:attempts.append(dict(removed=removed,error=repr(exc)))
        if closed or time.monotonic()-start>560:break
        print(json.dumps(dict(removed_size=removed_size,attempts=len(attempts),seconds=time.monotonic()-start)),flush=True)
    out=Path(output) if output is not None else Path('experiments/round23_algebraic/boundary_case.json');assert not out.exists();out.write_text(json.dumps(dict(schema='finite-causal-lab/linear-circuit-closure/v1',input_sha256=hashlib.sha256(archive_bytes(path)).hexdigest(),certificates=closed,failures=attempts),default=str,sort_keys=True,indent=2)+'\n')
    print(json.dumps(dict(closed=len(closed),attempts=len(attempts),seconds=time.monotonic()-start)),flush=True)
if __name__=='__main__':
    signal.signal(signal.SIGALRM,lambda *_: (_ for _ in ()).throw(TimeoutError('590 seconds')));signal.alarm(590);main()
