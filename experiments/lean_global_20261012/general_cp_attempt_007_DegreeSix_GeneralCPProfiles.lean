import DegreeSix.GeneralCPLayers
import DegreeSix.GeneralIGAffineDegrees

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralCP
open scoped BigOperators
open DegreeSix.GeneralPopulation
open DegreeSix.GeneralPopulation.CP
open DegreeSix.GeneralPopulation.IG

variable {Mode Label : Type*} [Fintype Mode] [DecidableEq Mode]
  [Fintype Label] [DecidableEq Label]

/-- Real degree data realized by actual natural central tensors. Integer
masses, individual margins, and both supports are part of the conclusion. -/
def RealDegreeFeasible (a b : ℝ) (k : ℕ) (side : Mode → Label → Fin 2)
    (total : Mode → Label → ℕ) (D : Mode → Label → ℝ) : Prop :=
  ∃ A0 A1 : NaturalTensor Mode Label,
    (tensorMass A0 : ℝ) = a ∧ (tensorMass A1 : ℝ) = b ∧
    layerSupported side k A0 ∧ layerSupported side (k + 1) A1 ∧
    (∀ t i, (tensorMargin A0 t i : ℝ) = D t i) ∧
    (∀ t i, tensorMargin A0 t i + tensorMargin A1 t i = total t i)

/-- Nonnegative integer-valued reals have natural representatives. -/
theorem nonnegative_integer_has_natural {x : ℝ} (hx : IntegerValued x) (hn : 0 ≤ x) :
    ∃ n : ℕ, (n : ℝ) = x := by
  obtain ⟨z, hz⟩ := hx
  have hz0 : 0 ≤ z := by exact_mod_cast (hz ▸ hn)
  refine ⟨z.toNat, ?_⟩
  have he : (z.toNat : ℤ) = z := Int.toNat_of_nonneg hz0
  have hc : (z.toNat : ℝ) = (z : ℝ) := by exact_mod_cast he
  exact hc.trans hz

omit [DecidableEq Mode] [DecidableEq Label] in
theorem cast_high_moment (side : Mode → Label → Fin 2) (d : Mode → Label → ℕ) :
    (highMoment side d : ℝ) =
      ∑ t, ∑ i, if side t i = 1 then (d t i : ℝ) else 0 := by
  classical
  simp [highMoment]

/-- CP finite in real coordinates: integrality and bounds are checked before
constructing natural tensors. A real relaxation is not silently rounded. -/
theorem real_degrees_feasible_iff (a b k : ℕ) (side : Mode → Label → Fin 2)
    (total : Mode → Label → ℕ) (D : Mode → Label → ℝ)
    (htotalrow : ∀ t, (∑ i, total t i) = a + b)
    (htotalhigh : highMoment side total = k * a + (k + 1) * b) :
    RealDegreeFeasible (a : ℝ) (b : ℝ) k side total D ↔
      (∀ t i, IntegerValued (D t i) ∧ 0 ≤ D t i ∧ D t i ≤ (total t i : ℝ)) ∧
      (∀ t, (∑ i, D t i) = (a : ℝ)) ∧
      (∑ t, ∑ i, if side t i = 1 then D t i else 0) = (k : ℝ) * (a : ℝ) := by
  classical
  constructor
  · rintro ⟨A0, A1, ha, hb, hs0, hs1, hd, ht⟩
    have ha' : tensorMass A0 = a := by exact_mod_cast ha
    have hb' : tensorMass A1 = b := by exact_mod_cast hb
    have hcrit := (central_realizable_iff a b k side total (tensorMargin A0)
      htotalrow htotalhigh).mp ⟨A0, A1, ha', hb', hs0, hs1, rfl, ht⟩
    refine ⟨?_, ?_, ?_⟩
    · intro t i
      rw [← hd]
      refine ⟨⟨(tensorMargin A0 t i : ℤ), by simp⟩, by positivity, ?_⟩
      exact_mod_cast hcrit.1 t i
    · intro t
      simp only [← hd, ← Nat.cast_sum, hcrit.2.1 t]
    · have he := congrArg (fun x : ℕ => (x : ℝ)) hcrit.2.2
      rw [cast_high_moment] at he
      simpa [hd] using he
  · rintro ⟨hD, hrow, hhigh⟩
    have hn (t : Mode) (i : Label) : ∃ n : ℕ, (n : ℝ) = D t i :=
      nonnegative_integer_has_natural (hD t i).1 (hD t i).2.1
    choose d hd using hn
    have hbound (t : Mode) (i : Label) : d t i ≤ total t i := by
      have he := (hD t i).2.2
      rw [← hd] at he
      exact_mod_cast he
    have hrow' (t : Mode) : (∑ i, d t i) = a := by
      have he := hrow t
      simp only [← hd, ← Nat.cast_sum] at he
      exact_mod_cast he
    have hhigh' : highMoment side d = k * a := by
      have he : (highMoment side d : ℝ) = (k : ℝ) * (a : ℝ) := by
        rw [cast_high_moment]
        simpa only [hd] using hhigh
      exact_mod_cast he
    obtain ⟨A0, A1, ha, hb, hs0, hs1, hm, ht⟩ :=
      (central_realizable_iff a b k side total d htotalrow htotalhigh).mpr
        ⟨hbound, hrow', hhigh'⟩
    refine ⟨A0, A1, by exact_mod_cast ha, by exact_mod_cast hb, hs0, hs1, ?_, ht⟩
    intro t i
    rw [hm, hd]

/-- The exact finite-q relaxed degree at each typed vertex. -/
def igRelaxedDegree (m T r q : ℕ) (side : Fin T → Fin m → Fin 2)
    (t : Fin T) (i : Fin m) : ℝ :=
  if side t i = 1 then relaxedHighDegree m T r q else relaxedLowDegree m T r q

/-- Centered profile data in the lower central layer. -/
def igProfileDegree (m T r q : ℕ) (side : Fin T → Fin m → Fin 2)
    (δ : Fin T → Fin m → ℝ) (t : Fin T) (i : Fin m) : ℝ :=
  igRelaxedDegree m T r q side t i + δ t i

/-- All memory/interface assumptions remain in the causal model; this is
only an integer tensor feasibility assertion, at fixed m,T,r,q. -/
def IGProfileFeasible (m T r q : ℕ) (side : Fin T → Fin m → Fin 2)
    (δ : Fin T → Fin m → ℝ) : Prop :=
  RealDegreeFeasible (finiteLowerMass m T r q) (finiteUpperMass m T r q)
    (layerIndex m T r) side (fun t i => q + (side t i).val)
    (igProfileDegree m T r q side δ)

end DegreeSix.GeneralCP
