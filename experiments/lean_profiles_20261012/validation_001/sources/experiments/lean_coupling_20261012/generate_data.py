#!/usr/bin/env python3
"""Generate explicit candidates from the frozen D6 orbit table; Lean checks the claims."""
from pathlib import Path
from fractions import Fraction as Q
from math import lcm
import json,sys
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'experiments/round52_candidate_review'))
from independent import orbits,counts
OUTPUT=ROOT/'formal/degree_six/DegreeSix/CouplingData.lean'

def rat(q):
 q=Q(q); return str(q.numerator) if q.denominator==1 else f'({q.numerator}/{q.denominator})'
def vec(xs): return '!['+', '.join(xs)+']'
def poly(p,v='t'):
 return ' + '.join(f'({rat(x)})'+('' if k==0 else f'*{v}'+('' if k==1 else f'^{k}')) for k,x in enumerate(p) if x) or '0'
rows=orbits(); pops=[[3,3,9,1],[3,3,9,1],[4,2,8,2]]
lookup={}; norms=[]
for o,(layer,kind,ix,mass) in enumerate(rows):
 cnt=counts(layer,kind,ix); aa=tuple(c for c,n in enumerate(cnt[:4]) for _ in range(n)); sc=next(c for c in range(4) if cnt[4+c])
 triples=set([(aa[0],aa[1],sc),(aa[1],aa[0],sc)])
 norm=sum(pops[0][i]*pops[1][j]*pops[2][k] for i,j,k in triples)
 norms.append(norm)
 for triple in triples: lookup[layer-1,*triple]=o
mass=[poly([c,a,b],v='t').replace('*t^2','*s') for layer,kind,ix,(c,a,b) in rows]
# The first variable is theta, the second tau. Avoid treating tau as theta squared.
mass=[]
for _,_,_,(c,a,b) in rows:
 mass.append(' + '.join(f'({rat(q)})'+suffix for q,suffix in [(c,''),(a,'*t'),(b,'*s')] if q) or '0')
indices=vec([vec([vec([vec(['some '+str(lookup[l,i,j,k]) if (l,i,j,k) in lookup else 'none' for k in range(4)]) for j in range(4)]) for i in range(4)]) for l in range(2)])
d=json.loads((ROOT/'experiments/round52_candidate/algebra.json').read_text())
common=lcm(*(Q(x).denominator for key in ['tau_numerator','tau_denominator'] for x in d[key]))
tauN=[Q(x)*common for x in d['tau_numerator']]; tauD=[Q(x)*common for x in d['tau_denominator']]
labels=vec([vec([str(c) for c,n in enumerate(pop) for _ in range(n)]) for pop in pops])
text='''import DegreeSix.CouplingModel
import DegreeSix.Pencil
import DegreeSix.RealRoot

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000
set_option maxRecDepth 4096

namespace DegreeSix.Coupling
open scoped BigOperators

def population : Fin 3 → Fin 4 → ℕ := POPULATIONS

/-- Six low and ten high labels per mode, with the canonical marked populations. -/
def category : Fin 3 → Labels → Fin 4 := CATEGORIES

/-- Total orbit masses, in the order of the frozen independent reconstruction. -/
def orbitMass (t s : ℝ) : Fin 14 → ℝ := MASSES

def normalizer : Fin 14 → ℝ := NORMALIZERS

/-- Includes both distinct A-mode orderings exactly once. -/
def orbitIndex : Fin 2 → Fin 4 → Fin 4 → Fin 4 → Option (Fin 14) := INDICES

def density (t s : ℝ) (l : Fin 2) (i j k : Fin 4) : ℝ :=
  match orbitIndex l i j k with
  | none => 0
  | some o => orbitMass t s o / normalizer o

def amplitude (t : ℝ) : Fin 4 → ℝ := (denPoly.aeval t)⁻¹ • clearedNumeratorVector t

def tauNumerator (t : ℝ) : ℝ := TAUN

def tauDenominator (t : ℝ) : ℝ := TAUD

def tau (t : ℝ) : ℝ := tauNumerator t / tauDenominator t

/-- Centering and the common high/low correction are part of the physical potential. -/
def categoryPotential (v : Fin 4 → ℝ) (mode : Fin 3) (c : Fin 4) : ℝ :=
  let alpha := v 0/3-v 1/15+v 2/9-v 3/15
  let raw : Fin 4 → ℝ := if mode = 2 then ![0,v 2,0,v 3] else ![0,v 0,0,v 1]
  let average := if mode = 2 then (v 2+v 3)/8 else (3*v 0+v 1)/16
  raw c-average+((c.val/2 : ℕ)-5/8 : ℝ)*alpha

def candidatePotential (t : ℝ) : Potential := fun mode i =>
  categoryPotential (amplitude t) mode (category mode i)

def categoryCharge : Fin 4 → ℝ := ![-4/9,5/9,-2/15,13/15]

def charge : Potential := fun mode i => categoryCharge (category mode i)

def candidate (t : ℝ) : Weights := fun l i j k =>
  density t (tau t) l (category 0 i) (category 1 j) (category 2 k)

def categoryAllowed (l : Fin 2) (i j k : Fin 4) : Prop :=
  i.val/2+j.val/2+k.val/2=l.val+1

def allowed (l : Fin 2) (i j k : Labels) : Prop :=
  categoryAllowed l (category 0 i) (category 1 j) (category 2 k)

def categoryTarget (l : Fin 2) (c : Fin 4) : ℝ :=
  let low := if c.val<2 then (2/9 : ℝ) else 1/15
  if l=0 then low else 1-low

def target (l : Fin 2) (mode : Fin 3) (i : Labels) : ℝ :=
  categoryTarget l (category mode i)

/-- Nonnegative labeled arrays; exactly the two central layers and all 96 layer margins. -/
def Feasible (B : Weights) : Prop :=
  (∀ l i j k, 0 ≤ B l i j k) ∧
  (∀ l i j k, ¬allowed l i j k → B l i j k=0) ∧
  (∀ l mode i, margin B l mode i=target l mode i)

end DegreeSix.Coupling
'''
for key,value in {'POPULATIONS':vec([vec(list(map(str,p))) for p in pops]),'CATEGORIES':labels,'MASSES':vec(mass),'NORMALIZERS':vec(list(map(str,norms))),'INDICES':indices,'TAUN':poly(tauN),'TAUD':poly(tauD)}.items(): text=text.replace(key,value)
if '--check' in sys.argv: assert OUTPUT.read_text()==text
else: OUTPUT.write_text(text)
print('orbit normalizers',norms,'ordered category cells',len(lookup),'tau common factor',common)
