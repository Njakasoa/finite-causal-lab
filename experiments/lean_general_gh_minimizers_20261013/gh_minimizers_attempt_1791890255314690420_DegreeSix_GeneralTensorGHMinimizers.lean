import DegreeSix.GeneralTensorRowLayerCertificate
import DegreeSix.GeneralTensorPositiveStationarity

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators

/-- Every cell in layer `j` contributes exactly `j` high incidences. -/
theorem row_layer_high_incidence {m T : ℕ} (hT : 0 < T)
    (A : RealTensor m T) (high : Fin T → Fin m → Bool) (j : ℕ) :
    (∑ t, ∑ i, if high t i = true then rowLayerMargin A high j t i else 0) =
      (j : ℝ) * rowLayerMass A high j := by
  let B : RealTensor m T := fun e => if rowHighCount high e = j then A e else 0
  have hmargin (t : Fin T) (i : Fin m) :
      margin B t i = rowLayerMargin A high j t i := by
    unfold margin rowLayerMargin
    apply Finset.sum_congr rfl
    intro e _
    by_cases hj : rowHighCount high e = j <;>
      by_cases hi : e t = i <;> simp [B, hj, hi]
  have hmoment : (∑ e, B e * (rowHighCount high e : ℝ)) =
      (j : ℝ) * rowLayerMass A high j := by
    calc
      _ = ∑ e, (if rowHighCount high e = j then A e else 0) * (j : ℝ) := by
        apply Finset.sum_congr rfl
        intro e _
        by_cases hj : rowHighCount high e = j <;> simp [B, hj]
      _ = _ := by
        rw [← Finset.sum_mul]
        unfold rowLayerMass
        ring
  rw [← hmoment]
  simpa only [hmargin] using (row_high_moment hT B high).symm

/-- Sum of the layer incidences in every state of a fixed mode. -/
theorem row_layer_margin_sum {m T : ℕ} (A : RealTensor m T)
    (high : Fin T → Fin m → Bool) (j : ℕ) (t : Fin T) :
    (∑ i, rowLayerMargin A high j t i) = rowLayerMass A high j := by
  let B : RealTensor m T := fun e => if rowHighCount high e = j then A e else 0
  have hmargin (i : Fin m) : margin B t i = rowLayerMargin A high j t i := by
    unfold margin rowLayerMargin
    apply Finset.sum_congr rfl
    intro e _
    by_cases hj : rowHighCount high e = j <;>
      by_cases hi : e t = i <;> simp [B, hj, hi]
  simpa only [hmargin, mass, rowLayerMass, B] using sum_margins B t

/-- Every cell in layer `j` contributes `T-j` low incidences. -/
theorem row_layer_low_incidence {m T : ℕ} (hT : 0 < T)
    (A : RealTensor m T) (high : Fin T → Fin m → Bool) (j : ℕ) :
    (∑ t, ∑ i, if high t i = true then 0 else rowLayerMargin A high j t i) =
      ((T : ℝ) - (j : ℝ)) * rowLayerMass A high j := by
  have htotal : (∑ t, ∑ i, rowLayerMargin A high j t i) =
      (T : ℝ) * rowLayerMass A high j := by
    simp_rw [row_layer_margin_sum A high j]
    simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
  have hhigh := row_layer_high_incidence hT A high j
  have hsplit (t : Fin T) :
      (∑ i, rowLayerMargin A high j t i) =
      (∑ i, if high t i = true then rowLayerMargin A high j t i else 0) +
      (∑ i, if high t i = true then 0 else rowLayerMargin A high j t i) := by
    rw [← Finset.sum_add_distrib]
    apply Finset.sum_congr rfl
    intro i _
    by_cases hi : high t i = true <;> simp [hi]
  simp_rw [hsplit, Finset.sum_add_distrib] at htotal
  linarith

end DegreeSix.GeneralTensor
