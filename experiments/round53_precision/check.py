"""Exact constants and rational full-size reference for the denominator obstruction.
Finite checks support, but do not prove, the universal analytic rank argument.
"""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import argparse,json,time,signal
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent

def solve(A,b):
 n=len(b);rows=[list(map(F,a))+[F(v)]for a,v in zip(A,b)]
 for j in range(n):
  k=next(k for k in range(j,n)if rows[k][j]);rows[j],rows[k]=rows[k],rows[j]
  t=rows[j][j];rows[j]=[v/t for v in rows[j]]
  for i in range(n):
   if i==j:continue
   t=rows[i][j]
   if t:rows[i]=[a-t*b for a,b in zip(rows[i],rows[j])]
 return[r[-1]for r in rows]

def determinant(A):
 a=[list(row)for row in A];n=len(a);previous=1;sign=1
 for k in range(n-1):
  j=next(j for j in range(k,n)if a[j][k]);a[k],a[j]=a[j],a[k]
  if j!=k:sign=-sign
  pivot=a[k][k]
  for i in range(k+1,n):
   for j in range(k+1,n):
    v=a[i][j]*pivot-a[i][k]*a[k][j];assert v%previous==0;a[i][j]=v//previous
   a[i][k]=0
  previous=pivot
 return sign*a[-1][-1]

def main():
 signal.alarm(540);start=time.monotonic();p=argparse.ArgumentParser();p.add_argument('--output',type=Path,default=HERE/'verification.json');args=p.parse_args()
 source=json.loads((ROOT/'experiments/round52_candidate_review/verification.json').read_text());P=source['energy_minimal_polynomial'];low,high=map(F,source['energy_interval']);assert 3<low<high<4 and source['energy_field_degree']==6
 M=sum(i*abs(a)*5**(i-1)for i,a in enumerate(P)if i);rho=F(2025,524288);kappa=rho/F(M*2025**6*4**270);assert 0<kappa<1
 N=48;D=2700;L=[[F(0)]*N for _ in range(N)];margins=[[F(0)]*N for _ in range(2)];edges=0
 for a,b,c in product(range(16),repeat=3):
  layer=sum(i>=6 for i in(a,b,c))
  if layer not in(1,2):continue
  weight=F(1,540)if layer==1 else F(7,900);assert (weight*D).denominator==1;edge=(a,16+b,32+c);edges+=1
  for i in edge:
   margins[layer-1][i]+=weight;L[i][i]+=2*weight
   for j in edge:
    if i!=j:L[i][j]-=weight
 for i in range(N):
  assert margins[0][i]==(F(2,9)if i%16<6 else F(1,15))and sum(row[i]for row in margins)==1
 pairs=[(16*t+i,16*t+15)for t in range(3)for i in range(15)]
 A=[[L[i][j]-L[i][j0]-L[i0][j]+L[i0][j0]for j,j0 in pairs]for i,i0 in pairs]
 assert all(A[i][i]==4 for i in range(45));K=[[int(v*D)for v in row]for row in A];assert all(F(k,D)==v for row,arow in zip(K,A)for k,v in zip(row,arow))
 det=determinant(K);assert 0<det<=(4*D)**45
 charges=[]
 for pops in ((3,3,9,1),(3,3,9,1),(4,2,8,2)):
  for n,d in zip(pops,(F(-4,9),F(5,9),F(-2,15),F(13,15))):charges.extend([d]*n)
 vec=[charges[i]-charges[j]for i,j in pairs];assert all((45*v).denominator==1 for v in vec)
 x=solve(A,vec);value=sum(a*b for a,b in zip(vec,x));assert value>high
 denominator=value.denominator;assert (2025*det)%denominator==0 and denominator<=2025*(4*D)**45
 poly=sum(F(a)*value**i for i,a in enumerate(P));assert poly and abs(poly)>=F(1,denominator**6)
 assert rho*(value-high)>=kappa/F(D**270)
 # Singular estimable reference: rank-one principal solve gives the same value.
 G=[[F(1,7),F(2,7)],[F(2,7),F(4,7)]];q=[F(1,3),F(2,3)];sol=[F(7,3),F(0)];assert all(sum(a*b for a,b in zip(row,sol))==b for row,b in zip(G,q));singular_value=sum(a*b for a,b in zip(q,sol));assert singular_value==F(7,9)
 # Dropping PSD invalidates a diagonal-only denominator bound.
 bad=[[F(0),F(101)],[F(101),F(0)]];bad_x=solve(bad,[1,1]);bad_value=sum(bad_x);assert bad_value==F(2,101)and bad_value.denominator>1
 # Dropping symmetry makes c dot x dependent on the exact solution.
 nonsymmetric=[[1,1],[0,0]];solutions=([1,0],[0,1]);assert all([sum(a*b for a,b in zip(row,x))for row in nonsymmetric]==[1,0]for x in solutions);assert solutions[0][0]!=solutions[1][0]
 out=dict(status='PASS',scope='Exact D6 constants, complete rational B0 reference and singular rank-one regression; universal denominator and periodicity theorems proved separately.',algebraic_degree=6,U_dimension=45,diagonal_bound=4,charge_denominator=45,energy_derivative_bound=M,energy_interval=[str(low),str(high)],coefficient_factor=str(rho),gap_exponent=270,kappa=str(kappa),reference_denominator=D,reference_cells=edges,reference_energy=str(value),reference_energy_denominator=denominator,reference_principal_determinant=det,singular_reference_energy=str(singular_value),non_psd_counterexample_energy=str(bad_value),non_symmetric_solution_values=[1,0],elapsed_seconds=time.monotonic()-start)
 args.output.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items()if k not in('kappa','reference_principal_determinant','energy_interval')},indent=2))
if __name__=='__main__':main()
