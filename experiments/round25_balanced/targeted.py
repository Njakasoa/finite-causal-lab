"""Two archive-selected competitive cases; full-polytope discovery and exact closure.
No scan: the initial three choices lose two cases to scalar competitors.
Only indices 4 (new pivot) and 6 (initial choice) receive further discovery.
"""
from fractions import Fraction as F
from pathlib import Path
import gzip,json,signal,sys,time
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))
from experiments.round21_escape.search import instance
from experiments.round24_asymmetric.balanced_transfer import discover,attempt_close
from experiments.round23_algebraic.close_supports import interior_reference

def main():
 rows=json.loads(gzip.decompress((ROOT/'experiments/round23_algebraic/support_closures.json.gz').read_bytes()))['failures'];out=[];start=time.monotonic()
 for idx in (4,6):
  row=rows[idx]['failure']['row'];old=row['instance'];groups=[(n,a,[(mul,F(x),hi)for mul,x,hi in cats])for n,a,cats in old['groups']];d=instance(old['m'],old['T'],old['r'],old['q'],groups)
  rec=dict(archive_index=idx,instance=d,origin=row['origin'],attempts=[])
  result=discover(d,iterations=60);rec['discovery']=result
  seen=set()
  for eps in (1e-7,1e-6,1e-5,1e-4):
   ids=[j for j,x in enumerate(result['slack'])if x<=eps]
   try:ids,_=interior_reference(d,ids)
   except(ValueError,ArithmeticError,AssertionError)as exc:rec['attempts'].append(dict(support=ids,error=repr(exc)));continue
   if tuple(ids)in seen:continue
   seen.add(tuple(ids));r=dict(result,support=ids)
   try:
    cert=attempt_close(d,r);rec['certificate']=cert;rec['status']='closed_rational';break
   except(ValueError,ArithmeticError,AssertionError)as exc:rec['attempts'].append(dict(support=ids,error=repr(exc)))
  if 'status'not in rec:rec['status']='unresolved'
  rec['elapsed_seconds']=time.monotonic()-start;out.append(rec)
  Path(sys.argv[1]).write_text(json.dumps(dict(schema='finite-causal-lab/balanced-targeted/v1',results=out),default=str,sort_keys=True,indent=2)+'\n')
  print(json.dumps(dict(archive_index=idx,status=rec['status'],energy=result['energy'],gap=result['gap'],potential=result['potential'],support=result['support'],attempts=rec['attempts'],certificate_energy=rec.get('certificate',{}).get('energy'),seconds=rec['elapsed_seconds']),default=str),flush=True)
if __name__=='__main__':signal.alarm(470);main()
