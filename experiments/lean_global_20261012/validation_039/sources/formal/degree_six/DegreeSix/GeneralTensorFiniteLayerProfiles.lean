import DegreeSix.GeneralTensorCenteredProfileLattice
import Mathlib.Data.Fintype.Pi

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor

/-- Integer numerator tables of bounded centered GH lower-layer degrees.
The bound and format are fixed; q and the tensor are absent. -/
def boundedCenteredLayerNumerators (m T r : ℕ) (D : ℝ) :
    Set (Fin T → Fin m → ℤ) :=
  {z | ∀ t i, |(z t i : ℝ)| ≤ (centeredLayerScale m T r : ℝ) * D}

/-- A family of centered real degree tables. This is an image of bounded
integer numerators, not a family of whole tensors or absolute degrees. -/
def centeredLayerProfileFamily (m T r : ℕ) (D : ℝ) :
    Set (Fin T → Fin m → ℝ) :=
  (fun z : Fin T → Fin m → ℤ =>
    fun t i => (z t i : ℝ) / (centeredLayerScale m T r : ℝ)) ''
      boundedCenteredLayerNumerators m T r D

theorem bounded_centered_layer_numerators_finite (m T r : ℕ) (D : ℝ) :
    (boundedCenteredLayerNumerators m T r D).Finite := by
  obtain ⟨N, hN⟩ := exists_nat_gt ((centeredLayerScale m T r : ℝ) * D)
  apply (Set.Finite.pi' (fun _ : Fin T =>
    Set.Finite.pi' (fun _ : Fin m =>
      Set.finite_Icc (-(N : ℤ)) (N : ℤ)))).subset
  intro z hz t i
  have hb : |(z t i : ℝ)| ≤ (N : ℝ) := (hz t i).trans hN.le
  obtain ⟨hlo, hhi⟩ := abs_le.mp hb
  constructor
  · exact_mod_cast hlo
  · exact_mod_cast hhi

theorem centered_layer_profile_family_finite (m T r : ℕ) (D : ℝ) :
    (centeredLayerProfileFamily m T r D).Finite :=
  (bounded_centered_layer_numerators_finite m T r D).image _

/-- The actual centered degree table enters the same finite family whenever
every genuine layer-degree deviation obeys a uniform real bound. -/
theorem centered_layer_profile_family_mem {m T r q : ℕ}
    (hT : 0 < T) (hr : 0 < r) (hrm : r < m)
    (D : ℝ) (A : IntegerTensor m T)
    (high : Fin T → Fin m → Bool)
    (hbound : ∀ t i, |centeredLayerDeviation r q A high t i| ≤ D) :
    (fun t i => centeredLayerDeviation r q A high t i) ∈
      centeredLayerProfileFamily m T r D := by
  refine ⟨centeredLayerNumerator r q A high, ?_, ?_⟩
  · intro t i
    rw [centered_layer_numerator_cast hT hr hrm]
    rw [abs_mul, abs_of_nonneg (Nat.cast_nonneg _)]
    exact mul_le_mul_of_nonneg_left (hbound t i) (Nat.cast_nonneg _)
  · funext t i
    exact (centered_layer_deviation_eq_div hT hr hrm A high t i).symm

end DegreeSix.GeneralTensor
