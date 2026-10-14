import DegreeSix.IntegerGapGlobalUpper
import DegreeSix.IntegerGapGlobalLower

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped Topology
open DegreeSix.Coupling Filter

/-- The epsilon statement concerns the actual minima, simultaneously for
    every sufficiently large natural q in the entire congruence class. -/
theorem d6_integer_minimum_gap_global_convergence {θ : ℝ}
    (hθ : θ ∈ Set.Ioo lower upper) (hf : thetaPoly.aeval θ=0)
    (ε : ℝ) (hε : 0 < ε) :
    ∃ Q : ℕ, ∀ q : ℕ, Q ≤ q → q%45=7 →
      |(q : ℝ)^3*(integerMinimum q-relaxedMinimum q)-gamma*pencilEnergy θ| < ε := by
  obtain ⟨L,hL⟩ := d6_integer_minimum_gap_global_lower hθ hf ε hε
  obtain ⟨U,hU⟩ := d6_integer_minimum_gap_global_upper hθ ε hε
  refine ⟨max L U,?_⟩
  intro q hq hm
  have hl := hL q ((le_max_left L U).trans hq) hm
  have hu := hU q ((le_max_right L U).trans hq) hm
  exact abs_lt.mpr ⟨by linarith,by linarith⟩

/-- Every divergent natural parameter sequence eventually in the class
    has the same actual minimum-gap limit. No minimizer, coupling, profile,
    positivity or convergence assumption is left in this statement. -/
theorem integer_minimum_gap_sequence_limit {θ : ℝ} (hθ : θ ∈ Set.Ioo lower upper)
    (hf : thetaPoly.aeval θ=0) (q : ℕ → ℕ) (hq : Tendsto q atTop atTop)
    (hmod : ∀ᶠ n in atTop, q n%45=7) :
    Tendsto (fun n => (q n : ℝ)^3*(integerMinimum (q n)-relaxedMinimum (q n)))
      atTop (𝓝 (gamma*pencilEnergy θ)) := by
  apply tendsto_order.mpr
  constructor
  · intro a ha
    exact integer_minimum_gap_eventual_lower hθ hf q hq hmod a ha
  · intro b hb
    obtain ⟨Q,hQ⟩ := d6_integer_minimum_gap_global_upper hθ (b-gamma*pencilEnergy θ) (by linarith)
    filter_upwards [hq.eventually (eventually_ge_atTop Q),hmod] with n hn hm
    have h := hQ (q n) hn hm
    linarith

/-- Convergence on the whole infinite class q≡7 mod45, expressed directly
    as the atTop filter restricted to that class. -/
theorem d6_integer_minimum_gap_limit {θ : ℝ} (hθ : θ ∈ Set.Ioo lower upper)
    (hf : thetaPoly.aeval θ=0) :
    Tendsto (fun q : ℕ => (q : ℝ)^3*(integerMinimum q-relaxedMinimum q))
      (residueFilter 45 7) (𝓝 (gamma*pencilEnergy θ)) := by
  apply tendsto_order.mpr
  constructor
  · intro a ha
    obtain ⟨Q,hQ⟩ := d6_integer_minimum_gap_global_lower hθ hf (gamma*pencilEnergy θ-a) (by linarith)
    change ∀ᶠ q : ℕ in atTop ⊓ principal {q | q%45=7}, a < _
    apply Filter.eventually_inf_principal.mpr
    filter_upwards [eventually_ge_atTop Q] with q hq hm
    have h := hQ q hq hm
    linarith
  · intro b hb
    obtain ⟨Q,hQ⟩ := d6_integer_minimum_gap_global_upper hθ (b-gamma*pencilEnergy θ) (by linarith)
    change ∀ᶠ q : ℕ in atTop ⊓ principal {q | q%45=7}, _ < b
    apply Filter.eventually_inf_principal.mpr
    filter_upwards [eventually_ge_atTop Q] with q hq hm
    have h := hQ q hq hm
    linarith

/-- The algebraic degree-six certificate is now attached to the proved
    limit of the actual tensor minima, rather than to a proposed constant. -/
theorem d6_actual_minimum_degree_six_limit :
    ∃ θ : ℝ, θ ∈ Set.Ioo lower upper ∧ thetaPoly.aeval θ=0 ∧
      (minpoly ℚ (gamma*pencilEnergy θ)).natDegree=6 ∧
      Tendsto (fun q : ℕ => (q : ℝ)^3*(integerMinimum q-relaxedMinimum q))
        (residueFilter 45 7) (𝓝 (gamma*pencilEnergy θ)) ∧
      (∀ ε : ℝ, 0 < ε → ∃ Q : ℕ, ∀ q : ℕ, Q ≤ q → q%45=7 →
        |(q : ℝ)^3*(integerMinimum q-relaxedMinimum q)-gamma*pencilEnergy θ| < ε) := by
  obtain ⟨θ,hθ,_⟩ := physical_root_exists_unique
  refine ⟨θ,hθ.1,hθ.2,?_,d6_integer_minimum_gap_limit hθ.1 hθ.2,
    d6_integer_minimum_gap_global_convergence hθ.1 hθ.2⟩
  exact pencil_constant_degree hθ.2

end DegreeSix.Tensor
