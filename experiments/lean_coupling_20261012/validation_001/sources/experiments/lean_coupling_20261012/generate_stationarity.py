#!/usr/bin/env python3
"""Generate constant linear-combination witnesses for every category equation."""
from pathlib import Path
from fractions import Fraction as Q
import sys,json
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'experiments/round52_candidate_review'))
from independent import physical_plane,orbits,counts,POP,CHARGE

def solve(A,b):
 rows=[list(map(Q,row))+[Q(x)] for row,x in zip(A,b)];r=0;piv=[]
 for j in range(len(A[0])):
  k=next((k for k in range(r,len(rows)) if rows[k][j]),None)
  if k is None:continue
  rows[r],rows[k]=rows[k],rows[r];d=rows[r][j];rows[r]=[v/d for v in rows[r]]
  for k in range(len(rows)):
   if k!=r:
    d=rows[k][j];rows[k]=[a-d*b for a,b in zip(rows[k],rows[r])]
  piv.append(j);r+=1
 assert all(any(row[:-1]) or not row[-1] for row in rows)
 out=[Q(0)]*len(A[0])
 for j,row in zip(piv,rows):out[j]=row[-1]
 return out
D=json.loads((ROOT/'experiments/round52_candidate/algebra.json').read_text());inds=[0,2,3,4]
R=[]
for i in inds:
 r=[Q(0)]*13;r[0]=-Q(D['b'][i])
 for v,j in enumerate(inds):
  coeff=list(map(Q,D['M0'][i][j]));r[1+v]=coeff[0];r[5+v]=coeff[1] if len(coeff)>1 else 0
 R.append(r)
r=[Q(0)]*13;r[0]=Q(-2,3);r[1:5]=[Q(371,180),Q(-239,180),Q(-71,54),Q(71,90)];r[5]=Q(2,3);r[10]=Q(14,3);R.append(r)
plane=physical_plane();rows=orbits();coefficients=[]
for c in range(8):
 g=[Q(0)]*13;g[0]=-CHARGE[c]
 for v in range(4):g[1+v]=3*plane[c][v]
 for layer,kind,ix,m in rows:
  cnt=counts(layer,kind,ix); ps=[sum(cnt[d]*plane[d][v] for d in range(8)) for v in range(4)]
  for u,w in enumerate(m):
   for v in range(4):g[1+4*u+v]-=w*Q(cnt[c],POP[c])*ps[v]
 co=solve(list(zip(*R)),g);assert all(sum(co[j]*R[j][i] for j in range(5))==g[i] for i in range(13));coefficients.append(co)
output=ROOT/'formal/degree_six/DegreeSix/CouplingStationarity.lean'
text='''import DegreeSix.CouplingLift
import Mathlib.Tactic.LinearCombination

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000
set_option maxRecDepth 4096

namespace DegreeSix.Coupling
open Matrix Set

theorem category_stationarity (t s : ℝ) (v : Fin 4 → ℝ)
    (hP : pencil t *ᵥ v=chargeVector)
    (hT : (14/3)*v 1*s=(-371/180-2*t/3)*v 0+(239/180)*v 1+(71/54)*v 2-(71/90)*v 3+2/3)
    (mode : Fin 3) (c : Fin 4) :
    categoryLaplace (density t s) (categoryPotential v) mode c=categoryCharge c := by
'''
for i in range(4):text+=f'  have h{i} := congrFun hP {i}\n'
text+='  norm_num [pencil,chargeVector,Matrix.mulVec,dotProduct,Fin.sum_univ_succ] at h0 h1 h2 h3\n'
text+='  fin_cases mode <;> fin_cases c\n'
for mode in range(3):
 for c in range(4):
  co=coefficients[c if mode<2 else 4+c]
  lc=' + '.join(f'({v.numerator}/{v.denominator})*'+('hT' if i==4 else f'h{i}') for i,v in enumerate(co) if v)
  text+='  · norm_num [categoryLaplace,density,orbitIndex,orbitMass,normalizer,population,categoryPotential,categoryCharge,Fin.sum_univ_succ]\n'
  text+=f'    linear_combination {lc}\n'
text+='''
theorem candidate_stationary {t : ℝ} (ht : t ∈ Ioo lower upper) :
    laplace (candidate t) (candidatePotential t)=charge := by
  ext mode i
  change laplace (liftWeights (density t (tau t)))
    (liftPotential (categoryPotential (amplitude t))) mode i = _
  rw [lift_laplace]
  exact category_stationarity t (tau t) (amplitude t)
    (pencil_solution t (ne_of_gt (den_positive ht))) (tau_equation ht) mode (category mode i)

end DegreeSix.Coupling
'''
if '--check' in sys.argv:assert output.read_text()==text
else:output.write_text(text)
p=Path(__file__).resolve().parent/'stationarity_coefficients.json'
data={'category_coefficients':[[str(v) for v in c] for c in coefficients],'residual_order':['pencil_row_0','pencil_row_1','pencil_row_2','pencil_row_3','tau_equation'],'all_13_symbolic_coefficients_checked':True}
if '--check' in sys.argv:assert json.loads(p.read_text())==data
else:p.write_text(json.dumps(data,indent=2)+'\n')
print('Stationarity coefficients',coefficients)
