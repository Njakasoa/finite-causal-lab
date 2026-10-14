import DegreeSix.GeneralCPProfiles

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralPopulation.PBEncoding
open scoped BigOperators
open DegreeSix.GeneralCP DegreeSix.GeneralPopulation.IG

/-- A finite category list derived from the actual seed bound, not supplied
    as an oracle or restricted in advance to a numerical profile search. -/
abbrev DegreeCategory (q : ℕ) := Σ s : Fin 2, Fin (q+s.val+1)

def categorySide (q : ℕ) (c : DegreeCategory q) : Fin 2 := c.1

def categoryDegree (q : ℕ) (c : DegreeCategory q) : ℕ := c.2.val

def categoryCharge (q : ℕ) (offset : Fin 2 → ℝ) (c : DegreeCategory q) : ℝ :=
  (categoryDegree q c : ℝ)-offset (categorySide q c)

theorem category_degree_bound (q : ℕ) (c : DegreeCategory q) :
    categoryDegree q c≤q+(categorySide q c).val := by
  have h := c.2.isLt
  unfold categoryDegree categorySide
  omega

def encodeTypedDegrees {Mode Label : Type*} (q : ℕ)
    (side : Mode → Label → Fin 2) (D : Mode → Label → ℕ)
    (hD : ∀ t i, D t i≤q+(side t i).val) : Mode → Label → DegreeCategory q :=
  fun t i => ⟨side t i,⟨D t i,by have hb := hD t i; omega⟩⟩

theorem encoded_side {Mode Label : Type*} (q : ℕ)
    (side : Mode → Label → Fin 2) (D : Mode → Label → ℕ)
    (hD : ∀ t i, D t i≤q+(side t i).val) (t : Mode) (i : Label) :
    categorySide q (encodeTypedDegrees q side D hD t i)=side t i := rfl

theorem encoded_degree {Mode Label : Type*} (q : ℕ)
    (side : Mode → Label → Fin 2) (D : Mode → Label → ℕ)
    (hD : ∀ t i, D t i≤q+(side t i).val) (t : Mode) (i : Label) :
    categoryDegree q (encodeTypedDegrees q side D hD t i)=D t i := rfl

theorem encoded_charge {Mode Label : Type*} (q : ℕ) (offset : Fin 2 → ℝ)
    (side : Mode → Label → Fin 2) (D : Mode → Label → ℕ)
    (hD : ∀ t i, D t i≤q+(side t i).val) (t : Mode) (i : Label) :
    categoryCharge q offset (encodeTypedDegrees q side D hD t i)=
      (D t i : ℝ)-offset (side t i) := rfl

def igOffset (m T r q : ℕ) (c : Fin 2) : ℝ :=
  if c=1 then relaxedHighDegree m T r q else relaxedLowDegree m T r q

/-- Every realized real IG profile supplies natural degree data and a finite
    typed category encoding on the SAME original labels. The masses, all
    bounds and both degree moments are derived from its actual natural tensors.
    No finite-energy certificate, symmetry or positive tensor support is assumed. -/
theorem exists_ig_profile_encoding {m T r q : ℕ}
    (side : Fin T → Fin m → Fin 2) (δ : Fin T → Fin m → ℝ)
    (hseed : IGProfileFeasible m T r q side δ) :
    ∃ a : ℕ, ∃ D : Fin T → Fin m → ℕ, ∃ g : Fin T → Fin m → DegreeCategory q,
      (a : ℝ)=finiteLowerMass m T r q ∧
      (∀ t i, categorySide q (g t i)=side t i) ∧
      (∀ t i, categoryDegree q (g t i)=D t i) ∧
      (∀ t i, categoryCharge q (igOffset m T r q) (g t i)=δ t i) ∧
      (∀ t i, D t i≤q+(side t i).val) ∧
      (∀ t, (∑ i, D t i)=a) ∧
      (∑ t, ∑ i, if side t i=1 then D t i else 0)=layerIndex m T r*a := by
  obtain ⟨A0,A1,ha,hb,hs0,hs1,hd,htotal⟩ := hseed
  let D : Fin T → Fin m → ℕ := tensorMargin A0
  have hD (t : Fin T) (i : Fin m) : D t i≤q+(side t i).val := by
    have h : tensorMargin A0 t i+tensorMargin A1 t i=q+(side t i).val := htotal t i
    dsimp [D]
    omega
  let g : Fin T → Fin m → DegreeCategory q := encodeTypedDegrees q side D hD
  refine ⟨tensorMass A0,D,g,ha,fun _ _ => rfl,fun _ _ => rfl,?_,hD,?_,?_⟩
  · intro t i
    have he := hd t i
    change (D t i : ℝ)=igProfileDegree m T r q side δ t i at he
    change (D t i : ℝ)-igOffset m T r q (side t i)=δ t i
    unfold igProfileDegree igRelaxedDegree at he
    unfold igOffset
    linarith
  · intro t
    exact tensor_margin_sum A0 t
  · exact supported_high_moment side (layerIndex m T r) A0 hs0

end DegreeSix.GeneralPopulation.PBEncoding
