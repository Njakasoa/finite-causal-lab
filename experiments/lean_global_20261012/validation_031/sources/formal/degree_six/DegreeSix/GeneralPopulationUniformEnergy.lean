import DegreeSix.GeneralPopulationUniformFeasible

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralPopulation.Product
open scoped BigOperators

variable {Mode Label Category Layer : Type*}
variable [Fintype Mode] [Fintype Label] [Fintype Category] [Fintype Layer]
variable [DecidableEq Mode] [DecidableEq Label] [DecidableEq Category] [DecidableEq Layer]

def dispersion (g : Mode → Label → Category) (p : Population Mode Label) : ℝ :=
  ∑ t, ∑ c, Partitions.count (g t) c*Partitions.variance (g t) (p t) c

omit [Fintype Layer] [DecidableEq Layer] [DecidableEq Label] [DecidableEq Mode] in
theorem dispersion_nonneg (g : Mode → Label → Category) (p : Population Mode Label) :
    0≤dispersion g p := by
  exact Finset.sum_nonneg (fun t _ => Finset.sum_nonneg (fun c _ =>
    mul_nonneg (Partitions.count_nonneg (g t) c) (Partitions.variance_nonneg (g t) (p t) c)))

omit [Fintype Mode] [Fintype Layer] [DecidableEq Mode] [DecidableEq Label]
  [DecidableEq Layer] in
/-- Exact first and second fiber moments for every real horizon coefficient. -/
theorem linear_average (g : Label → Category) (horizon : ℝ) (δ : Category → ℝ)
    (p : Label → ℝ) :
    (∑ i, (2*δ (g i)*p i-horizon*(p i)^2))=
      (∑ c, Partitions.count g c*
        (2*δ c*Partitions.average g p c-horizon*(Partitions.average g p c)^2))-
      horizon*∑ c, Partitions.count g c*Partitions.variance g p c := by
  classical
  calc
    _ = ∑ c, ∑ i ∈ Partitions.fiber g c, (2*δ (g i)*p i-horizon*(p i)^2) :=
      (Partitions.sum_fibers g _).symm
    _ = ∑ c, Partitions.count g c*
        (2*δ c*Partitions.average g p c-
          horizon*Partitions.average g (fun i => (p i)^2) c) := by
      apply Finset.sum_congr rfl
      intro c _
      calc
        _ = ∑ i ∈ Partitions.fiber g c, (2*δ c*p i-horizon*(p i)^2) := by
          apply Finset.sum_congr rfl
          intro i hi
          rw [(Finset.mem_filter.mp hi).2]
        _ = _ := by
          simp only [Finset.sum_sub_distrib,← Finset.mul_sum]
          rw [← Partitions.count_mul_average,← Partitions.count_mul_average]
          ring
    _ = _ := by
      simp only [Finset.mul_sum,← Finset.sum_sub_distrib]
      apply Finset.sum_congr rfl
      intro c _
      unfold Partitions.variance
      ring

omit [DecidableEq Label] in
/-- All category variances have exactly their population weights after
    summing the separately fixed layer margins. -/
theorem all_layer_variances (g : Mode → Label → Category)
    {β : Layer × (Mode → Category) → ℝ} {u : Layer → Category → ℝ}
    {allowed : Layer × (Mode → Category) → Prop}
    (hβ : Feasible Prod.snd Prod.fst u allowed (Labeled.counts g) β)
    (hu : ∀ c, ∑ l, u l c=1) (p : Population Mode Label) :
    (∑ z : Layer × (Mode → Category), β z*
      (∑ t, Partitions.variance (g t) (p t) (z.2 t)))=dispersion g p := by
  classical
  have hm (t : Mode) :
      (∑ z : Layer × (Mode → Category), β z*Partitions.variance (g t) (p t) (z.2 t))=
        ∑ c, Partitions.count (g t) c*Partitions.variance (g t) (p t) c := by
    calc
      _ = ∑ l, ∑ c, margin Prod.snd Prod.fst β l t c*
          Partitions.variance (g t) (p t) c := by
        simp only [Labeled.margin_test]
        rw [Finset.sum_comm]
        simp
      _ = _ := by
        simp only [hβ.2.2.2,Labeled.counts]
        rw [Finset.sum_comm]
        simp only [← Finset.sum_mul,← Finset.mul_sum,hu,mul_one]
  simp only [Finset.mul_sum]
  rw [Finset.sum_comm]
  exact Finset.sum_congr rfl (fun t _ => hm t)

omit [DecidableEq Label] in
/-- The full real labeled objective differs from the population objective
    by exactly `(horizon-1)` times the nonnegative within-category dispersion.
    No connectedness, nonsingularity or positive category population is assumed. -/
theorem uniform_objective_identity (g : Mode → Label → Category)
    {β : Layer × (Mode → Category) → ℝ} {u : Layer → Category → ℝ}
    {allowed : Layer × (Mode → Category) → Prop}
    (hβ : Feasible Prod.snd Prod.fst u allowed (Labeled.counts g) β)
    (hu : ∀ c, ∑ l, u l c=1) (horizon : ℝ) (δ : Category → ℝ)
    (p : Population Mode Label) :
    Labeled.labeledObjective horizon (fun t i => δ (g t i)) (uniformLift g β) p=
      objective Prod.snd horizon δ (Labeled.counts g) β
        (fun t c => Partitions.average (g t) (p t) c)-(horizon-1)*dispersion g p := by
  classical
  have hs : Supported g β := supported_of_feasible g hβ
  have hl : (∑ t, ∑ i, (2*δ (g t i)*p t i-horizon*(p t i)^2))=
      (∑ t, ∑ c, Partitions.count (g t) c*
        (2*δ c*Partitions.average (g t) (p t) c-
          horizon*(Partitions.average (g t) (p t) c)^2))-horizon*dispersion g p := by
    calc
      _ = ∑ t, ((∑ c, Partitions.count (g t) c*
          (2*δ c*Partitions.average (g t) (p t) c-
            horizon*(Partitions.average (g t) (p t) c)^2))-
          horizon*∑ c, Partitions.count (g t) c*Partitions.variance (g t) (p t) c) :=
        Finset.sum_congr rfl (fun t _ => linear_average (g t) horizon δ (p t))
      _ = _ := by simp only [Finset.sum_sub_distrib,← Finset.mul_sum,dispersion]
  have hq : (∑ z : Layer × (Mode → Label), uniformLift g β z*(∑ t, p t (z.2 t))^2)=
      (∑ z : Layer × (Mode → Category), β z*
        (∑ t, Partitions.average (g t) (p t) (z.2 t))^2)+dispersion g p := by
    have hv := all_layer_variances g hβ hu p
    simp only [Fintype.sum_prod_type] at hv ⊢
    simp only [uniform_square_test g hs,mul_add,Finset.sum_add_distrib]
    rw [hv]
  unfold Labeled.labeledObjective objective
  rw [hl,hq]
  simp only [Labeled.counts]
  ring

omit [DecidableEq Label] in
theorem uniform_objective_le (g : Mode → Label → Category)
    {β : Layer × (Mode → Category) → ℝ} {u : Layer → Category → ℝ}
    {allowed : Layer × (Mode → Category) → Prop}
    (hβ : Feasible Prod.snd Prod.fst u allowed (Labeled.counts g) β)
    (hu : ∀ c, ∑ l, u l c=1) {horizon : ℝ} (hh : 1≤horizon)
    (δ : Category → ℝ) (p : Population Mode Label) :
    Labeled.labeledObjective horizon (fun t i => δ (g t i)) (uniformLift g β) p≤
      objective Prod.snd horizon δ (Labeled.counts g) β
        (fun t c => Partitions.average (g t) (p t) c) := by
  rw [uniform_objective_identity g hβ hu]
  exact sub_le_self _ (mul_nonneg (sub_nonneg.mpr hh) (dispersion_nonneg g p))

omit [DecidableEq Label] in
/-- Equality of the actual extended suprema, including values `+∞`.
    The lower direction uses the explicit aggregate of the constructed lift. -/
theorem uniform_energy_eq (g : Mode → Label → Category)
    {β : Layer × (Mode → Category) → ℝ} {u : Layer → Category → ℝ}
    {allowed : Layer × (Mode → Category) → Prop}
    (hβ : Feasible Prod.snd Prod.fst u allowed (Labeled.counts g) β)
    (hu : ∀ c, ∑ l, u l c=1) {horizon : ℝ} (hh : 1≤horizon) (δ : Category → ℝ) :
    Labeled.labeledEnergy horizon (fun t i => δ (g t i)) (uniformLift g β)=
      energy Prod.snd horizon δ (Labeled.counts g) β := by
  apply le_antisymm
  · apply iSup_le
    intro p
    exact le_trans (EReal.coe_le_coe_iff.mpr (uniform_objective_le g hβ hu hh δ p))
      (le_iSup_of_le (fun t c => Partitions.average (g t) (p t) c) le_rfl)
  · have h := Labeled.aggregate_energy_le g (uniformLift g β) horizon δ
    rwa [Labeled.aggregate_eq_product,aggregate_uniform g (supported_of_feasible g hβ)] at h

/-- Constructive equivalence at every real certificate threshold. All layer
    margins and forbidden cells are checked in both directions. -/
theorem population_certificate_iff (g : Mode → Label → Category)
    (u : Layer → Category → ℝ) (allowed : Layer × (Mode → Category) → Prop)
    (hu : ∀ c, ∑ l, u l c=1) {horizon : ℝ} (hh : 1≤horizon)
    (δ : Category → ℝ) (R : ℝ) :
    (∃ B, Labeled.LabeledFeasible u allowed g B ∧
      ∀ p, Labeled.labeledObjective horizon (fun t i => δ (g t i)) B p≤R) ↔
      Certificate Prod.snd Prod.fst u allowed horizon δ (Labeled.counts g) R := by
  constructor
  · rintro ⟨B,hB,hR⟩
    refine ⟨Labeled.aggregate g B,Labeled.aggregate_feasible hB,?_⟩
    intro x
    rw [Labeled.aggregate_objective]
    exact hR (Labeled.pull g x)
  · rintro ⟨β,hβ,hR⟩
    refine ⟨uniformLift g β,uniform_feasible g hβ,?_⟩
    intro p
    exact le_trans (uniform_objective_le g hβ hu hh δ p)
      (hR (fun t c => Partitions.average (g t) (p t) c))

end DegreeSix.GeneralPopulation.Product
