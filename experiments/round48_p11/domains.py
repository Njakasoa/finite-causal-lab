"""Necessary p11 high parameter domains, same in both strict contrast orders."""
from pathlib import Path
import json,signal,sys,time
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT/'experiments/round39'))
from line_domains import domain

def main():
 signal.alarm(540);start=time.monotonic();rows=[]
 for s in (-1,1):
  d=domain(s,'high','A<B','p11');rows.append(d)
  assert d['status']=='CLOSED_RELAXATION'
  print(s,'vertices',len(d['vertices']),'simplexes',len(d['simplices']),flush=True)
 result=dict(scope='Necessary real parameter relaxation for p11 high, all physical populations positive. Same soft support in both strict orders; no energy sign certified.',domains=rows,elapsed_seconds=time.monotonic()-start)
 Path(__file__).with_suffix('.json').write_text(json.dumps(result,default=str,indent=2,sort_keys=True)+'\n')
if __name__=='__main__':main()
