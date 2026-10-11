"""Exact degree-two certificate of a strict rank-five exposed CP circuit.
No floating arithmetic or discovery simplex is imported.
"""
from fractions import Fraction as F
from itertools import product,permutations,combinations
from pathlib import Path
import json,argparse,signal,time
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent
ZERO=(F(0),F(0))
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def scale(a,s):return tuple(x*s for x in a)
def square(a,b):return (a*a-F(5,303)*b*b,2*a*b+F(168,303)*b*b)
def lower(x,lo,hi):return x[0]+x[1]*(lo if x[1]>=0 else hi)
def encode(x):return list(map(str,x))
def determinant(a):
 n=len(a);value=F(0)
 for p in permutations(range(n)):
  term=F((-1)**sum(p[i]>p[j] for i in range(n) for j in range(i+1,n)))
  for i,j in enumerate(p):term*=a[i][j]
  value+=term
 return value

def solve(a,b):
 rows=[list(map(F,row))+[F(v)] for row,v in zip(a,b)]
 for j in range(len(b)):
  p=next(i for i in range(j,len(b)) if rows[i][j]);rows[j],rows[p]=rows[p],rows[j]
  z=rows[j][j];rows[j]=[x/z for x in rows[j]]
  for i in range(len(b)):
   if i!=j:
    z=rows[i][j];rows[i]=[x-z*y for x,y in zip(rows[i],rows[j])]
 return [row[-1] for row in rows]

def main():
 signal.alarm(540);started=time.monotonic();parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path);args=parser.parse_args()
 data=json.loads((HERE/'candidate.json').read_text());cols=[tuple(c) for c in data['columns']]
 d=list(map(F,data['direction']));h=list(map(F,data['h']));v=list(map(F,data['v']))
 comp=[a for a in product(range(3),repeat=4) if sum(a)==2]
 cells=[a+b for a in comp for b in comp if a[2]+a[3]+b[2]+b[3]==2]
 assert len(cells)==34 and len(set(cols))==7 and all(c in cells for c in cols)
 assert d==list(map(F,[2,-1,1,-1,-1,-1,1])) and all(d)
 assert all(sum(w*c[i] for w,c in zip(d,cols))==0 for i in range(8))
 rows=[0,1,2,3,4,6];minor=determinant([[cols[j][i] for j in range(6)] for i in rows]);assert minor
 D=[[sum(w*c[i]*c[j] for w,c in zip(d,cols)) for j in range(8)] for i in range(8)]
 gauges=[[1,1,1,1,0,0,0,0],[0,0,0,0,1,1,1,1],[0,0,1,1,0,0,1,1]]
 assert all(sum(D[i][j]*g[j] for j in range(8))==0 for g in gauges for i in range(8))
 rank_minor=next((list(ix),determinant([[D[i][j] for j in ix] for i in ix])) for ix in combinations(range(8),5) if determinant([[D[i][j] for j in ix] for i in ix]))
 lo=F(31558,1000000);hi=F(31559,1000000)
 poly=lambda t:303*t*t-168*t+5
 assert poly(lo)>0>poly(hi) and 606*hi-168<0
 assert 74**2<5541<75**2 # t=(84-sqrt5541)/303 is degree exactly two.
 cost=lambda c:square(sum(x*y for x,y in zip(c,h)),sum(x*y for x,y in zip(c,v)))
 # The selected six independent columns determine a rational-field minorant.
 matrix=[[c[i] for i in rows] for c in cols[:6]]
 ls=[solve(matrix,[cost(c)[part] for c in cols[:6]]) for part in range(2)]
 lam=[ZERO]*8
 for j,i in enumerate(rows):lam[i]=(ls[0][j],ls[1][j])
 slack=lambda c:sub(cost(c),tuple(sum(c[i]*lam[i][part] for i in range(8)) for part in range(2)))
 slacks=[slack(c) for c in cells];tight=[c for c,s in zip(cells,slacks) if s==ZERO]
 assert set(tight)==set(cols)
 margins=[F(7,4),F(21,4),F(14,5),F(21,5),F(7,2),F(7,2),F(7,5),F(28,5)]
 weights=list(map(F,['7/4','63/40','63/40','7/8','7/8','7/40','7/40']))
 assert min(weights)>0 and sum(weights)==7
 assert all(sum(w*c[i] for w,c in zip(weights,cols))==margins[i] for i in range(8))
 bounds=[lower(s,lo,hi) for s in slacks if s!=ZERO];assert len(bounds)==27 and min(bounds)>0
 primal=tuple(sum(w*cost(c)[part] for w,c in zip(weights,cols)) for part in range(2))
 dual=tuple(sum(margins[i]*lam[i][part] for i in range(8)) for part in range(2));assert primal==dual
 # Three independent mutations: wrong field identity, positive mass, dual value.
 assert sum(d[i]*(sum(cols[i][j]*h[j] for j in range(8)))**2 for i in range(7))==10
 wrongcost=lambda c:(cost(c)[0]-F(sum(x*y for x,y in zip(c,v))**2,303),cost(c)[1])
 assert tuple(sum(d[i]*wrongcost(cols[i])[p] for i in range(7)) for p in range(2))!=ZERO
 bad=weights[:];bad[0]+=F(1,100);assert any(sum(w*c[i] for w,c in zip(bad,cols))!=margins[i] for i in range(8))
 badlam=lam[:];badlam[0]=add(badlam[0],(F(1),F(0)));assert any(sub(cost(c),tuple(sum(c[i]*badlam[i][p] for i in range(8)) for p in range(2)))!=ZERO for c in cols)
 out=dict(status='PASS_EXACT_STRICT_EXPOSURE_AND_CP_MARGINS',scope='Lower transport dual at one quadratic potential and CP layer margins; not energy stationarity, global IG optimality or degree of its value',polynomial_ascending=[5,-168,303],root_interval=list(map(str,(lo,hi))),columns=cols,direction=list(map(str,d)),positive_weights=list(map(str,weights)),column_rank_minor=str(minor),moment_rank=5,moment_rank_minor=dict(indices=rank_minor[0],determinant=str(rank_minor[1])),dual=list(map(encode,lam)),tight_count=7,strict_slack_count=27,strict_slack_lower_bound=str(min(bounds)),slacks=[dict(column=c,value=encode(s)) for c,s in zip(cells,slacks)],transport_value=encode(primal),rejected_mutations=3,elapsed_seconds=time.monotonic()-started)
 if args.output:args.output.write_text(json.dumps(out,indent=2)+'\n')
 print(json.dumps({k:v for k,v in out.items() if k!='slacks'}))
if __name__=='__main__':main()
