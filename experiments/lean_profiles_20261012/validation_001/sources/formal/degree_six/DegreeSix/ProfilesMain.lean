import DegreeSix.PopulationComparison
import DegreeSix.ProfileRegularization
import DegreeSix.ScalarAsymptotics

set_option autoImplicit false
noncomputable section

namespace DegreeSix.Coupling

/-- Nonconditional local certificate linking the very same D6 charge profile to
    its integer realizations and strictly positive regularized couplings.
    No global PB or tensor-norm asymptotic theorem is asserted here. -/
theorem profile_realization_certificate :
    ∃ t : ℝ, t ∈ Set.Ioo lower upper ∧ thetaPoly.aeval t=0 ∧
      Feasible (candidate t) ∧ energy (candidate t) charge=(pencilEnergy t : EReal) ∧
      (minpoly ℚ ((gamma : ℝ)*pencilEnergy t)).natDegree=6 ∧
      (∀ q : ℕ, 97≤q → q%45=7 → ∃ A : IntegerPlan, RealizesProfile q charge A) ∧
      (∀ a : ℝ, 0<a → a<1 →
        Feasible (mixWeights a (candidate t) uniformCoupling) ∧
        (∀ l i j k, allowed l i j k → 0<mixWeights a (candidate t) uniformCoupling l i j k) ∧
        energy (mixWeights a (candidate t) uniformCoupling) charge≤
          ((pencilEnergy t/(1-a) : ℝ) : EReal)) := by
  obtain ⟨t,⟨ht,hf⟩,_⟩ := physical_root_exists_unique
  exact ⟨t,ht,hf,candidate_feasible ht,candidate_energy ht,pencil_constant_degree hf,
    canonical_eventually_realizable,fun _ ha ha' => candidate_regularization ht ha ha'⟩

end DegreeSix.Coupling
