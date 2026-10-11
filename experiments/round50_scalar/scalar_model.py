"""Collision scalar form with independently counted free-mass directions."""
from pathlib import Path
import sys
from count_model import build,cell_row
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'experiments/round39_central'))
from polynomial_exact import plus,times,scaled,constant,variable,diff,evaluate

def source(s):
 raw=build(s,'low','collision');lower=lambda p:{k[:4]+(k[4],):v for k,v in p.items()}
 assert all(k[4]==k[5]==0 for row in raw['M'] for p in row for k in p)
 M=[[lower(p) for p in row] for row in raw['M']];b=list(map(lower,raw['b']));tau=lower(raw['tau'])
 al,r,p,q,la=[variable(i) for i in range(5)];one=constant(1);T=plus(p,q);v=[one,plus(one,scaled(times(la,la),-1)),la,la,one]
 dot=lambda a,b:plus(*(times(x,y) for x,y in zip(a,b)))
 A=dot(v,[dot(row,v) for row in M]);B=scaled(times(T,dot(b,v)),3)
 C=plus(scaled(times(diff(B),A),2),scaled(times(B,diff(A)),-1))
 Dnum=plus(scaled(q,2),scaled(p,-1),times(plus(scaled(q,4),p),la))
 Q=plus(scaled(times(Dnum,B),2),scaled(times(q,A),-3))
 J=plus(scaled(times(q,la,C),3),scaled(times(B,plus(one,scaled(la,-1)),plus(one,scaled(la,-1)),Q),-2))
 directions=[(1,[(1,'cube',(1,0,0)),(-1,'cube',(0,1,0)),(-1,'cube',(0,0,1)),(1,'cube',(0,1,1)),(1,'line',(0,1)),(-1,'line',(1,1))]),(1,[(-1,'line',(1,0)),(1,'line',(2,0)),(1,'line',(0,1)),(-1,'line',(1,1))]),(2,[(-1,'line',(1,0)),(1,'line',(2,0)),(1,'line',(0,1)),(-1,'line',(1,1))])]
 for layer,cells in directions:
  form={}
  for sign,kind,ix in cells:
   row=cell_row(layer,kind,ix);val=plus(*(scaled(x,c) for x,c in zip(v,row)));form=plus(form,scaled(times(val,val),sign))
  assert not form,'free mass survives scalar projection'
 assert max(k[4] for k in C)<=4
 return dict(A=A,B=B,C=C,Q=Q,J=J,raw=raw)
