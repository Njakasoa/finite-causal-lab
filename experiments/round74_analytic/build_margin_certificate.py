"""Discover nonnegative Farkas mass weights by exact Fourier-Motzkin.

Only frozen SC51/64 data are read. Certificate generation is separate from
check_margin_certificate.py, which does not import this implementation.
"""
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm
from pathlib import Path
import argparse, hashlib, json, signal, time
ROOT=Path(__file__).resolve().parents[2]
HERE=Path(__file__).resolve().parent
SOURCES=(ROOT/'experiments/round51/soft_orders.json',ROOT/'experiments/round64_review/inventory.json')
CLOSED={50,52,53,74,75,76,77,107,108,163,172,173}

def plus(*rows):return tuple(sum(z,F(0)) for z in zip(*rows))
def times(c,row):return tuple(c*x for x in row)
def unit(n,i):return tuple(F(i==j) for j in range(n))
def primitive(row):
 den=lcm(*(v.denominator for v in row));ints=[int(v*den) for v in row]
 g=0
 for v in ints:g=gcd(g,abs(v))
 return F(den,g or 1)

def category_counts(layer,kind,ix):
 out=[0]*8
 if kind=='cube':
  i,j,k=ix
  for offset,mark in (((0,i),(2,j),(4,k)) if layer==1 else ((2,i),(0,j),(6,k))):out[offset+mark]+=1
 else:
  n,mark=ix;offset,single=(0,6) if layer==1 else (2,4)
  out[offset]=2-n;out[offset+1]=n;out[single+mark]=1
 assert sum(out)==3
 return tuple(F(x) for x in out)

def margin_rhs(layer,s):
 one,alpha,rho,p,q=(unit(5,i) for i in range(5))
 als=plus(alpha,times(-s,p));rhs=plus(rho,times(s,q))
 values=((4,alpha),(2,rho),(2,als),(1,rhs)) if layer==1 else ((2,alpha),(4,rho),(1,als),(2,rhs))
 return tuple(v for count,marked in values for v in (times(count,plus(one,times(-1,marked))),times(count,marked)))

def affine_solution(columns,rhs):
 """RREF of the full eight category marginals; retain the free mass."""
 width=len(columns);n=len(rhs)
 rows=[[F(c[i]) for c in columns]+[F(i==j) for j in range(n)] for i in range(n)]
 pivots=[]
 for col in range(width):
  hit=next((i for i in range(len(pivots),n) if rows[i][col]),None)
  if hit is None:continue
  k=len(pivots);rows[k],rows[hit]=rows[hit],rows[k]
  d=rows[k][col];rows[k]=[x/d for x in rows[k]]
  for i in range(n):
   if i!=k:
    c=rows[i][col];rows[i]=[x-c*y for x,y in zip(rows[i],rows[k])]
  pivots.append(col)
 assert len(pivots)==6 and width==7
 for i in range(6,n):assert not any(plus(*(times(c,r) for c,r in zip(rows[i][width:],rhs))))
 free,=set(range(width))-set(pivots)
 base=[(F(0),)*5 for _ in columns];direction=[F(0)]*width;direction[free]=F(1)
 for i,col in enumerate(pivots):
  base[col]=plus(*(times(c,r) for c,r in zip(rows[i][width:],rhs)))
  direction[col]=-rows[i][free]
 for i in range(n):
  assert plus(*(times(c[i],r) for c,r in zip(columns,base)))==rhs[i]
  assert sum(c[i]*d for c,d in zip(columns,direction))==0
 return base,direction

def eliminate(rows,column):
 positive=[(r,v) for r,v in rows.items() if r[column]>0]
 negative=[(r,v) for r,v in rows.items() if r[column]<0]
 result={r:v for r,v in rows.items() if not r[column]}
 for r,rv in positive:
  for q,qv in negative:
   row=plus(times(-q[column],r),times(r[column],q))
   factor=primitive(row);row=times(factor,row)
   weights=times(factor,plus(times(-q[column],rv),times(r[column],qv)))
   old=result.get(row)
   key=lambda v:(sum(x!=0 for x in v),sum(v),v)
   if old is None or key(weights)<key(old):result[row]=weights
 return result

def dual_for_weights(columns,weights):
 # Solve incidence^T * dual=weights, with unpivoted duals zero.
 n=len(columns[0]);rows=[list(c)+[w] for c,w in zip(columns,weights)];pivots=[]
 for col in range(n):
  hit=next((i for i in range(len(pivots),len(rows)) if rows[i][col]),None)
  if hit is None:continue
  k=len(pivots);rows[k],rows[hit]=rows[hit],rows[k]
  d=rows[k][col];rows[k]=[x/d for x in rows[k]]
  for i in range(len(rows)):
   if i!=k:
    f=rows[i][col];rows[i]=[x-f*y for x,y in zip(rows[i],rows[k])]
  pivots.append(col)
 for row in rows[len(pivots):]:assert not row[-1]
 out=[F(0)]*n
 for i,col in enumerate(pivots):out[col]=rows[i][-1]
 assert all(sum(c*d for c,d in zip(column,out))==w for column,w in zip(columns,weights))
 return out

def cases():
 source=json.loads(SOURCES[0].read_text())['supports'];inventory=json.loads(SOURCES[1].read_text())['supports']
 for row in inventory:
  if row['family']!='mixed' or row['source_index'] in CLOSED:continue
  index=row['source_index'];soft=[(kind,tuple(ix)) for kind,ix in source[index]['cells']]
  cube={ix for kind,ix in soft if kind=='cube'};line={ix for kind,ix in soft if kind=='line'}
  (J,K),=[(j,k) for j,k in product((0,1),repeat=2) if (0,j,k) in cube and (1,j,k) in cube]
  (e,L),=[(e,L) for e,L in product((0,1),repeat=2) if (e,L) in line and (e+1,L) in line]
  contexts=sorted({(eh,lh,0 if eh==lh else order) for eh,lh,order,ab in row['contexts_after_t1_second_pair_filter']})
  selected=[]
  for context in contexts:
   eh,lh,order=context
   values=[(2*lh-1)*(J-eh+a*b-e*a-L*b) for a,b in product((0,1),repeat=2)]
   assert min(values)>=0 and max(values)>0
   actual=-1 if max(values)<=1 else 1
   if order and order!=actual:continue
   selected.append(context)
  context,=selected;eh,lh,order=context
  other=2*eh if eh==lh else (1 if order<0 else 2*lh)
  hard=[('cube',ix) for ix in ((1,0,0),(0,1,0),(0,0,1),(0,1,1))]+[('line',(eh,lh)),('line',(eh+1,lh)),('line',(other,1-lh))]
  yield index,context,hard,soft

def main():
 parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,default=HERE/'margin_certificate.json');args=parser.parse_args()
 signal.alarm(540);started=time.monotonic();certificates=[];unclosed=[]
 for index,context,hard,soft in cases():
  for sign in (-1,1):
   rows={};columns=[];all_rhs=[]
   for layer,cells in ((1,hard),(2,soft)):
    cols=[category_counts(layer,kind,ix) for kind,ix in cells];rhs=margin_rhs(layer,sign)
    base,direction=affine_solution(cols,rhs);columns.append(cols);all_rhs.append(rhs)
    for j,(b,d) in enumerate(zip(base,direction)):
     row=b+((d,F(0)) if layer==1 else (F(0),d));rows[row]=unit(14,7*(layer-1)+j)
   counts=[len(rows)]
   for col in (5,6,1,2):rows=eliminate(rows,col);counts.append(len(rows))
   bad=[(r,w) for r,w in rows.items() if not any(r[:3]) and not any(r[5:]) and r[3]<=0 and r[4]<=0 and (r[3]<0 or r[4]<0)]
   if not bad:
    unclosed.append(dict(index=index,sign=sign,context=context,counts=counts));continue
   row,weights=min(bad,key=lambda rw:(sum(x!=0 for x in rw[1]),sum(rw[1]),rw[0]))
   factor=primitive(weights);weights=times(factor,weights);row=times(factor,row)
   duals=[dual_for_weights(cols,weights[7*(layer-1):7*layer]) for layer,cols in enumerate(columns,1)]
   value=plus(*(times(d,r) for dual,rhs in zip(duals,all_rhs) for d,r in zip(dual,rhs)))
   assert value==row[:5] and all(w>=0 for w in weights)
   entry=dict(index=index,sign=sign,context=context,cells=[hard,soft],weights=list(map(str,weights)),duals=[list(map(str,d)) for d in duals],target=list(map(str,value)),elimination_row_counts=counts)
   certificates.append(entry);print(json.dumps(dict(index=index,sign=sign,weights=entry['weights'],target=entry['target'])),flush=True)
 out=dict(status='CANDIDATE_EXACT_MIXED_MARGIN_FARKAS',scope='Uniform exclusion of listed signed seven-cell marginal supports; global diagonal completion requires DL65; no exclusion of opposite signs',variables=['1','alpha=a0/l','rho=b0/r','p=1/l','q=1/r'],category_order=['AL0','AL1','AH0','AH1','SL0','SL1','SH0','SH1'],certificates=certificates,unclosed_by_this_search=unclosed,source_sha256={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in SOURCES},elapsed_seconds=time.monotonic()-started)
 args.output.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
 print(json.dumps(dict(status=out['status'],signed_certificates=len(certificates),unclosed_signed_cases=len(unclosed),elapsed_seconds=out['elapsed_seconds'])),flush=True)
if __name__=='__main__':main()
