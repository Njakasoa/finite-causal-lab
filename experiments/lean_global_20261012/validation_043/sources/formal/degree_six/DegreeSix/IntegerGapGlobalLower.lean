import DegreeSix.IntegerGapClusterLower

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped Topology
open DegreeSix.Coupling Filter

/-- The good cluster assertion is applied to every hypothetical bad
    subsequence. Thus this is a global lower bound, not a statement about
    one selected cluster alone. -/
theorem integer_minimum_gap_eventual_lower {θ : ℝ} (hθ : θ ∈ Set.Ioo lower upper)
    (hf : thetaPoly.aeval θ=0) (q : ℕ → ℕ) (hq : Tendsto q atTop atTop)
    (hmod : ∀ᶠ n in atTop, q n%45=7) (a : ℝ) (ha : a<gamma*pencilEnergy θ) :
    ∀ᶠ n in atTop, a<scaledIntegerGap (q n) := by
  by_contra h
  have hbad : ∃ᶠ n in atTop, scaledIntegerGap (q n)≤a := by
    change ¬∀ᶠ n in atTop, ¬scaledIntegerGap (q n)≤a
    simpa only [not_le] using h
  obtain ⟨φ,hφ,hφbad⟩ := extraction_of_frequently_atTop hbad
  obtain ⟨ψ,_hψ,L,_hL,hpb,hgap⟩ := integer_minimum_gap_pb_cluster hθ hf
    (fun n => q (φ n)) (hq.comp hφ.tendsto_atTop) (hφ.tendsto_atTop.eventually hmod)
  have hl : L≤a := le_of_tendsto hgap (Filter.Eventually.of_forall (fun n => hφbad (ψ n)))
  linarith

theorem d6_progression_gap_eventual_lower {θ : ℝ} (hθ : θ ∈ Set.Ioo lower upper)
    (hf : thetaPoly.aeval θ=0) (ε : ℝ) (hε : 0<ε) :
    ∀ᶠ k : ℕ in atTop, gamma*pencilEnergy θ-ε<scaledIntegerGap (45*k+7) := by
  have hq : StrictMono (fun k : ℕ => 45*k+7) := by
    intro a b hab
    change 45*a+7<45*b+7
    omega
  exact integer_minimum_gap_eventual_lower hθ hf (fun k => 45*k+7) hq.tendsto_atTop
    (Filter.Eventually.of_forall (fun k => by omega)) _ (by linarith)

/-- Entire congruence class, with an explicit epsilon quantifier and no
    assumed minimizer sequence, profile, feasible coupling or cluster. -/
theorem d6_integer_minimum_gap_global_lower {θ : ℝ} (hθ : θ ∈ Set.Ioo lower upper)
    (hf : thetaPoly.aeval θ=0) (ε : ℝ) (hε : 0<ε) :
    ∃ Q : ℕ, ∀ q : ℕ, Q≤q → q%45=7 →
      gamma*pencilEnergy θ-ε<(q : ℝ)^3*(integerMinimum q-relaxedMinimum q) := by
  obtain ⟨N,hN⟩ := eventually_atTop.mp (d6_progression_gap_eventual_lower hθ hf ε hε)
  refine ⟨45*N+7,?_⟩
  intro q hq hm
  have he : q=45*(q/45)+7 := by omega
  have hn : N≤q/45 := by omega
  have h := hN (q/45) hn
  rw [← he] at h
  exact h

end DegreeSix.Tensor
