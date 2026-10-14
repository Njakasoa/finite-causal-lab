import DegreeSix.GeneralTensorGHResidualNormBound
import DegreeSix.GeneralTensorConstantActivity
import DegreeSix.GeneralTensorGHStabilization
import DegreeSix.GeneralTensorGHMatrixException

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor

open DegreeSix.GeneralPopulation.IG

/-- A single format-dependent threshold for stable GH masses and active
rounding on the dominant layers. -/
def eventualUpperThreshold (m T : ℕ) : ℕ :=
  max (2*m*T) (4*Fintype.card (Cell m T)*
    (Fintype.card (Cell m T)+1))

theorem eventual_upper_threshold_mass {m T q : ℕ}
    (hq : eventualUpperThreshold m T ≤ q) : 2*m*T ≤ q := by
  exact (le_max_left _ _).trans hq

theorem eventual_upper_threshold_cell {m T q : ℕ}
    (hq : eventualUpperThreshold m T ≤ q) :
    4*Fintype.card (Cell m T)*(Fintype.card (Cell m T)+1) ≤ q := by
  exact (le_max_right _ _).trans hq

/-- The same constant GH reference and its natural rounding are active on
every dominant cell once the format-dependent threshold is passed. -/
theorem finite_gh_constant_active_reference {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (hqmass : 2*m*T ≤ q)
    (hqcell : 4*Fintype.card (Cell m T)*
      (Fintype.card (Cell m T)+1) ≤ q) :
    ∃ (high : Fin m → Bool) (C : RealTensor m T)
      (A : IntegerTensor m T),
      highSize high = r ∧
      C = constantTwoLayer high (finiteGHK m T r q)
        (finiteGHA m T r q : ℝ) (finiteGHB m T r q : ℝ) ∧
      C ∈ relaxedDomain m T q r ∧
      norm C = relaxedMinimum m T q r ∧
      A ∈ integerDomain m T q r ∧
      (∀ t i, naturalMargin A t i =
        if high i = true then q + 1 else q) ∧
      (∀ e, highCount high e ≠ finiteGHK m T r q →
        highCount high e ≠ finiteGHK m T r q + 1 → A e = 0) ∧
      (∀ e, |(A e : ℝ) - C e| ≤
        ((Fintype.card (Cell m T) + 1 : ℕ) : ℝ)) ∧
      (∀ e, highCount high e = layerIndex m T r →
        (q : ℝ)/(4*(Fintype.card (Cell m T) : ℝ)) ≤ (A e : ℝ)) ∧
      (0 < layerRemainder m T r → ∀ e,
        highCount high e = layerIndex m T r + 1 →
        (q : ℝ)/(4*(Fintype.card (Cell m T) : ℝ)) ≤ (A e : ℝ)) := by
  have hq : 1 ≤ q := by
    have hpositive : 0 < 2*m*T := by positivity
    omega
  obtain ⟨high, C, A, hh, hCeq, hCdom, hCmin, hAdom,
      hAmargin, hAsupport, hclose⟩ :=
    finite_gh_constant_integer_reference hm hT hq hr hrm
  have hindex := finite_gh_index_stabilizes hm hT hr hrm hqmass
  have haNat := finite_gh_lower_mass_ge_half_q hm hT hr hrm hqmass
  have hbNat (hrem : 0 < layerRemainder m T r) :
      q ≤ 2*finiteGHB m T r q := by
    have h := finite_gh_upper_mass_ge_q hm hT hr hrm hqmass hrem
    omega
  have hqreal : 0 ≤ (q : ℝ) := Nat.cast_nonneg _
  have hlarge : 4*(Fintype.card (Cell m T) : ℝ)*
      ((Fintype.card (Cell m T)+1 : ℕ) : ℝ) ≤ (q : ℝ) := by
    exact_mod_cast hqcell
  have haReal : (q : ℝ) ≤ 2*(finiteGHA m T r q : ℝ) := by
    exact_mod_cast haNat
  have hlower : ∀ e, highCount high e=layerIndex m T r →
      (q : ℝ)/(4*(Fintype.card (Cell m T) : ℝ)) ≤ (A e : ℝ) := by
    intro e he
    have h := constant_reference_lower_activity high
      (finiteGHK m T r q) (finiteGHA m T r q : ℝ)
      (finiteGHB m T r q : ℝ) (q : ℝ)
      ((Fintype.card (Cell m T)+1 : ℕ) : ℝ) A hqreal haReal
      hlarge (by simpa only [← hCeq] using hclose)
    exact h e (by rw [hindex]; exact he)
  have hupper : 0 < layerRemainder m T r → ∀ e,
      highCount high e=layerIndex m T r+1 →
      (q : ℝ)/(4*(Fintype.card (Cell m T) : ℝ)) ≤ (A e : ℝ) := by
    intro hrem e he
    have hbReal : (q : ℝ) ≤ 2*(finiteGHB m T r q : ℝ) := by
      exact_mod_cast hbNat hrem
    have h := constant_reference_upper_activity high
      (finiteGHK m T r q) (finiteGHA m T r q : ℝ)
      (finiteGHB m T r q : ℝ) (q : ℝ)
      ((Fintype.card (Cell m T)+1 : ℕ) : ℝ) A hqreal hbReal
      hlarge (by simpa only [← hCeq] using hclose)
    exact h e (by rw [hindex]; exact he)
  exact ⟨high, C, A, hh, hCeq, hCdom, hCmin, hAdom,
    hAmargin, hAsupport, hclose, hlower, hupper⟩

/-- The only excluded two-mode regularity case is the equally split
matrix format; its integer and relaxed minima agree exactly. -/
theorem two_mode_zero_remainder_integer_minimum_eq {m r q : ℕ}
    (hm : 2 ≤ m) (hr : 0 < r) (hrm : r < m) (hq : 1 ≤ q)
    (hrem : layerRemainder m 2 r = 0) :
    integerMinimum m 2 q r = relaxedMinimum m 2 q r := by
  have hklt : layerIndex m 2 r < 2 :=
    layer_index_lt (by omega : 0 < m) (by norm_num) hrm
  have hdiv := layer_division m 2 r
  have hk : layerIndex m 2 r = 1 := by
    have hcases : layerIndex m 2 r = 0 ∨ layerIndex m 2 r = 1 := by omega
    rcases hcases with hzero | hone
    · rw [hzero, hrem] at hdiv
      simp at hdiv
      omega
    · exact hone
  have heq : m = 2*r := by
    rw [hrem, hk] at hdiv
    omega
  subst m
  exact finite_gh_matrix_integer_minimum_eq hr hq

end DegreeSix.GeneralTensor
