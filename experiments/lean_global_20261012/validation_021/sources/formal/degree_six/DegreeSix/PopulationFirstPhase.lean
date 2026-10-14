import DegreeSix.PopulationRealization

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Partitions
open scoped BigOperators

variable {I C : Type*} [Fintype I] [Fintype C] [DecidableEq C]

theorem realized_moment {g : Fin 3 → I → C} {n : Populations.Population C} {s : ℕ}
    (hg : ∀ t c, count (g t) c=(s : ℝ)*n t c) (w : C → ℝ) (t : Fin 3) :
    Populations.moment w (fun r => count (g r)) t=(s : ℝ)*Populations.moment w n t := by
  simp only [Populations.moment,hg,mul_assoc,← Finset.mul_sum]

omit [Fintype I] in
/-- Global population balancing through denominator clearing and actual finite
    label realization. The final coupling is real; balancing degrees inside
    its side blocks and identifying the canonical quotient are still required. -/
theorem balanced_population_clone_certificate {u : Fin 2 → C → ℝ}
    {allowed : Fin 2 → C → C → C → Prop} {δ : C → ℝ} {R : ℝ}
    (ha01 : ∀ l i j k, allowed l i j k ↔ allowed l j i k)
    (ha12 : ∀ l i j k, allowed l i j k ↔ allowed l i k j)
    (hu : ∀ c, u 0 c+u 1 c=1)
    (w : C → ℝ) (H : Fin 3 → ℕ) (n : Populations.Population C) (N : ℕ)
    (hc : Populations.Certificate u allowed δ n R)
    (hm : ∀ r, Populations.moment w n r=(H r : ℝ))
    (hr : Populations.RationalPopulation n) (hp : Populations.NonnegativePopulation n)
    (hn : ∀ t, (∑ c, n t c)=(N : ℝ)) :
    ∃ K m, ∃ s : ℕ, 0<s ∧ ∃ g : Fin 3 → Fin (s*N) → C,
      ∃ B : Populations.CategoryWeights (Fin (s*N)),
        Populations.PopulationMoves H n K m ∧
        (∀ r t, K r≤K t+1) ∧ (∑ r, K r)=(∑ r, H r) ∧
        (∀ t c, count (g t) c=(s : ℝ)*m t c) ∧
        LabeledFeasible u allowed g B ∧
        (∀ p, labeledObjective B (fun t i => δ (g t i)) p≤(s : ℝ)*R) ∧
        (∀ r, Populations.moment w (fun t => count (g t)) r=(s : ℝ)*(K r : ℝ)) ∧
        (∀ c, (∑ t, count (g t) c)=(s : ℝ)*∑ t, n t c) ∧
        (∀ v z, (∀ r, Populations.moment v n r=z) →
          ∀ r, Populations.moment v (fun t => count (g t)) r=(s : ℝ)*z) := by
  obtain ⟨K,m,hc',hm',hs',hb,hr',hp',hcat,hcom,hmove⟩ :=
    Populations.balanced_population_invariants ha01 ha12 w H n hc hm hr hp
  have hn' : ∀ t, (∑ c, m t c)=(N : ℝ) := by
    simpa only [Populations.moment,mul_one] using
      hcom (fun _ => 1) (N : ℝ) (by simpa only [Populations.moment,mul_one] using hn)
  obtain ⟨s,hs,g,hg,B,hB,hR⟩ := rational_population_labeled_certificate N hu hc' hr' hp' hn'
  refine ⟨K,m,s,hs,g,B,hmove,hb,hs',hg,hB,hR,?_,?_,?_⟩
  · intro r
    rw [realized_moment hg,hm']
  · intro c
    simp only [hg,← Finset.mul_sum,hcat]
  · intro v z hz r
    rw [realized_moment hg,hcom v z hz r]

end DegreeSix.Partitions
