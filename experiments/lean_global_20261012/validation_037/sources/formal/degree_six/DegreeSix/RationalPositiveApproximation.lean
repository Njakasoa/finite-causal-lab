import DegreeSix.RationalCouplingData
import Mathlib.Topology.Algebra.Polynomial
import Mathlib.Topology.Order.IsLUB
import Mathlib.Topology.Instances.Rat

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Coupling
open scoped BigOperators Topology
open Filter Set

/-- Continuity is local to the isolating interval; a zero denominator is not
    silently excluded from a global statement about the inverse pencil. -/
theorem pencil_energy_continuous_at {θ : ℝ} (hθ : θ ∈ Ioo lower upper) :
    ContinuousAt pencilEnergy θ := by
  have hden : denPoly.aeval θ ≠ 0 := ne_of_gt (den_positive hθ)
  have hf := numPoly.continuousAt_aeval.div denPoly.continuousAt_aeval hden
  apply hf.congr_of_eventuallyEq
  filter_upwards [denPoly.continuousAt_aeval.eventually_ne hden] with t ht
  exact pencil_energy_eq t ht

/-- Rational parameters remain in the full isolating interval and converge
    to the specified real parameter. No polynomial-root hypothesis is needed. -/
theorem rational_parameter_sequence {θ : ℝ} (hθ : θ ∈ Ioo lower upper) :
    ∃ t : ℕ → ℚ, (∀ n, (t n : ℝ) ∈ Ioo lower upper) ∧
      Tendsto (fun n => (t n : ℝ)) atTop (𝓝 θ) := by
  have hm : Monotone (fun x : ℚ => (x : ℝ)) := by
    intro x y h
    change (x : ℝ) ≤ (y : ℝ)
    exact_mod_cast h
  obtain ⟨t,_,ht,hl⟩ := Rat.denseRange_cast.exists_seq_strictAnti_tendsto_of_lt hm hθ.2
  exact ⟨t,fun n => ⟨hθ.1.trans (ht n).1,(ht n).2⟩,hl⟩

/-- Positive rational regularization coefficients tend to zero, with all
    coefficients strictly below one. -/
theorem rational_regularization_sequence :
    ∃ a : ℕ → ℚ, (∀ n, 0 < (a n : ℝ) ∧ (a n : ℝ) < 1) ∧
      Tendsto (fun n => (a n : ℝ)) atTop (𝓝 (0 : ℝ)) := by
  have hm : Monotone (fun x : ℚ => (x : ℝ)) := by
    intro x y h
    change (x : ℝ) ≤ (y : ℝ)
    exact_mod_cast h
  obtain ⟨a,_,ha,hl⟩ := Rat.denseRange_cast.exists_seq_strictAnti_tendsto_of_lt hm
    (show (0 : ℝ) < 1 by norm_num)
  exact ⟨a,ha,hl⟩

/-- Arbitrarily accurate upper certificates with rational, strictly positive
    allowed cells. Feasibility and the finite energy bound are conclusions.
    The real parameter can be any point of the isolating interval. -/
theorem positive_rational_candidate_approximation {θ : ℝ}
    (hθ : θ ∈ Ioo lower upper) {ε : ℝ} (hε : 0 < ε) :
    ∃ C : Weights, ∃ R : ℝ, Feasible C ∧ RationalWeights C ∧
      (∀ l i j k, allowed l i j k → 0 < C l i j k) ∧
      EnergyBound C charge R ∧ R < pencilEnergy θ+ε := by
  obtain ⟨t,ht,htlim⟩ := rational_parameter_sequence hθ
  obtain ⟨a,ha,halim⟩ := rational_regularization_sequence
  have hlim : Tendsto (fun n => pencilEnergy (t n : ℝ)/(1-(a n : ℝ))) atTop
      (𝓝 (pencilEnergy θ)) := by
    have hE : Tendsto (fun n => pencilEnergy (t n : ℝ)) atTop (𝓝 (pencilEnergy θ)) :=
      (pencil_energy_continuous_at hθ).tendsto.comp htlim
    have hA : Tendsto (fun n => 1-(a n : ℝ)) atTop (𝓝 ((1 : ℝ)-0)) :=
      tendsto_const_nhds.sub halim
    convert hE.div hA (by norm_num : (1 : ℝ)-0 ≠ 0) using 1
    simp
  obtain ⟨n,hn⟩ := ((tendsto_order.mp hlim).2 (pencilEnergy θ+ε) (by linarith)).exists
  obtain ⟨hc,hp,he⟩ := candidate_regularization (ht n) (ha n).1 (ha n).2
  exact ⟨mixWeights (a n : ℝ) (candidate (t n : ℝ)) uniformCoupling,
    pencilEnergy (t n : ℝ)/(1-(a n : ℝ)),hc,
    regularized_candidate_rational (t n) (a n),hp,
    (bound_iff_energy_le _ _ _).mpr he,hn⟩

end DegreeSix.Coupling
