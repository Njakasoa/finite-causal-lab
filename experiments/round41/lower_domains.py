"""Necessary closed margin domains for lower extreme soft supports."""
from pathlib import Path
import json,signal,sys,time
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT/'experiments/round39'))
from line_domains import domain

def main():
 signal.alarm(550);start=time.monotonic();rows=[]
 for event in ('zero','p00'):
  for s in (-1,1):
   d=domain(s,'low','A<B',event);rows.append(d);print(event,s,len(d.get('vertices',[])),len(d.get('simplices',[])),flush=True)
 result=dict(scope='Necessary real relaxation; geometry reused from39, not independently audited here',elapsed_seconds=time.monotonic()-start,domains=rows)
 (ROOT/'experiments/round41/lower_domains.json').write_text(json.dumps(result,default=str,indent=2,sort_keys=True)+'\n')
if __name__=='__main__':main()
