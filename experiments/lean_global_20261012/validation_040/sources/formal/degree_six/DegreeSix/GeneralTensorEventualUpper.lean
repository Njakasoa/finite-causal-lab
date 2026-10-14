import DegreeSix.GeneralTensorGHResidualNormBound
import DegreeSix.GeneralTensorConstantActivity
import DegreeSix.GeneralTensorGHStabilization
import DegreeSix.GeneralTensorGHMatrixException
import DegreeSix.GeneralTensorWeightedLayerPoincare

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

/-- A coarse fixed-format coefficient for the true norm gap. -/
def eventualUpperConstant (m T : ℕ) : ℝ :=
  (((T * m : ℕ) : ℝ) *
    ((2 : ℝ)^T * (Fintype.card (Cell m T) : ℝ) *
      ((Fintype.card (Cell m T)+1 : ℕ) : ℝ))^2 *
      layerGraphDenominator m T) / 4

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

/-- A literal layer-constant GH optimizer and a nearby natural competitor
give a cubic upper bound for the true independent-mode norm. The activity,
graph estimate, ratio bound, and scalar maximizing test are all derived. -/
theorem finite_gh_eventual_constant_upper_regular {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (hregular : T = 2 → 0 < layerRemainder m T r)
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
      relaxedMinimum m T q r ≤ norm (integerToReal A) ∧
      norm (integerToReal A) ≤ relaxedMinimum m T q r +
        eventualUpperConstant m T / (q : ℝ)^3 := by
  have hm0 : 0 < m := by omega
  have hT0 : 0 < T := by omega
  have hq : 1 ≤ q := by
    have hpositive : 0 < 2*m*T := by positivity
    omega
  obtain ⟨high, C, A, hh, hCeq, hCdom, hCmin, hAdom,
      hAmargin, hAsupport, hclose, hlower, hupper⟩ :=
    finite_gh_constant_active_reference hm hT hr hrm hqmass hqcell
  obtain ⟨z, hz, _, hvalue, hzupper, _, _⟩ :=
    finite_gh_quantitative_root hm hT hq hr hrm
  have hqreal : (0 : ℝ) < (q : ℝ) := by exact_mod_cast (by omega : 0 < q)
  have hqone : (1 : ℝ) ≤ (q : ℝ) := by exact_mod_cast hq
  have hinv : 1/(q : ℝ) ≤ 1 :=
    (div_le_iff₀ hqreal).2 (by nlinarith)
  have hz2 : z ≤ 2 := by linarith
  obtain ⟨hBpos, hGpos, hgammapos, hweighted⟩ :=
    finite_gh_weighted_hgraph hm hT hr hrm hregular
      (by omega : 0 < q) high hh (integerToReal A)
      (fun _ => Nat.cast_nonneg _) hlower hupper hz hz2
  have hB : ∀ x ∈ unitDomain m T, ∀ t i,
      (dividePotential x (scalarPotential high z) t i)^T ≤
        layerFormatBound m T := by
    intro x hx t i
    exact (hweighted x hx).1 t i
  have hgraph : ∀ x ∈ unitDomain m T,
      (8 * layerFormatBound m T * (T : ℝ)^2) *
        ((q : ℝ) / layerGraphDenominator m T) *
          squaredDisplacement x (scalarPotential high z) ≤
        weightedPowerPairEnergy (integerToReal A)
          (scalarPotential high z) x := by
    intro x hx
    exact (hweighted x hx).2
  have hnorm := finite_gh_constant_rounding_norm_bound hm hT hq hr hrm
    high hh C hCeq hCmin A hAmargin hAsupport
    (((Fintype.card (Cell m T)+1 : ℕ) : ℝ)) (Nat.cast_nonneg _)
    hclose hz hzupper.le hvalue hBpos hgammapos hGpos
    (le_refl _) hB hgraph
  have hrewrite :
      (((T * m : ℕ) : ℝ) *
        ((2 : ℝ)^T * (Fintype.card (Cell m T) : ℝ) *
          ((Fintype.card (Cell m T)+1 : ℕ) : ℝ))^2 *
          layerGraphDenominator m T) / (4 * (q : ℝ)^3) =
        eventualUpperConstant m T / (q : ℝ)^3 := by
    unfold eventualUpperConstant
    ring
  rw [hrewrite] at hnorm
  exact ⟨high, C, A, hh, hCeq, hCdom, hCmin, hAdom,
    hAmargin, hAsupport, hclose,
    relaxed_minimum_le hm0 hT0 (cast_integer_mem_relaxed hAdom), hnorm⟩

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

/-- For every fixed nontrivial format, the genuine integer minimum lies at
most a fixed multiple of `q⁻³` above the real relaxed GH minimum. The
two-mode equal-split exception has zero gap by exact matrix realization. -/
theorem finite_gh_eventual_integer_upper {m T r : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m) :
    ∃ C : ℝ, 0 ≤ C ∧ ∃ Q : ℕ, 1 ≤ Q ∧
      ∀ q : ℕ, Q ≤ q →
        integerMinimum m T q r - relaxedMinimum m T q r ≤
          C / (q : ℝ)^3 := by
  let C : ℝ := eventualUpperConstant m T
  let Q : ℕ := eventualUpperThreshold m T
  have hC : 0 ≤ C := by
    dsimp [C, eventualUpperConstant]
    have hG := layer_graph_denominator_pos
      (show 0 < m by omega) (show 0 < T by omega)
    positivity
  have hQ : 1 ≤ Q := by
    have hpositive : 0 < 2*m*T := by positivity
    exact le_trans (by omega : 1 ≤ 2*m*T)
      (le_max_left _ _)
  refine ⟨C, hC, Q, hQ, ?_⟩
  intro q hq
  have hqmass : 2*m*T ≤ q := eventual_upper_threshold_mass hq
  have hqcell : 4*Fintype.card (Cell m T)*
      (Fintype.card (Cell m T)+1) ≤ q :=
    eventual_upper_threshold_cell hq
  have hqone : 1 ≤ q := hQ.trans hq
  by_cases hregular : T = 2 → 0 < layerRemainder m T r
  · obtain ⟨high, Cref, A, _, _, _, _, hAdom, _, _, _, _, hnorm⟩ :=
      finite_gh_eventual_constant_upper_regular hm hT hr hrm
        hregular hqmass hqcell
    have hmin := integer_minimum_le (by omega : 0 < m) hAdom
    dsimp [C]
    linarith
  · have hT2 : T = 2 := by
      by_contra hTne
      apply hregular
      intro heq
      exact False.elim (hTne heq)
    have hrem : layerRemainder m T r = 0 := by
      by_contra hremne
      apply hregular
      intro _
      omega
    subst T
    have heq := two_mode_zero_remainder_integer_minimum_eq hm hr hrm
      hqone hrem
    rw [heq, sub_self]
    exact div_nonneg hC (pow_nonneg (Nat.cast_nonneg _) _)

end DegreeSix.GeneralTensor
