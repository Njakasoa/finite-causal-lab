import DegreeSix.GeneralTensorLayerConstantReference
import DegreeSix.GeneralTensorGlobalCurvature
import DegreeSix.GeneralTensorGHRootEstimates

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators

/-- Equal total margins cancel the leading two-layer term. Only the upper
layer's discrepancy survives, multiplied by `z-1`. -/
theorem scalar_residual_identity {m T : ℕ}
    (hm : 0 < m) (hT : 0 < T)
    (A C : RealTensor m T) (hC : ∀ e, 0 ≤ C e)
    (high : Fin m → Bool) (k : ℕ)
    (hsA : ∀ e, highCount high e ≠ k →
      highCount high e ≠ k + 1 → A e = 0)
    (hsC : ∀ e, highCount high e ≠ k →
      highCount high e ≠ k + 1 → C e = 0)
    (hmargin : ∀ t i, margin A t i = margin C t i)
    {z : ℝ} (hz : 0 < z)
    (hCmax : evaluate C (scalarPotential high z) = norm C)
    (t : Fin T) (i : Fin m) :
    residualGradient A (scalarPotential high z) (norm C) t i =
      z ^ k * (z - 1) *
        (layerMargin A high (k + 1) t i -
          layerMargin C high (k + 1) t i) /
        ((T : ℝ) * (if high i = true then z ^ T else 1)) := by
  let y : Potential m T := scalarPotential high z
  let D := scalarDenominator (T := T) high z
  let S : ℝ := if high i = true then z ^ T else 1
  have hD : D ≠ 0 := ne_of_gt (scalar_denominator_pos hm high hz)
  have hS : S ≠ 0 := by
    dsimp [S]
    split_ifs <;> positivity
  have hTr : (T : ℝ) ≠ 0 := by exact_mod_cast Nat.ne_of_gt hT
  have hy : ∀ t i, 0 < y t i := by
    intro s v
    exact div_pos (by split_ifs <;> positivity)
      (scalar_root_pos (T := T) hm high hz)
  have hstat := positive_maximizer_weighted_margins hm hT C hC y
    (scalar_potential_mem hm hT high hz) hy hCmax t i
  have hwmA := weighted_margin_two_layers hm hT A high k hsA hz t i
  have hwmC := weighted_margin_two_layers hm hT C high k hsC hz t i
  have hmargin' :
      layerMargin A high k t i + layerMargin A high (k + 1) t i =
        layerMargin C high k t i + layerMargin C high (k + 1) t i := by
    rw [← margin_eq_two_layer_margins A high k hsA t i,
      ← margin_eq_two_layer_margins C high k hsC t i]
    exact hmargin t i
  have hdiff : margin (weightedTensor A y) t i -
      margin (weightedTensor C y) t i =
      z ^ k * (z - 1) *
        (layerMargin A high (k + 1) t i -
          layerMargin C high (k + 1) t i) / D := by
    rw [hwmA, hwmC, pow_succ]
    dsimp only [D] at hD ⊢
    field_simp [hD]
    linear_combination hmargin'
  have hypow : (y t i) ^ T = S / D := by
    simpa only [y, S, D] using scalar_potential_pow hm hT high hz t i
  have hyne : (y t i) ^ T ≠ 0 := pow_ne_zero _ (ne_of_gt (hy t i))
  calc
    residualGradient A y (norm C) t i =
        (margin (weightedTensor A y) t i -
          margin (weightedTensor C y) t i) /
          ((T : ℝ) * (y t i) ^ T) := by
            unfold residualGradient tangentCoefficient
            rw [hstat]
            field_simp [hTr, hyne]
    _ = z ^ k * (z - 1) *
        (layerMargin A high (k + 1) t i -
          layerMargin C high (k + 1) t i) /
          ((T : ℝ) * S) := by
            rw [hdiff, hypow]
            field_simp [hD, hS, hTr]

/-- Cellwise approximation controls every one-index layer margin by the
total number of cells, with no tensor symmetry premise. -/
theorem layer_margin_error_le_card {m T : ℕ}
    (A C : RealTensor m T) (high : Fin m → Bool) (j : ℕ)
    (K : ℝ) (hK : 0 ≤ K) (hdist : ∀ e, |A e - C e| ≤ K)
    (t : Fin T) (i : Fin m) :
    |layerMargin A high j t i - layerMargin C high j t i| ≤
      (Fintype.card (Cell m T) : ℝ) * K := by
  classical
  let s : Finset (Cell m T) := Finset.univ.filter
    (fun e => highCount high e = j)
  have hcard : s.card ≤ Fintype.card (Cell m T) := by
    simpa [s] using Finset.card_le_card (Finset.filter_subset
      (fun e : Cell m T => highCount high e = j) Finset.univ)
  have hterm (e : Cell m T) :
      |(if e t = i then A e else 0) -
        (if e t = i then C e else 0)| ≤ K := by
    by_cases he : e t = i
    · simpa [he] using hdist e
    · simpa [he] using hK
  change |(∑ e ∈ s, if e t = i then A e else 0) -
    (∑ e ∈ s, if e t = i then C e else 0)| ≤ _
  rw [← Finset.sum_sub_distrib]
  calc
    _ ≤ ∑ e ∈ s,
        |(if e t = i then A e else 0) -
          (if e t = i then C e else 0)| := Finset.abs_sum_le_sum_abs _ _
    _ ≤ ∑ _e ∈ s, K := by
      apply Finset.sum_le_sum
      intro e _
      exact hterm e
    _ = (s.card : ℝ) * K := by simp [nsmul_eq_mul]
    _ ≤ (Fintype.card (Cell m T) : ℝ) * K := by
      exact mul_le_mul_of_nonneg_right (by exact_mod_cast hcard) hK

/-- Every coordinate of the GH tangent residual is `O(1/q)`. The coarse
constant omits the optional factor `1/T`, which keeps the endpoint cases
uniform and is sufficient for the cubic norm defect. -/
theorem scalar_residual_abs_le_inv_q {m T q k : ℕ}
    (hm : 0 < m) (hT : 0 < T) (hq : 1 ≤ q) (hk : k ≤ T)
    (A C : RealTensor m T) (hC : ∀ e, 0 ≤ C e)
    (high : Fin m → Bool)
    (hsA : ∀ e, highCount high e ≠ k →
      highCount high e ≠ k + 1 → A e = 0)
    (hsC : ∀ e, highCount high e ≠ k →
      highCount high e ≠ k + 1 → C e = 0)
    (hmargin : ∀ t i, margin A t i = margin C t i)
    (K : ℝ) (hK : 0 ≤ K) (hdist : ∀ e, |A e - C e| ≤ K)
    {z : ℝ} (hz : 1 < z) (hzupper : z ≤ 1 + 1 / (q : ℝ))
    (hCmax : evaluate C (scalarPotential high z) = norm C)
    (t : Fin T) (i : Fin m) :
    |residualGradient A (scalarPotential high z) (norm C) t i| ≤
      (2 : ℝ) ^ T * (Fintype.card (Cell m T) : ℝ) * K / (q : ℝ) := by
  let S : ℝ := if high i = true then z ^ T else 1
  let δ := layerMargin A high (k + 1) t i -
    layerMargin C high (k + 1) t i
  let B : ℝ := (2 : ℝ) ^ T * (Fintype.card (Cell m T) : ℝ) * K
  have hq0 : (0 : ℝ) < (q : ℝ) := by exact_mod_cast (by omega : 0 < q)
  have hq1 : (1 : ℝ) ≤ (q : ℝ) := by exact_mod_cast hq
  have hTr : (0 : ℝ) < (T : ℝ) := by exact_mod_cast hT
  have hS : 1 ≤ S := by
    dsimp [S]
    split_ifs
    · exact one_le_pow₀ hz.le
    · exact le_refl _
  have hDen : 0 < (T : ℝ) * S := mul_pos hTr (lt_of_lt_of_le zero_lt_one hS)
  have hDen1 : 1 ≤ (T : ℝ) * S := by
    have hT1 : (1 : ℝ) ≤ (T : ℝ) := by exact_mod_cast hT
    nlinarith
  have hz2 : z ≤ 2 := by
    have hqinv : 1 / (q : ℝ) ≤ 1 :=
      (div_le_iff₀ hq0).2 (by nlinarith)
    linarith
  have hpow : z ^ k ≤ (2 : ℝ) ^ T :=
    (pow_le_pow_right₀ hz.le hk).trans
      (pow_le_pow_left₀ (by linarith : 0 ≤ z) hz2 T)
  have hgap : 0 ≤ z - 1 ∧ (q : ℝ) * (z - 1) ≤ 1 := by
    constructor
    · linarith
    · have h := mul_le_mul_of_nonneg_left hzupper hq0.le
      have hcancel : (q : ℝ) * (1 / (q : ℝ)) = 1 := by field_simp
      nlinarith
  have hδ : |δ| ≤ (Fintype.card (Cell m T) : ℝ) * K :=
    layer_margin_error_le_card A C high (k + 1) K hK hdist t i
  have hB : 0 ≤ B := by dsimp [B]; positivity
  have hnum : 0 ≤ z ^ k * (z - 1) * |δ| := by positivity
  have hpowδ : z ^ k * |δ| ≤ B := by
    dsimp [B]
    calc
      z ^ k * |δ| ≤ (2 : ℝ) ^ T * |δ| :=
        mul_le_mul_of_nonneg_right hpow (abs_nonneg _)
      _ ≤ (2 : ℝ) ^ T *
          ((Fintype.card (Cell m T) : ℝ) * K) :=
        mul_le_mul_of_nonneg_left hδ (pow_nonneg (by norm_num) T)
      _ = _ := by ring
  have hqnum : (q : ℝ) * (z ^ k * (z - 1) * |δ|) ≤ B := by
    have hh := mul_le_mul_of_nonneg_left hgap.2
      (mul_nonneg (pow_nonneg (by linarith : 0 ≤ z) k) (abs_nonneg δ))
    nlinarith [hh, hpowδ]
  have habs :
      |residualGradient A (scalarPotential high z) (norm C) t i| =
        (z ^ k * (z - 1) * |δ|) / ((T : ℝ) * S) := by
    rw [scalar_residual_identity hm hT A C hC high k hsA hsC
      hmargin (lt_trans zero_lt_one hz) hCmax t i]
    dsimp [S, δ]
    rw [abs_div, abs_mul, abs_mul,
      abs_of_nonneg (pow_nonneg (by linarith : 0 ≤ z) k),
      abs_of_nonneg hgap.1,
      abs_of_pos hDen]
  rw [habs]
  change z ^ k * (z - 1) * |δ| / ((T : ℝ) * S) ≤ B / (q : ℝ)
  have hdiv : z ^ k * (z - 1) * |δ| / ((T : ℝ) * S) ≤
      z ^ k * (z - 1) * |δ| := by
    apply (div_le_iff₀ hDen).2
    nlinarith [mul_nonneg hnum (sub_nonneg.mpr hDen1)]
  have hmul := mul_le_mul_of_nonneg_right hdiv hq0.le
  apply (le_div_iff₀ hq0).2
  nlinarith [hmul, hqnum]

/-- The full squared residual is `O(q⁻²)` with an explicit fixed-format
coefficient. No graph inequality is used here. -/
theorem scalar_residual_square_le_inv_q_sq {m T q k : ℕ}
    (hm : 0 < m) (hT : 0 < T) (hq : 1 ≤ q) (hk : k ≤ T)
    (A C : RealTensor m T) (hC : ∀ e, 0 ≤ C e)
    (high : Fin m → Bool)
    (hsA : ∀ e, highCount high e ≠ k →
      highCount high e ≠ k + 1 → A e = 0)
    (hsC : ∀ e, highCount high e ≠ k →
      highCount high e ≠ k + 1 → C e = 0)
    (hmargin : ∀ t i, margin A t i = margin C t i)
    (K : ℝ) (hK : 0 ≤ K) (hdist : ∀ e, |A e - C e| ≤ K)
    {z : ℝ} (hz : 1 < z) (hzupper : z ≤ 1 + 1 / (q : ℝ))
    (hCmax : evaluate C (scalarPotential high z) = norm C) :
    residualSquare A (scalarPotential high z) (norm C) ≤
      ((T * m : ℕ) : ℝ) *
        (((2 : ℝ) ^ T * (Fintype.card (Cell m T) : ℝ) * K) /
          (q : ℝ)) ^ 2 := by
  let B : ℝ := (2 : ℝ) ^ T * (Fintype.card (Cell m T) : ℝ) * K /
    (q : ℝ)
  have hB : 0 ≤ B := by
    dsimp [B]
    positivity
  have hsq (t : Fin T) (i : Fin m) :
      (residualGradient A (scalarPotential high z) (norm C) t i) ^ 2 ≤
        B ^ 2 := by
    have hh := scalar_residual_abs_le_inv_q hm hT hq hk A C hC high
      hsA hsC hmargin K hK hdist hz hzupper hCmax t i
    change |residualGradient A (scalarPotential high z) (norm C) t i| ≤ B at hh
    have habs := abs_nonneg (residualGradient A
      (scalarPotential high z) (norm C) t i)
    rw [← sq_abs (residualGradient A (scalarPotential high z) (norm C) t i)]
    nlinarith
  unfold residualSquare
  calc
    (∑ t, ∑ i,
      (residualGradient A (scalarPotential high z) (norm C) t i) ^ 2) ≤
        ∑ _t : Fin T, ∑ _i : Fin m, B ^ 2 := by
          apply Finset.sum_le_sum
          intro t _
          exact Finset.sum_le_sum (fun i _ => hsq t i)
    _ = ((T * m : ℕ) : ℝ) * B ^ 2 := by
      simp [nsmul_eq_mul]
      ring
    _ = _ := rfl

private theorem row_high_count_constant_rn {m T : ℕ}
    (high : Fin m → Bool) (e : Cell m T) :
    rowHighCount (fun _ => high) e = highCount high e := by
  simp only [rowHighCount, highCount]
  exact (Finset.card_filter
    (fun t : Fin T => high (e t) = true) Finset.univ).symm

private theorem row_layer_mass_constant_rn {m T : ℕ}
    (A : RealTensor m T) (high : Fin m → Bool) (j : ℕ) :
    rowLayerMass A (fun _ => high) j = layerMass A high j := by
  simp only [rowLayerMass, layerMass, row_high_count_constant_rn]
  rw [Finset.sum_filter]

/-- Same coordinate margins and adjacent-layer support force the two layer
masses to coincide separately. This uses total mass and high incidence,
not a guessed optimizer symmetry. -/
theorem two_layer_masses_eq_of_margins {m T : ℕ} (hT : 0 < T)
    (A C : RealTensor m T) (high : Fin m → Bool) (k : ℕ)
    (hsA : ∀ e, highCount high e ≠ k →
      highCount high e ≠ k + 1 → A e = 0)
    (hsC : ∀ e, highCount high e ≠ k →
      highCount high e ≠ k + 1 → C e = 0)
    (hmargin : ∀ t i, margin A t i = margin C t i) :
    layerMass A high k = layerMass C high k ∧
      layerMass A high (k + 1) = layerMass C high (k + 1) := by
  have hrowA : ∀ e, rowHighCount (fun _ : Fin T => high) e ≠ k →
      rowHighCount (fun _ : Fin T => high) e ≠ k + 1 → A e = 0 := by
    intro e hk hk1
    exact hsA e (by simpa only [row_high_count_constant_rn] using hk)
      (by simpa only [row_high_count_constant_rn] using hk1)
  have hrowC : ∀ e, rowHighCount (fun _ : Fin T => high) e ≠ k →
      rowHighCount (fun _ : Fin T => high) e ≠ k + 1 → C e = 0 := by
    intro e hk hk1
    exact hsC e (by simpa only [row_high_count_constant_rn] using hk)
      (by simpa only [row_high_count_constant_rn] using hk1)
  have htotalA : mass A =
      layerMass A high k + layerMass A high (k + 1) := by
    simpa only [row_layer_mass_constant_rn] using
      row_two_layer_mass A (fun _ => high) k hrowA
  have htotalC : mass C =
      layerMass C high k + layerMass C high (k + 1) := by
    simpa only [row_layer_mass_constant_rn] using
      row_two_layer_mass C (fun _ => high) k hrowC
  let t₀ : Fin T := ⟨0, hT⟩
  have htotal : mass A = mass C := by
    rw [← sum_margins A t₀, ← sum_margins C t₀]
    exact Finset.sum_congr rfl (fun i _ => hmargin t₀ i)
  have hmass : layerMass A high k + layerMass A high (k + 1) =
      layerMass C high k + layerMass C high (k + 1) := by
    rw [← htotalA, ← htotalC]
    exact htotal
  have hmomentA : (∑ e, A e * (highCount high e : ℝ)) =
      (k : ℝ) * layerMass A high k +
        ((k : ℝ) + 1) * layerMass A high (k + 1) := by
    simpa only [row_high_count_constant_rn, row_layer_mass_constant_rn,
      Nat.cast_add, Nat.cast_one] using
      row_two_layer_moment A (fun _ => high) k hrowA
  have hmomentC : (∑ e, C e * (highCount high e : ℝ)) =
      (k : ℝ) * layerMass C high k +
        ((k : ℝ) + 1) * layerMass C high (k + 1) := by
    simpa only [row_high_count_constant_rn, row_layer_mass_constant_rn,
      Nat.cast_add, Nat.cast_one] using
      row_two_layer_moment C (fun _ => high) k hrowC
  have hmoment : (∑ e, A e * (highCount high e : ℝ)) =
      ∑ e, C e * (highCount high e : ℝ) := by
    simp_rw [← row_high_count_constant_rn high]
    rw [row_high_moment hT A (fun _ => high),
      row_high_moment hT C (fun _ => high)]
    apply Finset.sum_congr rfl
    intro t _
    apply Finset.sum_congr rfl
    intro i _
    by_cases hi : high i = true <;> simp [hi, hmargin t i]
  have hinc : (k : ℝ) * layerMass A high k +
      ((k : ℝ) + 1) * layerMass A high (k + 1) =
      (k : ℝ) * layerMass C high k +
        ((k : ℝ) + 1) * layerMass C high (k + 1) := by
    rw [← hmomentA, ← hmomentC]
    exact hmoment
  constructor
  · linear_combination ((k : ℝ) + 1) * hmass - hinc
  · linear_combination hinc - (k : ℝ) * hmass

theorem scalar_evaluate_two_layer {m T : ℕ}
    (hm : 0 < m) (hT : 0 < T)
    (X : RealTensor m T) (high : Fin m → Bool) (k : ℕ)
    (hsX : ∀ e, highCount high e ≠ k →
      highCount high e ≠ k + 1 → X e = 0)
    {z : ℝ} (hz : 0 < z) :
    evaluate X (scalarPotential high z) =
      (layerMass X high k * z ^ k +
        layerMass X high (k + 1) * z ^ (k + 1)) /
          scalarDenominator (T := T) high z := by
  unfold evaluate
  simp_rw [scalar_product hm hT high hz]
  simp only [← mul_div_assoc, ← Finset.sum_div]
  rw [two_layer_scalar_numerator X high k hsX z]

/-- The scalar GH test has exactly the same value on any two central
tensors with the same one-index margins. -/
theorem scalar_evaluate_eq_of_margins {m T : ℕ}
    (hm : 0 < m) (hT : 0 < T)
    (A C : RealTensor m T) (high : Fin m → Bool) (k : ℕ)
    (hsA : ∀ e, highCount high e ≠ k →
      highCount high e ≠ k + 1 → A e = 0)
    (hsC : ∀ e, highCount high e ≠ k →
      highCount high e ≠ k + 1 → C e = 0)
    (hmargin : ∀ t i, margin A t i = margin C t i)
    {z : ℝ} (hz : 0 < z) :
    evaluate A (scalarPotential high z) =
      evaluate C (scalarPotential high z) := by
  obtain ⟨ha, hb⟩ :=
    two_layer_masses_eq_of_margins hT A C high k hsA hsC hmargin
  rw [scalar_evaluate_two_layer hm hT A high k hsA hz,
    scalar_evaluate_two_layer hm hT C high k hsC hz, ha, hb]

/-- The exact constant-layer GH optimizer attains its genuine norm at the
positive scalar root. This is derived from its masses and the already
certified real minimum; it is not an assumption on the integer tensor. -/
theorem finite_gh_constant_scalar_maximizer {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hq : 1 ≤ q)
    (hr : 0 < r) (hrm : r < m)
    (high : Fin m → Bool) (hh : highSize high = r)
    (C : RealTensor m T)
    (hCeq : C = constantTwoLayer high (finiteGHK m T r q)
      (finiteGHA m T r q : ℝ) (finiteGHB m T r q : ℝ))
    (hCmin : norm C = relaxedMinimum m T q r)
    {z : ℝ} (hz : 1 < z)
    (hvalue : relaxedMinimum m T q r = finiteGHScalar m T r q z) :
    evaluate C (scalarPotential high z) = norm C := by
  have hm0 : 0 < m := by omega
  have hT0 : 0 < T := by omega
  have hk : finiteGHK m T r q < T :=
    finite_gh_k_lt hT0 hm0 hrm (by omega : 0 < q)
  have hlow : lowSize high = m - r := by
    have hs := low_high_sizes high
    rw [hh] at hs
    omega
  have hl : 0 < lowSize high := by rw [hlow]; omega
  have hhpos : 0 < highSize high := by rw [hh]; exact hr
  obtain ⟨_, hs, hma, hmb, _, _, _, _⟩ :=
    constant_two_layer_data high hT0 hl hhpos (finiteGHK m T r q) hk
      (finiteGHA m T r q : ℝ) (finiteGHB m T r q : ℝ)
      (Nat.cast_nonneg _) (Nat.cast_nonneg _)
  change (∀ e, highCount high e ≠ finiteGHK m T r q →
      highCount high e ≠ finiteGHK m T r q + 1 →
        constantTwoLayer high (finiteGHK m T r q)
          (finiteGHA m T r q : ℝ) (finiteGHB m T r q : ℝ) e = 0) at hs
  have hsC : ∀ e, highCount high e ≠ finiteGHK m T r q →
      highCount high e ≠ finiteGHK m T r q + 1 → C e = 0 := by
    rw [hCeq]
    exact hs
  have hmaC : layerMass C high (finiteGHK m T r q) =
      (finiteGHA m T r q : ℝ) := by rw [hCeq]; exact hma
  have hmbC : layerMass C high (finiteGHK m T r q + 1) =
      (finiteGHB m T r q : ℝ) := by rw [hCeq]; exact hmb
  rw [scalar_evaluate_two_layer hm0 hT0 C high (finiteGHK m T r q)
    hsC (lt_trans zero_lt_one hz), hmaC, hmbC,
    scalar_denominator_counts, hh, hlow]
  change finiteGHScalar m T r q z = norm C
  exact hvalue.symm.trans hCmin.symm

/-- The genuine tensor norm is within a squared-residual correction of the
GH reference. The graph inequality is explicit and still unproved here. -/
theorem scalar_norm_le_reference_add_residual_bound {m T q k : ℕ}
    (hm : 0 < m) (hT : 0 < T) (hq : 1 ≤ q) (hk : k ≤ T)
    (A C : RealTensor m T) (hA : ∀ e, 0 ≤ A e)
    (hC : ∀ e, 0 ≤ C e) (high : Fin m → Bool)
    (hsA : ∀ e, highCount high e ≠ k →
      highCount high e ≠ k + 1 → A e = 0)
    (hsC : ∀ e, highCount high e ≠ k →
      highCount high e ≠ k + 1 → C e = 0)
    (hmargin : ∀ t i, margin A t i = margin C t i)
    (K : ℝ) (hK : 0 ≤ K) (hdist : ∀ e, |A e - C e| ≤ K)
    {z : ℝ} (hz : 1 < z) (hzupper : z ≤ 1 + 1 / (q : ℝ))
    (hCmax : evaluate C (scalarPotential high z) = norm C)
    {B gamma : ℝ} (hBpos : 0 < B) (hgamma : 0 < gamma)
    (hB : ∀ x ∈ unitDomain m T, ∀ t i,
      (dividePotential x (scalarPotential high z) t i)^T ≤ B)
    (hgraph : ∀ x ∈ unitDomain m T,
      (8 * B * (T : ℝ)^2) * gamma *
        squaredDisplacement x (scalarPotential high z) ≤
          weightedPowerPairEnergy A (scalarPotential high z) x) :
    norm A ≤ norm C +
      (((T * m : ℕ) : ℝ) *
        (((2 : ℝ)^T * (Fintype.card (Cell m T) : ℝ) * K) /
          (q : ℝ))^2) / (4 * gamma) := by
  have hy : ∀ (t : Fin T) (i : Fin m),
      0 < scalarPotential high z t i := by
    intro t i
    exact div_pos (by split_ifs <;> positivity)
      (scalar_root_pos (T := T) hm high (lt_trans zero_lt_one hz))
  have hyunit := scalar_potential_mem hm hT high (lt_trans zero_lt_one hz)
  have heval := scalar_evaluate_eq_of_margins hm hT A C high k hsA hsC
    hmargin (lt_trans zero_lt_one hz)
  have hres := scalar_residual_square_le_inv_q_sq hm hT hq hk A C hC high
    hsA hsC hmargin K hK hdist hz hzupper hCmax
  have hnorm := norm_le_reference_add_residual_square hm hT hA
    (scalarPotential high z) hy hyunit (norm C) hBpos hgamma hB hgraph
  calc
    norm A ≤ evaluate A (scalarPotential high z) +
        residualSquare A (scalarPotential high z) (norm C) /
          (4 * gamma) := hnorm
    _ = norm C + residualSquare A (scalarPotential high z) (norm C) /
          (4 * gamma) := by rw [heval, hCmax]
    _ ≤ norm C +
        (((T * m : ℕ) : ℝ) *
          (((2 : ℝ)^T * (Fintype.card (Cell m T) : ℝ) * K) /
            (q : ℝ))^2) / (4 * gamma) := by
      gcongr

/-- Conditional inverse-cube bound for the true independent-mode norm.
The entire graph/Poincaré estimate is kept as an explicit premise. -/
theorem scalar_norm_le_reference_add_inv_cube {m T q k : ℕ}
    (hm : 0 < m) (hT : 0 < T) (hq : 1 ≤ q) (hk : k ≤ T)
    (A C : RealTensor m T) (hA : ∀ e, 0 ≤ A e)
    (hC : ∀ e, 0 ≤ C e) (high : Fin m → Bool)
    (hsA : ∀ e, highCount high e ≠ k →
      highCount high e ≠ k + 1 → A e = 0)
    (hsC : ∀ e, highCount high e ≠ k →
      highCount high e ≠ k + 1 → C e = 0)
    (hmargin : ∀ t i, margin A t i = margin C t i)
    (K : ℝ) (hK : 0 ≤ K) (hdist : ∀ e, |A e - C e| ≤ K)
    {z : ℝ} (hz : 1 < z) (hzupper : z ≤ 1 + 1 / (q : ℝ))
    (hCmax : evaluate C (scalarPotential high z) = norm C)
    {B gamma G : ℝ} (hBpos : 0 < B) (hgamma : 0 < gamma)
    (hG : 0 < G) (hgammaLower : (q : ℝ) / G ≤ gamma)
    (hB : ∀ x ∈ unitDomain m T, ∀ t i,
      (dividePotential x (scalarPotential high z) t i)^T ≤ B)
    (hgraph : ∀ x ∈ unitDomain m T,
      (8 * B * (T : ℝ)^2) * gamma *
        squaredDisplacement x (scalarPotential high z) ≤
          weightedPowerPairEnergy A (scalarPotential high z) x) :
    norm A ≤ norm C +
      (((T * m : ℕ) : ℝ) *
        ((2 : ℝ)^T * (Fintype.card (Cell m T) : ℝ) * K)^2 * G) /
          (4 * (q : ℝ)^3) := by
  let P : ℝ := ((T * m : ℕ) : ℝ) *
    ((2 : ℝ)^T * (Fintype.card (Cell m T) : ℝ) * K)^2
  have hP : 0 ≤ P := by dsimp [P]; positivity
  have hq0 : (0 : ℝ) < (q : ℝ) := by exact_mod_cast (by omega : 0 < q)
  have hqG : (q : ℝ) ≤ G * gamma := by
    have hh := (div_le_iff₀ hG).mp hgammaLower
    nlinarith
  have hbase := scalar_norm_le_reference_add_residual_bound hm hT hq hk
    A C hA hC high hsA hsC hmargin K hK hdist hz hzupper hCmax
    hBpos hgamma hB hgraph
  have hrewrite :
      (((T * m : ℕ) : ℝ) *
        (((2 : ℝ)^T * (Fintype.card (Cell m T) : ℝ) * K) /
          (q : ℝ))^2) / (4 * gamma) =
        (P / (q : ℝ)^2) / (4 * gamma) := by
    dsimp [P]
    field_simp
  rw [hrewrite] at hbase
  have hcorrection : (P / (q : ℝ)^2) / (4 * gamma) ≤
      P * G / (4 * (q : ℝ)^3) := by
    apply (div_le_div_iff₀ (by positivity : 0 < 4 * gamma)
      (by positivity : 0 < 4 * (q : ℝ)^3)).2
    calc
      (P / (q : ℝ)^2) * (4 * (q : ℝ)^3) = 4 * P * (q : ℝ) := by
        field_simp
      _ ≤ 4 * P * (G * gamma) := by
        have hh := mul_le_mul_of_nonneg_left hqG hP
        nlinarith
      _ = (P * G) * (4 * gamma) := by ring
  calc
    norm A ≤ norm C + (P / (q : ℝ)^2) / (4 * gamma) := hbase
    _ ≤ norm C + P * G / (4 * (q : ℝ)^3) := by
      exact add_le_add (le_refl _) hcorrection
    _ = _ := rfl

/-- Apply the conditional cubic bound to a balanced natural tensor and the
literal constant-layer GH optimizer. Neither the scalar maximum nor the
real tensor's balanced margins are premises: both follow from the certified
GH masses and minimum. Only the graph inequality remains external. -/
theorem finite_gh_constant_rounding_norm_bound {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hq : 1 ≤ q)
    (hr : 0 < r) (hrm : r < m)
    (high : Fin m → Bool) (hh : highSize high = r)
    (C : RealTensor m T)
    (hCeq : C = constantTwoLayer high (finiteGHK m T r q)
      (finiteGHA m T r q : ℝ) (finiteGHB m T r q : ℝ))
    (hCmin : norm C = relaxedMinimum m T q r)
    (A : IntegerTensor m T)
    (hAmargin : ∀ t i, naturalMargin A t i =
      if high i = true then q + 1 else q)
    (hAsupport : ∀ e, highCount high e ≠ finiteGHK m T r q →
      highCount high e ≠ finiteGHK m T r q + 1 → A e = 0)
    (K : ℝ) (hK : 0 ≤ K)
    (hdist : ∀ e, |(A e : ℝ) - C e| ≤ K)
    {z : ℝ} (hz : 1 < z) (hzupper : z ≤ 1 + 1 / (q : ℝ))
    (hvalue : relaxedMinimum m T q r = finiteGHScalar m T r q z)
    {B gamma G : ℝ} (hBpos : 0 < B) (hgamma : 0 < gamma)
    (hG : 0 < G) (hgammaLower : (q : ℝ) / G ≤ gamma)
    (hB : ∀ x ∈ unitDomain m T, ∀ t i,
      (dividePotential x (scalarPotential high z) t i)^T ≤ B)
    (hgraph : ∀ x ∈ unitDomain m T,
      (8 * B * (T : ℝ)^2) * gamma *
        squaredDisplacement x (scalarPotential high z) ≤
          weightedPowerPairEnergy (integerToReal A)
            (scalarPotential high z) x) :
    norm (integerToReal A) ≤ relaxedMinimum m T q r +
      (((T * m : ℕ) : ℝ) *
        ((2 : ℝ)^T * (Fintype.card (Cell m T) : ℝ) * K)^2 * G) /
          (4 * (q : ℝ)^3) := by
  have hm0 : 0 < m := by omega
  have hT0 : 0 < T := by omega
  have hk : finiteGHK m T r q < T :=
    finite_gh_k_lt hT0 hm0 hrm (by omega : 0 < q)
  have hlow : lowSize high = m - r := by
    have hs := low_high_sizes high
    rw [hh] at hs
    omega
  have hl : 0 < lowSize high := by rw [hlow]; omega
  have hhpos : 0 < highSize high := by rw [hh]; exact hr
  obtain ⟨hC0, hsC0, hma, hmb, hlo0, hlo1, hhi0, hhi1⟩ :=
    constant_two_layer_data high hT0 hl hhpos (finiteGHK m T r q) hk
      (finiteGHA m T r q : ℝ) (finiteGHB m T r q : ℝ)
      (Nat.cast_nonneg _) (Nat.cast_nonneg _)
  have hC : ∀ e, 0 ≤ C e := by rw [hCeq]; exact hC0
  have hsC : ∀ e, highCount high e ≠ finiteGHK m T r q →
      highCount high e ≠ finiteGHK m T r q + 1 → C e = 0 := by
    rw [hCeq]
    exact hsC0
  have hdegrees := finite_gh_total_margin_formulas hm0 hT0
    (by omega : 0 < q) hr hrm
  have hCmargin : ∀ t i, margin C t i =
      if high i = true then (q : ℝ) + 1 else (q : ℝ) := by
    intro t i
    rw [margin_eq_two_layer_margins C high (finiteGHK m T r q) hsC t i]
    by_cases hi : high i = true
    · rw [hCeq, hhi0 t i hi, hhi1 t i hi, hh]
      simpa [hi] using hdegrees.2
    · rw [hCeq, hlo0 t i hi, hlo1 t i hi, hlow]
      simpa [hi, GeneralPopulation.IG.lowSize] using hdegrees.1
  have hmargin : ∀ t i, margin (integerToReal A) t i = margin C t i := by
    intro t i
    rw [integer_to_real_margin, hAmargin t i, hCmargin t i]
    by_cases hi : high i = true <;> simp [hi]
  have hsA : ∀ e, highCount high e ≠ finiteGHK m T r q →
      highCount high e ≠ finiteGHK m T r q + 1 →
        integerToReal A e = 0 := by
    intro e he he1
    simp [integerToReal, hAsupport e he he1]
  have hCmax := finite_gh_constant_scalar_maximizer hm hT hq hr hrm
    high hh C hCeq hCmin hz hvalue
  have hAn : ∀ e, 0 ≤ integerToReal A e := fun _ => Nat.cast_nonneg _
  have h := scalar_norm_le_reference_add_inv_cube hm0 hT0 hq hk.le
    (integerToReal A) C hAn hC high hsA hsC hmargin K hK hdist
    hz hzupper hCmax hBpos hgamma hG hgammaLower hB hgraph
  rwa [hCmin] at h

end DegreeSix.GeneralTensor
