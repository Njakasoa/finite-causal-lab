"""Independent exact certificate: determinants by permutations, no RREF."""
from pathlib import Path
from itertools import combinations,permutations
import argparse,json,signal,time
HERE=Path(__file__).resolve().parent

def det(a):
 n=len(a);out=0
 for p in permutations(range(n)):
  sign=(-1)**sum(p[i]>p[j]for i in range(n)for j in range(i+1,n));term=sign
  for i in range(n):term*=a[i][p[i]]
  out+=term
 return out

def check(c):
 cells=c['columns'];d=c['direction'];assert len(cells)==len(d)==7 and all(d)
 assert len({tuple(x)for x in cells})==7
 for x in cells:assert len(x)==8 and all(isinstance(y,int)and y>=0 for y in x)and sum(x[:4])==sum(x[4:])==2 and x[2]+x[3]+x[6]+x[7]==2
 assert all(sum(w*x[i]for w,x in zip(d,cells))==0 for i in range(8))
 A=[[x[i]for x in cells]for i in range(8)]
 minor=None
 for rows in combinations(range(8),6):
  for cols in combinations(range(7),6):
   z=det([[A[i][j]for j in cols]for i in rows])
   if z:minor=dict(rows=rows,columns=cols,determinant=z);break
  if minor:break
 assert minor
 D=[[sum(w*x[i]*x[j]for w,x in zip(d,cells))for j in range(8)]for i in range(8)]
 assert D==c['moment_matrix']
 kernels=[[1]*4+[0]*4,[0]*4+[1]*4,[0,0,1,1]*2]
 assert all(sum(D[i][j]*v[j]for j in range(8))==0 for v in kernels for i in range(8))
 dm=None
 for I in combinations(range(8),5):
  z=det([[D[i][j]for j in I]for i in I])
  if z:dm=dict(indices=I,determinant=z);break
 assert dm
 plus=[abs(w)+w for w in d];minus=[abs(w)-w for w in d]
 margins=lambda weights:[sum(w*x[i]for w,x in zip(weights,cells))for i in range(8)]
 assert all(w>=0 for w in plus+minus)and margins(plus)==margins(minus)
 return dict(column_rank_minor=minor,moment_rank_minor=dm,moment_rank=5,margins=margins(plus),positive_endpoint=plus,negative_endpoint=minus)

def main():
 signal.alarm(540);start=time.monotonic();p=argparse.ArgumentParser();p.add_argument('--output',type=Path,default=HERE/'verification.json');args=p.parse_args();c=json.loads((HERE/'candidate.json').read_text());result=check(c)
 altered=json.loads(json.dumps(c));altered['direction'][0]+=1
 try:check(altered)
 except AssertionError:rejected=True
 else:rejected=False
 assert rejected
 out=dict(status='PASS_EXACT_RANK5_CIRCUIT',scope='One combinatorial layer circuit and rational same-margin endpoints; no IG CP or energetic optimality asserted',**result,rejected_mutations=['direction_entry'],elapsed_seconds=time.monotonic()-start)
 args.output.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
if __name__=='__main__':main()
