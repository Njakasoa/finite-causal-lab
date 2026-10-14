import DegreeSix.ArithmeticFieldObstruction
import DegreeSix.IntegerMinimumLimit

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped Topology
open DegreeSix.Coupling Filter

theorem actual_gap_constant_irrational {θ : ℝ} (hθ : thetaPoly.aeval θ=0) :
    Irrational (gamma*pencilEnergy θ) := by
  exact Arithmetic.pencil_constant_irrational hθ

/-- Every fixed rational number is uniformly separated from all sufficiently
    late normalized true minimum gaps in the entire congruence class.
    The separation depends on that rational number; no denominator-uniform
    height estimate or obstruction to rational coupling coordinates is claimed. -/
theorem actual_gap_eventually_separated_from_rational {θ : ℝ}
    (hθ : θ ∈ Set.Ioo lower upper) (hf : thetaPoly.aeval θ=0) (a : ℚ) :
    ∃ ε : ℝ, 0<ε ∧ ∃ Q : ℕ, ∀ q : ℕ, Q≤q → q%45=7 →
      ε < |(q : ℝ)^3*(integerMinimum q-relaxedMinimum q)-(a : ℝ)| := by
  let C : ℝ := gamma*pencilEnergy θ
  have hne : C ≠ (a : ℝ) := (actual_gap_constant_irrational hf).ne_rat a
  have hd : 0 < |C-(a : ℝ)| := abs_pos.mpr (sub_ne_zero.mpr hne)
  obtain ⟨Q,hQ⟩ := d6_integer_minimum_gap_global_convergence hθ hf
    (|C-(a : ℝ)|/2) (by positivity)
  refine ⟨|C-(a : ℝ)|/2,by positivity,Q,?_⟩
  intro q hq hm
  have h := hQ q hq hm
  have ht := abs_sub_le C ((q : ℝ)^3*(integerMinimum q-relaxedMinimum q)) (a : ℝ)
  rw [abs_sub_comm C ((q : ℝ)^3*(integerMinimum q-relaxedMinimum q))] at ht
  change |(q : ℝ)^3*(integerMinimum q-relaxedMinimum q)-C| < |C-(a : ℝ)|/2 at h
  linarith

theorem actual_gap_eventually_ne_rational {θ : ℝ}
    (hθ : θ ∈ Set.Ioo lower upper) (hf : thetaPoly.aeval θ=0) (a : ℚ) :
    ∃ Q : ℕ, ∀ q : ℕ, Q≤q → q%45=7 →
      (q : ℝ)^3*(integerMinimum q-relaxedMinimum q) ≠ (a : ℝ) := by
  obtain ⟨ε,hε,Q,hQ⟩ := actual_gap_eventually_separated_from_rational hθ hf a
  refine ⟨Q,?_⟩
  intro q hq hm he
  have h := hQ q hq hm
  rw [he,sub_self,abs_zero] at h
  linarith

/-- No divergent natural sequence eventually in the D6 class can have a
    rational limit for its normalized true minimum gaps. -/
theorem actual_gap_sequence_no_rational_limit {θ : ℝ}
    (hθ : θ ∈ Set.Ioo lower upper) (hf : thetaPoly.aeval θ=0)
    (q : ℕ → ℕ) (hq : Tendsto q atTop atTop)
    (hmod : ∀ᶠ n in atTop, q n%45=7) (a : ℚ) :
    ¬Tendsto (fun n => (q n : ℝ)^3*(integerMinimum (q n)-relaxedMinimum (q n)))
      atTop (𝓝 (a : ℝ)) := by
  intro ha
  have he := tendsto_nhds_unique (integer_minimum_gap_sequence_limit hθ hf q hq hmod) ha
  exact (actual_gap_constant_irrational hf).ne_rat a he

/-- The irrationality is attached to the actual minimum-gap limit at an
    existing isolated physical root. It concerns a genuine infinite class. -/
theorem physical_actual_gap_irrational_limit :
    ∃ C : ℝ, Irrational C ∧ (minpoly ℚ C).natDegree=6 ∧
      Tendsto (fun q : ℕ => (q : ℝ)^3*(integerMinimum q-relaxedMinimum q))
        (residueFilter 45 7) (𝓝 C) := by
  obtain ⟨θ,hθ,hf,hd,hl,_⟩ := d6_actual_minimum_degree_six_limit
  exact ⟨gamma*pencilEnergy θ,actual_gap_constant_irrational hf,hd,hl⟩

end DegreeSix.Tensor
