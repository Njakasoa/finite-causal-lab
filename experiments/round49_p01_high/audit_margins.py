"""Closed soft masses and hard mass correction directions, independently counted."""
from pathlib import Path
import argparse,json,signal,time
from count_model import build,cell_row,plus,scaled,times,variable,constant

def audit(s):
 m=build(s,'high');al,r,p,q,la,nu=[variable(i) for i in range(6)];als=m['alphaS'];rs=m['rhoS'];one=constant(1)
 expected={('cube',(1,1,0)):plus(constant(2),scaled(rs,-2)),('cube',(1,0,1)):plus(constant(2),scaled(al,-2)),('cube',(0,1,1)):plus(scaled(al,2),scaled(rs,2),constant(-2)),('line',(2,0)):plus(one,scaled(als,-1)),('line',(0,1)):plus(constant(6),scaled(al,-2),scaled(r,-4),scaled(als,-1),scaled(rs,-2)),('line',(1,1)):plus(constant(-6),scaled(al,2),scaled(r,4),scaled(als,2),scaled(rs,2))}
 assert m['event']=='p01' and m['phase']==8 and set(m['soft_cells'])==set(expected)
 for cell,weight in zip(m['soft_cells'],m['soft_weights']):assert weight==expected[cell]
 # Independently count hard theta/eta rows acting on Pnu(1,lambda).
 v=[one,plus(one,scaled(times(la,nu),-1)),la,nu,one]
 directions=[[(1,'cube',(1,0,0)),(-1,'cube',(0,1,0)),(-1,'cube',(0,0,1)),(1,'cube',(0,1,1)),(1,'line',(0,1)),(-1,'line',(1,1))],[(-1,'line',(1,0)),(1,'line',(2,0)),(1,'line',(0,1)),(-1,'line',(1,1))]]
 expected_rows=[{1:scaled(m['tau'],-1),3:scaled(times(m['tau'],la),-1),4:m['tau']},{1:{},3:{},4:m['tau']}]
 for cells,target in zip(directions,expected_rows):
  for i,wanted in target.items():
   actual={}
   for sign,kind,ix in cells:
    row=cell_row(1,kind,ix);value=plus(*(scaled(x,k) for x,k in zip(v,row)))
    actual=plus(actual,scaled(times(m['tau'],value),-sign*row[i]))
   assert actual==wanted
 return dict(s=s,soft_margin_identities=6,hard_direction_identities=6)
def main():
 signal.alarm(120);start=time.monotonic();p=argparse.ArgumentParser();p.add_argument('--output',type=Path,default=Path(__file__).with_name('margin_verification.json'));args=p.parse_args();rows=[audit(s) for s in (-1,1)]
 result=dict(status='PASS',records=rows,polynomial_identities=24,elapsed_seconds=time.monotonic()-start)
 args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n');print(json.dumps(result,sort_keys=True))
if __name__=='__main__':main()
