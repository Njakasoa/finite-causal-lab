import DegreeSix.GeneralTensorScalarLower

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators

/-- Mass on a high-count layer, allowing a different high set in each mode. -/
def rowLayerMass {m T : ℕ} (A : RealTensor m T)
    (high : Fin T → Fin m → Bool) (j : ℕ) : ℝ :=
  ∑ e, if rowHighCount high e = j then A e else 0

/-- Incidence of a state in one high-count layer, with mode-dependent high sets. -/
def rowLayerMargin {m T : ℕ} (A : RealTensor m T)
    (high : Fin T → Fin m → Bool) (j : ℕ) (t : Fin T) (i : Fin m) : ℝ :=
  ∑ e, if rowHighCount high e = j then (if e t = i then A e else 0) else 0

theorem row_two_layer_point {m T : ℕ} (A : RealTensor m T)
    (high : Fin T → Fin m → Bool) (k : ℕ)
    (hsupport : ∀ e, rowHighCount high e ≠ k →
      rowHighCount high e ≠ k + 1 → A e = 0) (e : Cell m T) :
    A e = (if rowHighCount high e = k then A e else 0) +
      (if rowHighCount high e = k + 1 then A e else 0) := by
  by_cases hk : rowHighCount high e = k
  · have hk1 : rowHighCount high e ≠ k + 1 := by omega
    simp [hk, hk1]
  · by_cases hk1 : rowHighCount high e = k + 1
    · simp [hk, hk1]
    · simp [hk, hk1, hsupport e hk hk1]

theorem row_two_layer_mass {m T : ℕ} (A : RealTensor m T)
    (high : Fin T → Fin m → Bool) (k : ℕ)
    (hsupport : ∀ e, rowHighCount high e ≠ k →
      rowHighCount high e ≠ k + 1 → A e = 0) :
    mass A = rowLayerMass A high k + rowLayerMass A high (k + 1) := by
  unfold mass rowLayerMass
  rw [← Finset.sum_add_distrib]
  exact Finset.sum_congr rfl (fun e _ => row_two_layer_point A high k hsupport e)

theorem row_two_layer_margin {m T : ℕ} (A : RealTensor m T)
    (high : Fin T → Fin m → Bool) (k : ℕ)
    (hsupport : ∀ e, rowHighCount high e ≠ k →
      rowHighCount high e ≠ k + 1 → A e = 0)
    (t : Fin T) (i : Fin m) :
    margin A t i = rowLayerMargin A high k t i +
      rowLayerMargin A high (k + 1) t i := by
  let B : RealTensor m T := fun e => if e t = i then A e else 0
  have hB : ∀ e, rowHighCount high e ≠ k →
      rowHighCount high e ≠ k + 1 → B e = 0 := by
    intro e hk hk1
    simp [B, hsupport e hk hk1]
  change mass B = rowLayerMass B high k + rowLayerMass B high (k + 1)
  exact row_two_layer_mass B high k hB

theorem row_two_layer_moment {m T : ℕ} (A : RealTensor m T)
    (high : Fin T → Fin m → Bool) (k : ℕ)
    (hsupport : ∀ e, rowHighCount high e ≠ k →
      rowHighCount high e ≠ k + 1 → A e = 0) :
    (∑ e, A e * (rowHighCount high e : ℝ)) =
      (k : ℝ) * rowLayerMass A high k +
        ((k : ℝ) + 1) * rowLayerMass A high (k + 1) := by
  have hpoint (e : Cell m T) :
      A e * (rowHighCount high e : ℝ) =
        (if rowHighCount high e = k then A e else 0) * (k : ℝ) +
          (if rowHighCount high e = k + 1 then A e else 0) * ((k : ℝ) + 1) := by
    by_cases hk : rowHighCount high e = k
    · have hk1 : rowHighCount high e ≠ k + 1 := by omega
      simp [hk, hk1]
    · by_cases hk1 : rowHighCount high e = k + 1
      · simp [hk, hk1, Nat.cast_add]
      · simp [hk, hk1, hsupport e hk hk1]
  calc
    _ = ∑ e, ((if rowHighCount high e = k then A e else 0) * (k : ℝ) +
      (if rowHighCount high e = k + 1 then A e else 0) * ((k : ℝ) + 1)) :=
        Finset.sum_congr rfl (fun e _ => hpoint e)
    _ = _ := by
      rw [Finset.sum_add_distrib, ← Finset.sum_mul, ← Finset.sum_mul]
      unfold rowLayerMass
      ring

theorem row_two_layer_numerator {m T : ℕ} (A : RealTensor m T)
    (high : Fin T → Fin m → Bool) (k : ℕ)
    (hsupport : ∀ e, rowHighCount high e ≠ k →
      rowHighCount high e ≠ k + 1 → A e = 0) (z : ℝ) :
    (∑ e, A e * z ^ (rowHighCount high e)) =
      rowLayerMass A high k * z ^ k +
        rowLayerMass A high (k + 1) * z ^ (k + 1) := by
  have hpoint (e : Cell m T) :
      A e * z ^ (rowHighCount high e) =
        (if rowHighCount high e = k then A e else 0) * z ^ k +
          (if rowHighCount high e = k + 1 then A e else 0) * z ^ (k + 1) := by
    by_cases hk : rowHighCount high e = k
    · have hk1 : rowHighCount high e ≠ k + 1 := by omega
      simp [hk, hk1]
    · by_cases hk1 : rowHighCount high e = k + 1
      · simp [hk, hk1]
      · simp [hk, hk1, hsupport e hk hk1]
  calc
    _ = ∑ e, ((if rowHighCount high e = k then A e else 0) * z ^ k +
      (if rowHighCount high e = k + 1 then A e else 0) * z ^ (k + 1)) :=
        Finset.sum_congr rfl (fun e _ => hpoint e)
    _ = _ := by
      rw [Finset.sum_add_distrib, ← Finset.sum_mul, ← Finset.sum_mul]
      rfl

theorem row_two_layer_scalar_lower {m T r : ℕ}
    (hm : 0 < m) (hT : 0 < T) (hrm : r ≤ m)
    (A : RealTensor m T) (high : Fin T → Fin m → Bool)
    (hh : ∀ t, highSize (high t) = r) (k : ℕ)
    (hsupport : ∀ e, rowHighCount high e ≠ k →
      rowHighCount high e ≠ k + 1 → A e = 0)
    (a b : ℝ) (ha : rowLayerMass A high k = a)
    (hb : rowLayerMass A high (k + 1) = b)
    {z : ℝ} (hz : 0 < z) :
    (a * z ^ k + b * z ^ (k + 1)) /
      (((m - r : ℕ) : ℝ) + (r : ℝ) * z ^ T) ≤ norm A := by
  have h := row_scalar_test_le_norm hm hT hrm A high hh hz
  rw [row_two_layer_numerator A high k hsupport z, ha, hb] at h
  exact h

theorem row_scalar_potential_pos {m T : ℕ} (hm : 0 < m)
    (high : Fin T → Fin m → Bool) {z : ℝ} (hz : 0 < z)
    (t : Fin T) (i : Fin m) :
    0 < rowScalarPotential high z t i := by
  unfold rowScalarPotential scalarPotential
  exact div_pos (by split_ifs <;> positivity)
    (scalar_root_pos (T := T) hm (high t) hz)

theorem row_scalar_potential_pow {m T r : ℕ}
    (hm : 0 < m) (hT : 0 < T) (hrm : r ≤ m)
    (high : Fin T → Fin m → Bool)
    (hh : ∀ t, highSize (high t) = r)
    {z : ℝ} (hz : 0 < z) (t : Fin T) (i : Fin m) :
    (rowScalarPotential high z t i) ^ T =
      (if high t i = true then z ^ T else 1) /
        (((m - r : ℕ) : ℝ) + (r : ℝ) * z ^ T) := by
  change (scalarPotential (high t) z t i) ^ T = _
  rw [scalar_potential_pow hm hT (high t) hz t i,
    row_scalar_denominator hrm high hh z t]

theorem row_weighted_margin_two_layers {m T r : ℕ}
    (hm : 0 < m) (hT : 0 < T) (hrm : r ≤ m)
    (A : RealTensor m T) (high : Fin T → Fin m → Bool)
    (hh : ∀ t, highSize (high t) = r) (k : ℕ)
    (hsupport : ∀ e, rowHighCount high e ≠ k →
      rowHighCount high e ≠ k + 1 → A e = 0)
    {z : ℝ} (hz : 0 < z) (t : Fin T) (i : Fin m) :
    margin (weightedTensor A (rowScalarPotential high z)) t i =
      (rowLayerMargin A high k t i * z ^ k +
        rowLayerMargin A high (k + 1) t i * z ^ (k + 1)) /
        (((m - r : ℕ) : ℝ) + (r : ℝ) * z ^ T) := by
  let B : RealTensor m T := fun e => if e t = i then A e else 0
  have hB : ∀ e, rowHighCount high e ≠ k →
      rowHighCount high e ≠ k + 1 → B e = 0 := by
    intro e hk hk1
    simp [B, hsupport e hk hk1]
  have hpoint (e : Cell m T) :
      (if e t = i then weightedTensor A (rowScalarPotential high z) e else 0) =
        B e * (∏ s, rowScalarPotential high z s (e s)) := by
    by_cases he : e t = i <;> simp [B, weightedTensor, he]
  calc
    margin (weightedTensor A (rowScalarPotential high z)) t i =
        ∑ e, B e * (∏ s, rowScalarPotential high z s (e s)) := by
          unfold margin
          exact Finset.sum_congr rfl (fun e _ => hpoint e)
    _ = (∑ e, B e * z ^ (rowHighCount high e)) /
          (((m - r : ℕ) : ℝ) + (r : ℝ) * z ^ T) := by
          simp_rw [row_scalar_product hm hT hrm high hh hz, ← mul_div_assoc]
          exact (Finset.sum_div ..).symm
    _ = _ := by
      rw [row_two_layer_numerator B high k hB z]
      rfl

end DegreeSix.GeneralTensor
