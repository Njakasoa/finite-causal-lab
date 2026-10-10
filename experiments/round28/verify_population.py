"""Check population convexity witness by explicit labeled couplings and energies."""
from pathlib import Path
from fractions import Fraction as F
from itertools import product
import json,sys
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))
from experiments.round28.verify_replication import check_cells,energy

def verify(rec):
 assert rec['schema']=='finite-causal/population-balancing-v1'
 source=json.loads((ROOT/rec['source_certificate']).read_text());m,T,r,q=source['parameters'];l=m-r;k,h=divmod(T*r,m);a=(m-h)*q+r*(k+1-T);fl=F((T-k)*a,T*l)%1;fh=F(k*a,T*r)%1
 n=source['integers'];delta=[[F(v)-(fh if i>=l else fl)for i,v in enumerate(row)]for row in n];cells={tuple(e):F(w)for e,w in source['cells']};check_cells(cells,m,T,r);E,_=energy(cells,delta,m,T)
 categories=sorted({(int(i>=l),v)for row in n for i,v in enumerate(row)});pops=[[row[:l].count(v)if side==0 else row[l:].count(v)for side,v in categories]for row in n]
 labels=[[categories.index((int(i>=l),v))for i,v in enumerate(row)]for row in n];beta={}
 for e,w in cells.items():f=tuple(labels[t][i]for t,i in enumerate(e));beta[f]=beta.get(f,F(0))+w
 mixes=rec['mix'];assert sum(F(z['weight'])for z in mixes)==1 and all(F(z['weight'])>=0 and sorted(z['permutation'])==list(range(T))for z in mixes)
 fractional=[[F(0)]*len(categories)for _ in range(T)];Bcat={}
 for mix in mixes:
  w=F(mix['weight']);perm=mix['permutation']
  for t in range(T):
   for c in range(len(categories)):fractional[t][c]+=w*pops[perm[t]][c]
  for e,z in beta.items():f=tuple(e[perm[t]]for t in range(T));Bcat[f]=Bcat.get(f,F(0))+w*z
 s=rec['dilation'];assert isinstance(s,int)and s>0;bigp=[[v*s for v in row]for row in fractional];assert all(v.denominator==1 for row in bigp for v in row)
 M=s*m;R=s*r;cats=[[c for c,v in enumerate(row)for _ in range(int(v))]for row in bigp];assert all(len(row)==M for row in cats)
 big=[[F(categories[c][1])-(fh if categories[c][0]else fl)for c in row]for row in cats];B={}
 for e in product(range(M),repeat=T):
  ce=tuple(cats[t][i]for t,i in enumerate(e));mass=Bcat.get(ce,F(0))
  if mass:
   denom=1
   for t,c in enumerate(ce):denom*=bigp[t][c]
   B[e]=s*mass/denom
 check_cells(B,M,T,R);mixed,_=energy(B,big,M,T);assert mixed<=s*E;previous=mixed;energies=[]
 for step in rec['steps']:
  t=step['mode'];i,j=step['vertices'];theta=F(step['theta']);assert 0<=t<T and 0<=i<M and 0<=j<M and(i>=s*l)==(j>=s*l)
  gap=big[t][i]-big[t][j];assert gap>=2 and theta==1/gap;swapped={}
  for e,w in B.items():f=list(e);f[t]=j if e[t]==i else i if e[t]==j else e[t];f=tuple(f);swapped[f]=swapped.get(f,F(0))+w
  B={e:(1-theta)*B.get(e,F(0))+theta*swapped.get(e,F(0))for e in B.keys()|swapped.keys()};big[t][i]-=1;big[t][j]+=1
  check_cells(B,M,T,R);v,_=energy(B,big,M,T);assert v<=previous;previous=v;energies.append(str(v))
 mapping=[];small=[]
 for t,row in enumerate(big):
  order=sorted(range(s*l),key=lambda i:row[i])+sorted(range(s*l,M),key=lambda i:row[i]);mp=[0]*M;out=[]
  for start in range(0,M,s):
   group=order[start:start+s];assert len({row[i]for i in group})==1;out.append(row[group[0]])
   for i in group:mp[i]=start//s
  mapping.append(mp);small.append(out)
 Q={}
 for e,w in B.items():f=tuple(mapping[t][i]for t,i in enumerate(e));Q[f]=Q.get(f,F(0))+w/s
 check_cells(Q,m,T,r);final,_=energy(Q,small,m,T);assert s*final<=previous and final<=E
 ints=[[v+(fh if i>=l else fl)for i,v in enumerate(row)]for row in small];expected=rec['final_integers'];assert all(sorted(row[:l])==sorted(want[:l])and sorted(row[l:])==sorted(want[l:])for row,want in zip(ints,expected))
 assert all(v in(0,1)for row in ints for v in row);counts=[sum(row[l:])for row in ints];assert counts==rec['canonical_high_counts']and max(counts)-min(counts)<=1 and sum(counts)==T*r*fh
 N0=T*(l*fl*(1-fl)+r*fh*(1-fh));assert sum(v*v for row in small for v in row)==N0 and(r*fh).denominator!=1
 return dict(status='PASS',source_energy=str(E),population_mixture_energy=str(mixed),energies_after_BR=energies,quotient_energy=str(final),source_norm_excess=str(sum(v*v for row in delta for v in row)-N0),final_norm_excess='0',nonintegral_high_marked=str(r*fh),canonical_high_counts=[int(v)for v in counts],mixed_cells=len(B),quotient_cells=len(Q),transfers=len(rec['steps']))
if __name__=='__main__':print(json.dumps(verify(json.loads(Path(sys.argv[1]).read_text())),indent=2,sort_keys=True))
