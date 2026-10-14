import DegreeSix.GeneralTensorIGEnergyCoordinates
import DegreeSix.GeneralQuadraticEnergy
import Mathlib.Analysis.InnerProductSpace.PiL2

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators

/-- The actual constraint space for physical potentials, with its Euclidean
inner product. Centering is imposed separately in every mode. -/
def centeredPotentialSpace (m T : ℕ) :
    Submodule ℝ (EuclideanSpace ℝ (Fin T × Fin m)) where
  carrier := {x | ∀ t : Fin T, ∑ i : Fin m, x (t,i) = 0}
  zero_mem' := by simp
  add_mem' := by
    intro x y hx hy t
    simp only [PiLp.add_apply, Finset.sum_add_distrib, hx t, hy t, add_zero]
  smul_mem' := by
    intro a x hx t
    simp only [PiLp.smul_apply, smul_eq_mul, ← Finset.mul_sum, hx t, mul_zero]

def centeredPotentialVector {m T : ℕ} (x : Potential m T)
    (hx : amplitudeCenteredGeneral x) : centeredPotentialSpace m T :=
  ⟨WithLp.toLp 2 (fun p : Fin T × Fin m => x p.1 p.2), hx⟩

def vectorPotential {m T : ℕ} (x : centeredPotentialSpace m T) : Potential m T :=
  fun t i => x.1 (t,i)

theorem vector_potential_centered {m T : ℕ} (x : centeredPotentialSpace m T) :
    amplitudeCenteredGeneral (vectorPotential x) := x.2

theorem vector_potential_inner {m T : ℕ} (x y : centeredPotentialSpace m T) :
    inner ℝ x y = amplitudeDotGeneral (vectorPotential x) (vectorPotential y) := by
  change inner ℝ x.1 y.1 = _
  rw [PiLp.inner_apply, Fintype.sum_prod_type]
  simp only [Real.inner_apply, amplitudeDotGeneral, vectorPotential]
  apply Finset.sum_congr rfl
  intro t _
  apply Finset.sum_congr rfl
  intro i _
  ring

/-- Weighted differences are an actual linear map on the centered space.
The one-half factor accounts for using all ordered mode pairs. -/
def igIncidence {m T : ℕ} (B : RealTensor m T) :
    centeredPotentialSpace m T →ₗ[ℝ]
      EuclideanSpace ℝ (Cell m T × (Fin T × Fin T)) where
  toFun x := WithLp.toLp 2 (fun p =>
    Real.sqrt (B p.1 / 2) *
      (x.1 (p.2.1, p.1 p.2.1) - x.1 (p.2.2, p.1 p.2.2)))
  map_add' := by
    intro x y
    ext p
    simp only [WithLp.toLp_apply, Submodule.coe_add, PiLp.add_apply]
    ring
  map_smul' := by
    intro a x
    ext p
    simp only [WithLp.toLp_apply, Submodule.coe_smul, PiLp.smul_apply, smul_eq_mul]
    ring

theorem ig_incidence_graph_identity {m T : ℕ} (B : RealTensor m T)
    (hB : ∀ e, 0 ≤ B e) (x : centeredPotentialSpace m T) :
    inner ℝ (igIncidence B x) (igIncidence B x) =
      amplitudeGraphGeneral B (vectorPotential x) := by
  rw [PiLp.inner_apply, Fintype.sum_prod_type]
  unfold amplitudeGraphGeneral orderedPairEnergy
  simp only [Fintype.sum_prod_type, Real.inner_apply]
  rw [Finset.sum_div]
  apply Finset.sum_congr rfl
  intro e _
  rw [Finset.mul_sum, Finset.sum_div]
  apply Finset.sum_congr rfl
  intro s _
  rw [Finset.mul_sum, Finset.sum_div]
  apply Finset.sum_congr rfl
  intro t _
  change (Real.sqrt (B e / 2) *
    (x.1 (s,e s) - x.1 (t,e t))) *
    (Real.sqrt (B e / 2) * (x.1 (s,e s) - x.1 (t,e t))) =
      B e * (x.1 (s,e s) - x.1 (t,e t))^2 / 2
  have hsqrt := Real.sq_sqrt (div_nonneg (hB e) (by norm_num : (0:ℝ) ≤ 2))
  nlinarith [sq_nonneg (x.1 (s,e s) - x.1 (t,e t))]

theorem ig_incidence_zero_iff_graph_zero {m T : ℕ} (B : RealTensor m T)
    (hB : ∀ e, 0 ≤ B e) (x : centeredPotentialSpace m T) :
    igIncidence B x = 0 ↔ amplitudeGraphGeneral B (vectorPotential x) = 0 := by
  rw [← ig_incidence_graph_identity B hB x]
  exact inner_self_eq_zero.symm

/-- Kernel membership is tested against every positive-weight cell. No
reference tensor or coarse quotient replaces the actual support. -/
theorem ig_incidence_zero_iff_support_equalities {m T : ℕ}
    (B : RealTensor m T) (hB : ∀ e, 0 ≤ B e) (x : centeredPotentialSpace m T) :
    igIncidence B x = 0 ↔
      ∀ e : Cell m T, 0 < B e → ∀ s t : Fin T,
        x.1 (s,e s) = x.1 (t,e t) := by
  constructor
  · intro hz e he s t
    have hp := congrArg (fun u => u (e,(s,t))) hz
    change Real.sqrt (B e / 2) *
      (x.1 (s,e s) - x.1 (t,e t)) = 0 at hp
    have hs : Real.sqrt (B e / 2) ≠ 0 := ne_of_gt (Real.sqrt_pos.2 (by positivity))
    exact sub_eq_zero.mp ((mul_eq_zero.mp hp).resolve_left hs)
  · intro h
    ext p
    rcases p with ⟨e,s,t⟩
    change Real.sqrt (B e / 2) *
      (x.1 (s,e s) - x.1 (t,e t)) = 0
    by_cases he : 0 < B e
    · rw [h e he s t, sub_self, mul_zero]
    · have hz : B e = 0 := le_antisymm (le_of_not_gt he) (hB e)
      simp [hz]

end DegreeSix.GeneralTensor
