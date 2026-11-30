import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Data.Fintype.Powerset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/-!
Finite hyperplane-cut coefficients for independent shared labels. The geometric
input is external: the normalized mean width of a finite support is the sum of
the nonnegative coefficients of cuts crossing it. The statements below prove
the resulting obstruction for arbitrary such coefficients, including cuts
realized by placing the two sides at the endpoints of a unit segment.
-/

set_option autoImplicit false

namespace DegreeSix.DistributedLabelCuts

open scoped BigOperators

variable {V I J : Type*}

/-- One independent label and the logarithm of its alphabet size. -/
structure Label (V : Type*) where
  support : Finset V
  logSize : ℝ

def Crosses (support cut : Finset V) : Prop :=
  (∃ v ∈ support, v ∈ cut) ∧ (∃ v ∈ support, v ∉ cut)

/-- The log-rank of the flattened product of diagonal label tensors. -/
noncomputable def cutLoad [Fintype I] (labels : I → Label V) (cut : Finset V) : ℝ := by
  classical
  exact ∑ i, if Crosses (labels i).support cut then (labels i).logSize else 0

/-- Sum of the prices of the individual labels for a finite weighted cut family. -/
noncomputable def price [Fintype I] (labels : I → Label V) (cuts : Finset (Finset V))
    (weight : Finset V → ℝ) : ℝ := by
  classical
  exact ∑ i, ∑ c ∈ cuts, if Crosses (labels i).support c then weight c * (labels i).logSize else 0

theorem price_eq_sum_cutLoad [Fintype I] (labels : I → Label V) (cuts : Finset (Finset V))
    (weight : Finset V → ℝ) :
    price labels cuts weight = ∑ c ∈ cuts, weight c * cutLoad labels c := by
  classical
  unfold price cutLoad
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl ?_
  intro c _
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl ?_
  intro i _
  by_cases h : Crosses (labels i).support c <;> simp [h]

theorem prices_le_of_cuts_pass [Fintype I] [Fintype J]
    (demand : I → Label V) (supply : J → Label V) (cuts : Finset (Finset V))
    (weight : Finset V → ℝ) (hw : ∀ c ∈ cuts, 0 ≤ weight c)
    (h : ∀ c ∈ cuts, cutLoad demand c ≤ cutLoad supply c) :
    price demand cuts weight ≤ price supply cuts weight := by
  rw [price_eq_sum_cutLoad, price_eq_sum_cutLoad]
  exact Finset.sum_le_sum fun c hc => mul_le_mul_of_nonneg_left (h c hc) (hw c hc)

/-- A unit-distance binary placement realizes the contribution of a single cut.
Thus all finite weighted tests pass exactly when every individual cut passes. -/
theorem cuts_iff_weighted_prices [Fintype I] [Fintype J]
    (demand : I → Label V) (supply : J → Label V) :
    (∀ c, cutLoad demand c ≤ cutLoad supply c) ↔
      ∀ (cuts : Finset (Finset V)) (weight : Finset V → ℝ),
        (∀ c ∈ cuts, 0 ≤ weight c) → price demand cuts weight ≤ price supply cuts weight := by
  classical
  constructor
  · intro h cuts weight hw
    exact prices_le_of_cuts_pass demand supply cuts weight hw (fun c _ => h c)
  · intro h c
    simpa [price_eq_sum_cutLoad] using h {c} (fun _ => 1) (by simp)

/-- The switched resource has smaller spectral value than a three-valued shared label. -/
theorem switched_two_binary_alternatives : 2 * Real.sqrt 2 < 3 := by
  have h : Real.sqrt 2 < (3 / 2 : ℝ) := (Real.sqrt_lt' (by norm_num)).2 (by norm_num)
  linarith

/-- Flattening rank of one binary wire on opposite or identical sides of a cut. -/
def binaryWireRank (cut : Finset (Fin 3)) (u v : Fin 3) : ℕ :=
  if u ∈ cut ↔ v ∈ cut then 1 else 2

/-- Rank for two alternatives placed in disjoint local blocks at all three sites. -/
def switchedCutRank (cut : Finset (Fin 3)) : ℕ :=
  binaryWireRank cut 0 1 + binaryWireRank cut 1 2

theorem switched_singleton_ranks :
    switchedCutRank {0} = 3 ∧ switchedCutRank {1} = 4 ∧ switchedCutRank {2} = 3 := by
  decide

theorem switched_passes_all_nontrivial_cuts :
    ∀ cut : Finset (Fin 3), cut.Nonempty → cut ≠ Finset.univ → 3 ≤ switchedCutRank cut := by
  decide

/-- The spectral rules and the evaluations at the chosen placement are inputs.
The conclusion excludes a local restriction from the switched resource to the target. -/
theorem switched_cannot_supply_shared_label {Tensor : Type*}
    (canSupply : Tensor → Tensor → Prop) (F : Tensor → ℝ)
    (left right switched target : Tensor)
    (hmono : ∀ r t, canSupply r t → F t ≤ F r)
    (hsum : F switched = F left + F right)
    (hleft : F left = Real.sqrt 2) (hright : F right = Real.sqrt 2)
    (htarget : F target = 3) : ¬ canSupply switched target := by
  intro h
  have bound := hmono switched target h
  rw [htarget, hsum, hleft, hright, ← two_mul] at bound
  exact (not_le_of_gt switched_two_binary_alternatives) bound

end DegreeSix.DistributedLabelCuts
