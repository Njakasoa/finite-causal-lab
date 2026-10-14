import DegreeSix.CouplingModel
import DegreeSix.Pencil
import DegreeSix.RealRoot

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000
set_option maxRecDepth 4096

namespace DegreeSix.Coupling
open scoped BigOperators

def population : Fin 3 → Fin 4 → ℕ := ![![3, 3, 9, 1], ![3, 3, 9, 1], ![4, 2, 8, 2]]

/-- Six low and ten high labels per mode, with the canonical marked populations. -/
def category : Fin 3 → Labels → Fin 4 := ![![0, 0, 0, 1, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 3], ![0, 0, 0, 1, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 3], ![0, 0, 0, 0, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 3, 3]]

/-- Total orbit masses, in the order of the frozen independent reconstruction. -/
def orbitMass (t s : ℝ) : Fin 14 → ℝ := ![((34/45)) + ((2/3))*t, ((2/15)) + ((-2/3))*t, ((4/9)) + ((-2/3))*t, ((2/3))*t, ((4/45)) + ((2/3))*t, ((2/45)) + ((-2/3))*t, ((8/15)), ((14/15)) + ((14/3))*s, ((28/15)), ((14/3)), ((28/15)) + ((-14/3))*s, ((28/9)) + ((-14/3))*s, ((14/9)), ((14/3))*s]

def normalizer : Fin 14 → ℝ := ![216, 24, 108, 12, 18, 36, 144, 432, 108, 432, 48, 324, 162, 72]

/-- Includes both distinct A-mode orderings exactly once. -/
def orbitIndex : Fin 2 → Fin 4 → Fin 4 → Fin 4 → Option (Fin 14) := ![![![![none, none, none, some 4], ![none, none, some 6, some 5], ![none, some 2, none, none], ![some 1, some 3, none, none]], ![![none, none, some 6, some 5], ![none, none, none, none], ![some 0, none, none, none], ![none, none, none, none]], ![![none, some 2, none, none], ![some 0, none, none, none], ![none, none, none, none], ![none, none, none, none]], ![![some 1, some 3, none, none], ![none, none, none, none], ![none, none, none, none], ![none, none, none, none]]], ![![![none, none, none, none], ![none, none, none, none], ![none, none, some 7, some 8], ![none, none, some 10, none]], ![![none, none, none, none], ![none, none, none, none], ![none, none, some 9, none], ![none, none, none, none]], ![![none, none, some 7, some 8], ![none, none, some 9, none], ![some 11, some 12, none, none], ![some 13, none, none, none]], ![![none, none, some 10, none], ![none, none, none, none], ![some 13, none, none, none], ![none, none, none, none]]]]

def density (t s : ℝ) (l : Fin 2) (i j k : Fin 4) : ℝ :=
  match orbitIndex l i j k with
  | none => 0
  | some o => orbitMass t s o / normalizer o

def amplitude (t : ℝ) : Fin 4 → ℝ := (denPoly.aeval t)⁻¹ • clearedNumeratorVector t

def tauNumerator (t : ℝ) : ℝ := (585639660) + (-12688844)*t + (-8907120)*t^2 + (2484000)*t^3 + (-864000)*t^4

def tauDenominator (t : ℝ) : ℝ := (1772497160) + (274603700)*t + (-81816000)*t^2 + (-6300000)*t^3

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
