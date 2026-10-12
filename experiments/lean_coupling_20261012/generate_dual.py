#!/usr/bin/env python3
"""Explicit nonnegative gap table for all ordered category triples."""
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[2]
def vec(xs):return '!['+', '.join(xs)+']'
x,z,u,w='v 0','v 1','v 2','v 3'
cube1={(0,0,0):f'{z}*{u}',(1,0,0):'0',(0,1,0):'0',(0,0,1):'0',(0,1,1):'0',(1,1,0):f'{z}*({x}-{u})',(1,0,1):f'{u}*({x}-{z})',(1,1,1):f'{z}*({x}-{u})+{x}*{u}'}
line1={(0,0):f'{z}*{u}',(0,1):'0',(1,0):'0',(1,1):'0',(2,0):f'{x}*({x}-{w})',(2,1):f'{x}^2'}
cube2={(0,0,0):'0',(1,0,0):'0',(0,1,0):'0',(0,0,1):'0',(1,1,0):f'{z}*{x}',(1,0,1):f'{z}*{w}',(0,1,1):f'{x}*{w}',(1,1,1):f'{z}*({x}+{w})+{x}*{w}'}
line2={(0,0):'0',(0,1):'0',(1,0):'0',(1,1):f'{z}*{u}',(2,0):f'{z}^2',(2,1):f'{z}^2+2*{z}*{u}'}
def gap(l,i,j,k):
 if i//2+j//2+k//2!=l+1:return '0'
 if l==0:
  if i//2+j//2==0:return line1[i%2+j%2,k%2]
  low,high=(i,j) if i<2 else(j,i)
  return cube1[low%2,high%2,k%2]
 if i//2+j//2==2:return line2[i%2+j%2,k%2]
 low,high=(i,j) if i<2 else(j,i)
 return cube2[high%2,low%2,k%2]
table=vec([vec([vec([vec([gap(l,i,j,k) for k in range(4)]) for j in range(4)]) for i in range(4)]) for l in range(2)])
text='''import DegreeSix.CouplingLift

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000
set_option maxRecDepth 4096

namespace DegreeSix.Coupling
open Set

def rawPotential (v : Fin 4 → ℝ) (mode : Fin 3) : Fin 4 → ℝ :=
  if mode=2 then ![0,v 2,0,v 3] else ![0,v 0,0,v 1]

def layerOffset (v : Fin 4 → ℝ) (l : Fin 2) : ℝ :=
  (((l.val+1 : ℕ) : ℝ)-15/8)*(v 0/3-v 1/15+v 2/9-v 3/15)-
    2*(3*v 0+v 1)/16-(v 2+v 3)/8

/-- Full squared-cell prices, including physical centering and the type correction. -/
def categoryPrice (v : Fin 4 → ℝ) (l : Fin 2) (mode : Fin 3) (c : Fin 4) : ℝ :=
  (layerOffset v l)^2/3+2*layerOffset v l*rawPotential v mode c+(rawPotential v mode c)^2+
    if l=0 then 2*(v 1*v 2)*(((c.val%2 : ℕ) : ℝ)-1/3) else 0

def gapTable (v : Fin 4 → ℝ) : Fin 2 → Fin 4 → Fin 4 → Fin 4 → ℝ := TABLE

theorem category_dual_identity (v : Fin 4 → ℝ)
    (hr : v 1*v 2=v 0*v 3) (l : Fin 2) (i j k : Fin 4) (ha : categoryAllowed l i j k) :
    (categoryPotential v 0 i+categoryPotential v 1 j+categoryPotential v 2 k)^2-
      (categoryPrice v l 0 i+categoryPrice v l 1 j+categoryPrice v l 2 k)=2*gapTable v l i j k := by
  fin_cases l <;> fin_cases i <;> fin_cases j <;> fin_cases k <;>
    norm_num [categoryAllowed] at ha
  all_goals
    norm_num [categoryPotential,categoryPrice,layerOffset,rawPotential,gapTable]
    nlinarith only [hr]

theorem gapTable_nonneg (v : Fin 4 → ℝ)
    (hp : ∀ i,0<v i) (ho : v 1<v 0 ∧ v 2<v 0 ∧ v 3<v 0)
    (l : Fin 2) (i j k : Fin 4) : 0≤gapTable v l i j k := by
  have h0:=hp 0
  have h1:=hp 1
  have h2:=hp 2
  have h3:=hp 3
  have hd1 : 0≤v 0-v 1 := le_of_lt (sub_pos.mpr ho.1)
  have hd2 : 0≤v 0-v 2 := le_of_lt (sub_pos.mpr ho.2.1)
  have hd3 : 0≤v 0-v 3 := le_of_lt (sub_pos.mpr ho.2.2)
  fin_cases l <;> fin_cases i <;> fin_cases j <;> fin_cases k <;>
    norm_num [gapTable] <;> positivity

theorem density_gap_zero (v : Fin 4 → ℝ) (t s : ℝ) (l : Fin 2) (i j k : Fin 4) :
    density t s l i j k*gapTable v l i j k=0 := by
  fin_cases l <;> fin_cases i <;> fin_cases j <;> fin_cases k <;>
    norm_num [density,orbitIndex,gapTable]

def prices (t : ℝ) : Fin 2 → Potential := fun l mode i =>
  categoryPrice (amplitude t) l mode (category mode i)

theorem dual_nonneg {t : ℝ} (ht : t ∈ Ioo lower upper) (hf : thetaPoly.aeval t=0)
    (l : Fin 2) (i j k : Labels) (ha : allowed l i j k) :
    0≤slack (prices t) (candidatePotential t) l i j k := by
  change 0≤(categoryPotential (amplitude t) 0 (category 0 i)+
      categoryPotential (amplitude t) 1 (category 1 j)+
      categoryPotential (amplitude t) 2 (category 2 k))^2-
    (categoryPrice (amplitude t) l 0 (category 0 i)+
      categoryPrice (amplitude t) l 1 (category 1 j)+
      categoryPrice (amplitude t) l 2 (category 2 k))
  rw [category_dual_identity _ (amplitude_relation ht hf) _ _ _ _ ha]
  exact mul_nonneg (by norm_num) (gapTable_nonneg _ (amplitude_positive ht) (amplitude_largest ht) _ _ _ _)

theorem dual_complementarity {t : ℝ} (ht : t ∈ Ioo lower upper) (hf : thetaPoly.aeval t=0)
    (l : Fin 2) (i j k : Labels) :
    candidate t l i j k*slack (prices t) (candidatePotential t) l i j k=0 := by
  by_cases ha : allowed l i j k
  · change density t (tau t) l (category 0 i) (category 1 j) (category 2 k)*
      ((categoryPotential (amplitude t) 0 (category 0 i)+
        categoryPotential (amplitude t) 1 (category 1 j)+
        categoryPotential (amplitude t) 2 (category 2 k))^2-
      (categoryPrice (amplitude t) l 0 (category 0 i)+
        categoryPrice (amplitude t) l 1 (category 1 j)+
        categoryPrice (amplitude t) l 2 (category 2 k)))=0
    rw [category_dual_identity _ (amplitude_relation ht hf) _ _ _ _ ha]
    have hz:=density_gap_zero (amplitude t) t (tau t) l (category 0 i) (category 1 j) (category 2 k)
    nlinarith only [hz]
  · have hz:=density_supported t (tau t) l (category 0 i) (category 1 j) (category 2 k) ha
    change density t (tau t) l (category 0 i) (category 1 j) (category 2 k)*_=0
    rw [hz,zero_mul]

end DegreeSix.Coupling
'''.replace('TABLE',table)
p=ROOT/'formal/degree_six/DegreeSix/CouplingDual.lean'
if '--check' in sys.argv:assert p.read_text()==text
else:p.write_text(text)
print('Full dual identity and gaps for 48 allowed ordered category cells; 25 active.')
