"""Three exact diagnostics on a strict-central arithmetic family; no extrapolation."""
from pathlib import Path
from fractions import Fraction as F
import sys,json,signal,time
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))
from experiments.round38.recover_m15 import recover
if __name__=='__main__':
 signal.alarm(470);start=time.monotonic();rows=[]
 for n in (1,3,5):
  l=8*n+2;r=7*n+2;c=9*n+2;period=3*r*(4*n+1);q=((37*r-7)*pow(c,-1,period))%period
  try:row=recover(('y','z_w'),(l+r,3,r,q))
  except (ValueError,AssertionError,ArithmeticError)as exc:row=dict(status='not_certified',error=repr(exc))
  row.update(n=n,parameters=(l+r,3,r,q),period=period)
  if 'certificate'in row:
   p=row['certificate']['potential'];row['low_difference']=p[1]-p[0]-p[5]+p[4]
  rows.append(row);print(n,q,row['status'],row.get('low_difference'),flush=True)
  if row['status']!='certified_saddle':break
 Path(sys.argv[1]).write_text(json.dumps(dict(scope='three exact controls, no universal family claim',rows=rows,elapsed_seconds=time.monotonic()-start),default=str,indent=2,sort_keys=True)+'\n')
