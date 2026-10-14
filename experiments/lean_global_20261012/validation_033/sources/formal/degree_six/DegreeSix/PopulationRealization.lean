import DegreeSix.PopulationDenominators
import Mathlib.Data.Fintype.EquivFin
import Mathlib.Data.Fintype.BigOperators

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Partitions
open scoped BigOperators

variable {C : Type*} [Fintype C] [DecidableEq C]

omit [Fintype C] in
theorem count_equiv {I J : Type*} [Fintype I] [Fintype J]
    (e : I ≃ J) (g : J → C) (c : C) : count (fun i => g (e i)) c=count g c := by
  simp only [count_eq_indicator]
  exact e.sum_comp (fun j => if g j=c then (1 : ℝ) else 0)

theorem count_sigma_fin (k : C → ℕ) (c : C) :
    count (fun i : Σ d, Fin (k d) => i.1) c=(k c : ℝ) := by
  classical
  rw [count_eq_indicator,Fintype.sum_sigma]
  change (∑ d : C, ∑ _i : Fin (k d), if d=c then (1 : ℝ) else 0)=(k c : ℝ)
  simp only [Finset.sum_const,Finset.card_univ,Fintype.card_fin,nsmul_eq_mul]
  simp [mul_ite]

/-- Every integral population table with a common row cardinality is realized
    on the same finite label set. Zero-size category fibers are allowed. -/
theorem exists_population_partition (k : Fin 3 → C → ℕ) (N : ℕ)
    (hk : ∀ t, (∑ c, k t c)=N) :
    ∃ g : Fin 3 → Fin N → C, ∀ t c, count (g t) c=(k t c : ℝ) := by
  classical
  let e (t : Fin 3) : (Σ c, Fin (k t c)) ≃ Fin N :=
    Fintype.equivFinOfCardEq (by simpa using hk t)
  refine ⟨fun t i => ((e t).symm i).1,?_⟩
  intro t c
  exact (count_equiv (e t).symm (fun i : Σ c, Fin (k t c) => i.1) c).trans
    (count_sigma_fin (k t) c)

/-- Clearing populations produces a labeled feasible real coupling with all
    energy tests bounded. This does not assert integral coupling cells (CP). -/
theorem rational_population_labeled_certificate {u : Fin 2 → C → ℝ}
    {allowed : Fin 2 → C → C → C → Prop} {δ : C → ℝ}
    {n : Populations.Population C} {R : ℝ} (N : ℕ)
    (hu : ∀ c, u 0 c+u 1 c=1)
    (hc : Populations.Certificate u allowed δ n R)
    (hr : Populations.RationalPopulation n) (hp : Populations.NonnegativePopulation n)
    (hn : ∀ t, (∑ c, n t c)=(N : ℝ)) :
    ∃ s : ℕ, 0<s ∧ ∃ g : Fin 3 → Fin (s*N) → C,
      (∀ t c, count (g t) c=(s : ℝ)*n t c) ∧
      ∃ B : Populations.CategoryWeights (Fin (s*N)),
        LabeledFeasible u allowed g B ∧
        ∀ p, labeledObjective B (fun t i => δ (g t i)) p≤(s : ℝ)*R := by
  obtain ⟨s,k,hs,hk,hc'⟩ := Populations.clear_population_certificate hc hr hp
  obtain ⟨g,hg⟩ := exists_population_partition k (s*N)
    (Populations.cleared_population_row_total hk hn)
  have hg' : (fun t => count (g t))=(fun t c => (k t c : ℝ)) := by
    funext t c
    exact hg t c
  refine ⟨s,hs,g,fun t c => (hg t c).trans (hk t c),?_⟩
  apply (population_certificate_iff u allowed g hu δ ((s : ℝ)*R)).mpr
  simpa only [hg'] using hc'

end DegreeSix.Partitions
