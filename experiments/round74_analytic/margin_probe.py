"""Exploratory exact Fourier-Motzkin elimination of mixed-card margins."""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import json, signal, time
ROOT=Path(__file__).resolve().parents[2]
HERE=Path(__file__).resolve().parent

def add(*rows):return tuple(sum(v) for v in zip(*rows))
def scale(c,row):return tuple(c*v for v in row)
def normalize(row):
 from math import gcd,lcm
 den=lcm(*(v.denominator for v in row))
 ints=[int(v*den) for v in row]
 g=0
 for v in ints:g=gcd(g,abs(v))
 return tuple(F(v,g or 1) for v in ints)
ZERO=(F(0),)*5
ONE=(F(1),F(0),F(0),F(0),F(0))
ALPHA=(F(0),F(1),F(0),F(0),F(0))
RHO=(F(0),F(0),F(1),F(0),F(0))
P=(F(0),F(0),F(0),F(1),F(0))
Q=(F(0),F(0),F(0),F(0),F(1))

def initial(index,s,context):
 source=json.loads((ROOT/'experiments/round51/soft_orders.json').read_text())['supports'][index]
 eh,lh,order=context
 als=add(ALPHA,scale(-s,P));rhs=add(RHO,scale(s,Q))
 pair=rhs if lh else add(ONE,scale(-1,rhs))
 other=2*eh if eh==lh else (1 if order<0 else 2*lh)
 nu=add(scale(4,ALPHA),scale(-2,ONE),scale(2,RHO),scale(2,als))
 up=add(nu,scale(-eh,pair),scale(-other,add(ONE,scale(-1,pair))))
 hard=[(add(scale(2,ONE),scale(-2,RHO),scale(-2,als)),1),(scale(2,RHO),-1),(scale(2,als),-1),(ZERO,1),(add(pair,scale(-1,up)),1),(up,-1),(add(ONE,scale(-1,pair)),0)]
 values=[ONE,ALPHA,RHO,als,rhs]
 soft=[(add(*(scale(F(c),v) for c,v in zip(part,values))),F(k)) for part,k in zip(source['particular'],source['kernel'][0])]
 rows={}
 def put(row,name):rows.setdefault(normalize(row),name)
 for layer,cells in [('h',hard),('s',soft)]:
  pos=[(i,scale(F(1)/k,b)) for i,(b,k) in enumerate(cells) if k>0]
  neg=[(i,scale(F(-1)/k,b)) for i,(b,k) in enumerate(cells) if k<0]
  for i,(b,k) in enumerate(cells):
   if not k:put(b,f'{layer}{i}')
  for i,b in pos:
   for j,c in neg:put(add(b,c),f'{layer}{i}+{layer}{j}')
 for g,marked,size in [('AL',ALPHA,P),('AH',RHO,Q),('SL',als,P),('SH',rhs,Q)]:
  put(add(marked,scale(-1,size)),f'{g}1>=1')
  put(add(ONE,scale(-1,marked),scale(-1,size)),f'{g}0>=1')
 put(P,'p>0');put(Q,'q>0');put(add(scale(2,P),scale(-1,Q)),'2p-q>0');put(add(scale(2,Q),scale(-1,P)),'2q-p>0')
 return rows

def eliminate(rows,col):
 pos=[r for r in rows if r[col]>0];neg=[r for r in rows if r[col]<0]
 out={r:rows[r] for r in rows if not r[col]}
 for r in pos:
  for s in neg:
   got=normalize(add(scale(-s[col],r),scale(r[col],s)))
   out.setdefault(got, f'({rows[r]})+({rows[s]})')
 return out

def main():
 signal.alarm(540);started=time.monotonic()
 inventory=json.loads((ROOT/'experiments/round64_review/inventory.json').read_text())['supports']
 closed={50,52,53,74,75,76,77,107,108,163,172,173}
 out=[]
 for item in inventory:
  if item['family']!='mixed' or item['source_index'] in closed:continue
  ix=item['source_index']
  contexts=sorted({(e,l,0 if e==l else t) for e,l,t,ab in item['contexts_after_t1_second_pair_filter']})
  if len(contexts)>1:contexts=contexts[:1]
  for s in (-1,1):
   rows=initial(ix,s,contexts[0]);counts=[len(rows)]
   for col in (1,2):
    rows=eliminate(rows,col);counts.append(len(rows))
   final=[]
   for r in rows:
    if any(r[3:]):final.append([list(map(str,r)),rows[r]])
    elif r[0]<0:final.append([list(map(str,r)),rows[r]])
   contradictory=[r for r in rows if not any(r[1:]) and r[0]<0]
   print(ix,s,counts,'bad',len(contradictory),'remaining',len(final),flush=True)
   out.append(dict(index=ix,sign=s,context=contexts[0],counts=counts,remaining=final,contradictory=bool(contradictory)))
 (HERE/'margin_probe.json').write_text(json.dumps(dict(status='EXPLORATORY_EXACT_MARGINAL_PROJECTION',rows=out,elapsed_seconds=time.monotonic()-started),indent=2)+'\n')
if __name__=='__main__':main()
