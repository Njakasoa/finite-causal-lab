import DegreeSix.ExactProfileRecoveryLimits
import DegreeSix.RationalPositiveApproximation

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators Topology
open DegreeSix.Coupling Filter

theorem positive_allowed_merged_central {C : Weights} (hn : ∀ l i j k, 0 ≤ C l i j k)
    (hp : ∀ l i j k, allowed l i j k → 0 < C l i j k)
    (e : Cell) (hc : centralCell e) : 0 < mergedTensor C e := by
  simp only [mergedTensor,Fin.sum_univ_two]
  rcases (central_cell_iff e).mp hc with h0 | h1
  · exact add_pos_of_pos_of_nonneg (hp _ _ _ _ h0) (hn _ _ _ _)
  · exact add_pos_of_nonneg_of_pos (hn _ _ _ _) (hp _ _ _ _ h1)

/-- The recovery bounds the true integer minima on the whole parameter
    progression, with arbitrarily small excess over the specified energy. -/
theorem d6_recovery_minimum_gap_eventual_upper {θ : ℝ} (hθ : θ ∈ Set.Ioo lower upper)
    (ε : ℝ) (hε : 0 < ε) :
    ∀ᶠ k : ℕ in atTop, (recoveryParameter k : ℝ)^3*
      (integerMinimum (recoveryParameter k)-relaxedMinimum (recoveryParameter k)) <
        gamma*pencilEnergy θ+ε := by
  have hsmall : 0 < ε/(2*gamma) := div_pos hε (by positivity [gamma_positive])
  obtain ⟨C,R,hC,hr,hp,hR,hclose⟩ := positive_rational_candidate_approximation hθ hsmall
  have hu := rational_coupling_integer_minimum_upper C hC hr
    (positive_allowed_merged_central hC.1 hp) hR (show 0 < ε/2 by linarith)
  have hc : gamma*R+ε/2 < gamma*pencilEnergy θ+ε := by
    have hm := mul_lt_mul_of_pos_left hclose gamma_positive
    have he : gamma*(ε/(2*gamma))=ε/2 := by
      field_simp [ne_of_gt gamma_positive]
    nlinarith
  exact hu.mono (fun _ hk => hk.trans hc)

/-- Entire congruence class, with no assumed coupling, convergence, cell
    positivity, profile, recovery sequence or polynomial-root hypothesis. -/
theorem d6_integer_minimum_gap_global_upper {θ : ℝ} (hθ : θ ∈ Set.Ioo lower upper)
    (ε : ℝ) (hε : 0 < ε) :
    ∃ Q : ℕ, ∀ q : ℕ, Q ≤ q → q%45=7 →
      (q : ℝ)^3*(integerMinimum q-relaxedMinimum q) < gamma*pencilEnergy θ+ε := by
  obtain ⟨N,hN⟩ := eventually_atTop.mp (d6_recovery_minimum_gap_eventual_upper hθ ε hε)
  refine ⟨recoveryParameter N,?_⟩
  intro q hq hm
  have hq97 : 97 ≤ q := by dsimp [recoveryParameter] at hq; omega
  have he : q=recoveryParameter ((q-97)/45) := by dsimp [recoveryParameter]; omega
  have hn : N ≤ (q-97)/45 := by dsimp [recoveryParameter] at hq; omega
  have h := hN ((q-97)/45) hn
  rw [← he] at h
  exact h

end DegreeSix.Tensor
