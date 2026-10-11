"""Independent exact realization of one CP profile and two-layer coupling."""
from fractions import Fraction as F
from itertools import product
from math import factorial,comb
from pathlib import Path
import argparse,json,signal,time
ROOT=Path(__file__).resolve().parents[2]

def linear(a,b):
 rows=[list(map(F,row))+[F(x)] for row,x in zip(a,b)];n=len(b)
 for j in range(n):
  p=next(i for i in range(j,n) if rows[i][j]);rows[j],rows[p]=rows[p],rows[j]
  z=rows[j][j];rows[j]=[x/z for x in rows[j]]
  for i in range(n):
   if i!=j:
    z=rows[i][j];rows[i]=[x-z*y for x,y in zip(rows[i],rows[j])]
 return [row[-1] for row in rows]

def main():
 signal.alarm(540);start=time.monotonic();p=argparse.ArgumentParser();p.add_argument('--output',type=Path);args=p.parse_args()
 data=json.loads((ROOT/'experiments/round56_cp/candidate.json').read_text())
 assert [data[x] for x in('m','l','r','T','k','h','q_residue','q_period')]==[9,4,5,4,2,2,6,40]
 n=[1,3,2,3,2,2,1,4];assert data['populations']==n
 # Direct degree formula and invariant fractional parts on the entire class.
 assert F(7*40,8).denominator==F(7*40,10).denominator==1
 fl=F(37,8)-4;fh=F(37,10)-3
 assert (fl,fh)==(F(5,8),F(7,10))
 assert 4*fl+5*fh==6 and 4*5*fh==14
 assert n[1]+n[3]==n[5]+n[7]==6 and 2*n[3]+2*n[7]==14
 delta=[-fl,1-fl,-fh,1-fh]*2;K=[2*x for x in n]
 assert sum(n[i]*delta[i] for i in range(4))==sum(n[i]*delta[i] for i in range(4,8))==0
 columns=json.loads((ROOT/'experiments/round55_rank5/candidate.json').read_text())['columns']
 weights=list(map(F,data['solution']['weights']));assert min(weights)>0
 expected=[F(7*x,4 if i%4<2 else 5) for i,x in enumerate(n)]
 assert all(sum(w*c[i] for w,c in zip(weights,columns))==expected[i] for i in range(8))
 assert sum(weights)==7
 # Build the second layer from its uniform labeled law, independently of search.
 comp=[c for c in product(range(3),repeat=4) if sum(c)==2]
 extras=[];extraweights=[];label_count=comb(4,3)*5**3*4
 for a in comp:
  for b in comp:
   c=a+b
   if c[2]+c[3]+c[6]+c[7]!=3:continue
   count=1
   for group in range(2):
    mult=factorial(2)
    for i in range(4):mult//=factorial(c[4*group+i])
    count*=mult
   for i in range(8):count*=n[i]**c[i]
   extras.append(c);extraweights.append(F(2*count,label_count))
 assert len(extras)==24 and sum(extraweights)==2
 assert all(sum(w*c[i] for w,c in zip(extraweights,extras))==K[i]-expected[i] for i in range(8))
 allcols=columns+extras;allweights=weights+extraweights
 M=[[F(4*K[i]*(i==j))-sum(w*c[i]*c[j] for w,c in zip(allweights,allcols)) for j in range(8)] for i in range(8)]
 charge=[K[i]*delta[i] for i in range(8)];active=[1,2,3,5,6,7]
 P=[[F(0) for _ in active] for _ in range(8)]
 for a,i in enumerate(active):
  P[i][a]=1;anchor=0 if i<4 else 4;P[anchor][a]=-F(n[i],n[anchor])
 reduced=[[sum(P[i][a]*M[i][j]*P[j][b] for i in range(8) for j in range(8)) for b in range(6)] for a in range(6)]
 rhs=[sum(P[i][a]*charge[i] for i in range(8)) for a in range(6)]
 sol=linear(reduced,rhs);potential=[sum(P[i][a]*sol[a] for a in range(6)) for i in range(8)]
 assert all(sum(n[i]*potential[i] for i in range(g,g+4))==0 for g in (0,4))
 assert all(sum(M[i][j]*potential[j] for j in range(8))==charge[i] for i in range(8))
 energy=sum(x*y for x,y in zip(charge,potential))
 # An explicit margin-preserving midpoint move strictly lowers the energy.
 v=[F(columns[0][i]-columns[1][i]) for i in range(8)]
 eps=min(weights[0],weights[1])/2
 midpoint=[F(columns[0][i]+columns[1][i],2) for i in range(8)]
 assert all(x.denominator==1 for x in midpoint)
 vp=[sum(P[i][a]*v[i] for i in range(8)) for a in range(6)]
 moved=[[reduced[a][b]+eps*vp[a]*vp[b]/2 for b in range(6)] for a in range(6)]
 movedsol=linear(moved,rhs);movedenergy=sum(x*y for x,y in zip(rhs,movedsol))
 assert movedenergy<energy
 assert potential[4]!=potential[5] # Necessary lower-exposure midpoint equality fails.
 altered=weights[:];altered[0]+=F(1,100)
 assert any(sum(w*c[i] for w,c in zip(altered,columns))!=expected[i] for i in range(8))
 out=dict(status='PASS_EXACT_CP_AND_FEASIBLE_COUPLING',scope='Admissible two-layer coupling and its rational energy, explicitly not globally optimal',profile='m9_T4_r5_q6mod40',layer2_orbits=7,layer3_orbits=24,weights_layer3=list(map(str,extraweights)),potential_weighted_group_gauges=list(map(str,potential)),energy=str(energy),B_low_potential_gap=str(potential[5]-potential[4]),midpoint_move=dict(epsilon=str(eps),added_column=list(map(int,midpoint)),added_weight=str(2*eps),energy=str(movedenergy),strictly_improved=True),rejected_mutations=1,elapsed_seconds=time.monotonic()-start)
 if args.output:args.output.write_text(json.dumps(out,indent=2)+'\n')
 print(json.dumps(out))
if __name__=='__main__':main()
