import DegreeSix.PopulationRealization
import DegreeSix.GeneralPopulationEnergyEquivalence

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralPopulation.Labeled
open scoped BigOperators

variable {Mode Category Layer : Type*}
variable [Fintype Mode] [Fintype Category] [Fintype Layer]
variable [DecidableEq Mode] [DecidableEq Category] [DecidableEq Layer]

omit [Fintype Mode] [Fintype Layer] [DecidableEq Mode] [DecidableEq Layer] in
/-- Every integer population table with the same row cardinality is realized
    on one common label set `Fin N`. Both absent categories and `N=0` are included. -/
theorem exists_population_partition (k : Mode → Category → ℕ) (N : ℕ)
    (hk : ∀ t, (∑ c, k t c)=N) :
    ∃ g : Mode → Fin N → Category, ∀ t c, counts g t c=(k t c : ℝ) := by
  classical
  let e (t : Mode) : (Σ c : Category, Fin (k t c)) ≃ Fin N :=
    Fintype.equivFinOfCardEq (by
      simpa only [Fintype.card_sigma,Fintype.card_fin] using hk t)
  refine ⟨fun t i => ((e t).symm i).1,?_⟩
  intro t c
  exact (Partitions.count_equiv (e t).symm
    (fun i : Σ c : Category, Fin (k t c) => i.1) c).trans
      (Partitions.count_sigma_fin (k t) c)

/-- Realization preserves the exact extended optimization value for every
    labeled partition with these counts, not just the constructed one.
    Empty feasible sets and infinite energies are retained. -/
theorem population_partial_energy_eq_of_counts {N : ℕ}
    (k : Mode → Category → ℕ) (g : Mode → Fin N → Category)
    (hg : ∀ t c, counts g t c=(k t c : ℝ))
    (u : Layer → Category → ℝ) (allowed : Layer × (Mode → Category) → Prop)
    (hu : ∀ c, ∑ l, u l c=1) {horizon : ℝ} (hh : 1≤horizon) (δ : Category → ℝ) :
    labeledPartialEnergy g u allowed horizon (fun t i => δ (g t i))=
      partialEnergy Prod.snd Prod.fst u allowed horizon δ (fun t c => (k t c : ℝ)) := by
  have he : counts g=(fun t c => (k t c : ℝ)) := by
    funext t c
    exact hg t c
  simpa only [he] using (population_labeled_partial_energy_eq g u allowed hu hh δ).symm

/-- An actual population certificate yields a concrete common partition and
    its uniform real coupling, feasible layer by layer, bounding every labeled
    potential. The same partition preserves the true extended infimum.
    Integral coupling cells and complete CP realization are not asserted. -/
theorem population_certificate_realized (k : Mode → Category → ℕ) (N : ℕ)
    (hk : ∀ t, (∑ c, k t c)=N)
    (u : Layer → Category → ℝ) (allowed : Layer × (Mode → Category) → Prop)
    (hu : ∀ c, ∑ l, u l c=1) {horizon : ℝ} (hh : 1≤horizon)
    (δ : Category → ℝ) (R : ℝ)
    (hcert : Certificate Prod.snd Prod.fst u allowed horizon δ (fun t c => (k t c : ℝ)) R) :
    ∃ g : Mode → Fin N → Category,
      (∀ t c, counts g t c=(k t c : ℝ)) ∧
      (labeledPartialEnergy g u allowed horizon (fun t i => δ (g t i))=
        partialEnergy Prod.snd Prod.fst u allowed horizon δ (fun t c => (k t c : ℝ))) ∧
      ∃ B : Layer × (Mode → Fin N) → ℝ, LabeledFeasible u allowed g B ∧
        ∀ p, labeledObjective horizon (fun t i => δ (g t i)) B p≤R := by
  obtain ⟨g,hg⟩ := exists_population_partition k N hk
  have he : counts g=(fun t c => (k t c : ℝ)) := by
    funext t c
    exact hg t c
  obtain ⟨β,hβ,hR⟩ := hcert
  have hβ' : Feasible Prod.snd Prod.fst u allowed (counts g) β := by
    rw [he]
    exact hβ
  refine ⟨g,hg,population_partial_energy_eq_of_counts k g hg u allowed hu hh δ,
    Product.uniformLift g β,Product.uniform_feasible g hβ',?_⟩
  intro p
  exact (Product.uniform_objective_le g hβ' hu hh δ p).trans
    (by
      rw [he]
      exact hR (fun t c => Partitions.average (g t) (p t) c))

/-- A labeled realization of the population optimization problem exists even
    when there is no feasible coupling or no finite certificate. -/
theorem exists_population_realization_value (k : Mode → Category → ℕ) (N : ℕ)
    (hk : ∀ t, (∑ c, k t c)=N)
    (u : Layer → Category → ℝ) (allowed : Layer × (Mode → Category) → Prop)
    (hu : ∀ c, ∑ l, u l c=1) {horizon : ℝ} (hh : 1≤horizon) (δ : Category → ℝ) :
    ∃ g : Mode → Fin N → Category,
      (∀ t c, counts g t c=(k t c : ℝ)) ∧
      labeledPartialEnergy g u allowed horizon (fun t i => δ (g t i))=
        partialEnergy Prod.snd Prod.fst u allowed horizon δ (fun t c => (k t c : ℝ)) := by
  obtain ⟨g,hg⟩ := exists_population_partition k N hk
  exact ⟨g,hg,population_partial_energy_eq_of_counts k g hg u allowed hu hh δ⟩

end DegreeSix.GeneralPopulation.Labeled
