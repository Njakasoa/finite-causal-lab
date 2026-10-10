"""At most three archive cases; exact coordinate subfaces and full dual closure."""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import gzip,hashlib,json,signal,sys,time
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))
from experiments.round23_algebraic.close_supports import close_support


def main():
 start=time.monotonic();p=ROOT/'experiments/round23_algebraic/support_closures.json.gz';archive=json.loads(gzip.decompress(p.read_bytes()));results=[];out=Path(sys.argv[1])
 try:
  for index in (2,6,8):
   tick=time.monotonic();row=archive['failures'][index]['failure']['row'];ids=row['optimization']['face_ids'];attempts=[];cert=None
   removals=[(18,)] if 18 in ids else []
   removals +=[r for size in(0,1,2) for r in combinations(ids,size) if r not in removals]
   for removed in removals:
    if time.monotonic()-start>440 or time.monotonic()-tick>140:break
    support=[j for j in ids if j not in removed]
    try:cert=close_support(row,support)
    except (ValueError,AssertionError,ArithmeticError) as exc:
     attempts.append(dict(removed=removed,error=repr(exc)));continue
    print(json.dumps(dict(index=index,status='rational_closed',removed=removed,energy=cert['energy'],support=cert['support_ids'],seconds=time.monotonic()-start),default=str),flush=True);break
   r=dict(index=index,parameters=[row['instance'][k] for k in('m','T','r','q')],row=row,certificate=cert,attempts=attempts,seconds=time.monotonic()-tick,status='rational_closed' if cert else 'unresolved');results.append(r)
   out.write_text(json.dumps(dict(schema='finite-causal-lab/balanced-three-subface-closures/v1',input_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),results=results),default=str,indent=2,sort_keys=True)+'\n')
   if cert is None:print(json.dumps(dict(index=index,status='unresolved',attempts=len(attempts),seconds=time.monotonic()-start)),flush=True)
 finally:
  out.write_text(json.dumps(dict(schema='finite-causal-lab/balanced-three-subface-closures/v1',input_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),results=results),default=str,indent=2,sort_keys=True)+'\n')
if __name__=='__main__':signal.alarm(480);main()
