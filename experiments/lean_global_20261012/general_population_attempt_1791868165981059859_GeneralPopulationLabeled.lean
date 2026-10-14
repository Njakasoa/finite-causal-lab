import DegreeSix.GeneralPopulationProduct

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralPopulation.Labeled
open scoped BigOperators

variable {Mode Label Category Layer : Type*}
variable [Fintype Mode] [Fintype Label] [Fintype Category] [Fintype Layer]
variable [DecidableEq Mode] [DecidableEq Category] [DecidableEq Layer]

def categoryMap (g : Mode → Label → Category)
    (z : Layer × (Mode → Label)) : Layer × (Mode → Category) :=
  (z.1,fun t => g t (z.2 t))

def aggregate (g : Mode → Label → Category)
    (B : Layer × (Mode → Label) → ℝ) : Layer × (Mode → Category) → ℝ := by
  classical
  exact fun e => ∑ z, if categoryMap g z=e then B z else 0

def counts (g : Mode → Label → Category) : Population Mode Category :=
  fun t c => Partitions.count (g t) c

def pull (g : Mode → Label → Category) (x : Population Mode Category) : Population Mode Label :=
  fun t i => x t (g t i)

/-- The full labeled dual retains arbitrary mode-dependent labeled charges.
    The passage to category charges is made only in `aggregate_objective`. -/
def labeledObjective (horizon : ℝ) (δ : Population Mode Label)
    (B : Layer × (Mode → Label) → ℝ) (p : Population Mode Label) : ℝ :=
  (∑ t, ∑ i, (2*δ t i*p t i-horizon*(p t i)^2))+
    ∑ z, B z*(∑ t, p t (z.2 t))^2

def labeledEnergy (horizon : ℝ) (δ : Population Mode Label)
    (B : Layer × (Mode → Label) → ℝ) : EReal :=
  ⨆ p : Population Mode Label, (labeledObjective horizon δ B p : EReal)

def labeledMargin (B : Layer × (Mode → Label) → ℝ)
    (l : Layer) (t : Mode) (i : Label) : ℝ :=
  margin Prod.snd Prod.fst B l t i

/-- Each label has its own layer-by-mode margin. The allowed categorical
    support is checked after the explicit category map. -/
def LabeledFeasible (u : Layer → Category → ℝ)
    (allowed : Layer × (Mode → Category) → Prop) (g : Mode → Label → Category)
    (B : Layer × (Mode → Label) → ℝ) : Prop :=
  (∀ z, 0 ≤ B z) ∧ (∀ z, ¬allowed (categoryMap g z) → B z=0) ∧
  (∀ l t i, labeledMargin B l t i=u l (g t i))

/-- Exact push-forward against every test, with arbitrary signed masses and
    no nonempty-fiber assumption. Both layer and category tuple are retained. -/
theorem aggregate_test (g : Mode → Label → Category)
    (B : Layer × (Mode → Label) → ℝ) (f : Layer × (Mode → Category) → ℝ) :
    (∑ e, aggregate g B e*f e)=∑ z, B z*f (categoryMap g z) := by
  classical
  simp only [aggregate,Finset.sum_mul,ite_mul,zero_mul]
  rw [Finset.sum_comm]
  simp

/-- The complete-cell push-forward is exactly the product module's sum grouped
    by the layer. This is an equality of actual weights, not just energies. -/
omit [Fintype Category] in
theorem aggregate_eq_product (g : Mode → Label → Category)
    (B : Layer × (Mode → Label) → ℝ) : aggregate g B=Product.aggregate g B := by
  classical
  funext e
  obtain ⟨l,a⟩ := e
  unfold aggregate Product.aggregate
  rw [Fintype.sum_prod_type,Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro z _
  change (∑ b : Layer, if (b,Product.categoryMap g z)=(l,a) then B (b,z) else 0)=
    if Product.categoryMap g z=a then B (l,z) else 0
  simp only [Prod.mk.injEq]
  by_cases hz : Product.categoryMap g z=a
  · simp [hz]
  · simp [hz]

/-- Restriction to category-constant potentials is exactly the population
    objective on the actual category counts, for every real horizon. -/
theorem aggregate_objective (g : Mode → Label → Category)
    (B : Layer × (Mode → Label) → ℝ) (horizon : ℝ) (δ : Category → ℝ)
    (x : Population Mode Category) :
    objective Prod.snd horizon δ (counts g) (aggregate g B) x=
      labeledObjective horizon (fun t i => δ (g t i)) B (pull g x) := by
  have hlin : (∑ t, ∑ c, counts g t c*(2*δ c*x t c-horizon*(x t c)^2))=
      ∑ t, ∑ i, (2*δ (g t i)*pull g x t i-horizon*(pull g x t i)^2) := by
    apply Finset.sum_congr rfl
    intro t _
    exact Partitions.sum_counts (g t) (fun c => 2*δ c*x t c-horizon*(x t c)^2)
  have hquad : (∑ e : Layer × (Mode → Category), aggregate g B e*(∑ t, x t (e.2 t))^2)=
      ∑ z, B z*(∑ t, pull g x t (z.2 t))^2 := by
    simpa only [categoryMap,pull] using
      aggregate_test g B (fun e => (∑ t, x t (e.2 t))^2)
  exact congrArg₂ (·+·) hlin hquad

theorem aggregate_energy_le (g : Mode → Label → Category)
    (B : Layer × (Mode → Label) → ℝ) (horizon : ℝ) (δ : Category → ℝ) :
    energy Prod.snd horizon δ (counts g) (aggregate g B) ≤
      labeledEnergy horizon (fun t i => δ (g t i)) B := by
  apply iSup_le
  intro x
  rw [aggregate_objective]
  exact le_iSup_of_le (pull g x) le_rfl

omit [Fintype Mode] [Fintype Label] [Fintype Layer] [DecidableEq Mode] [DecidableEq Category] in
theorem margin_test {Cell : Type*} [Fintype Cell] (incidence : Cell → Mode → Category)
    (layer : Cell → Layer) (β : Weights Cell) (l : Layer) (t : Mode) (f : Category → ℝ) :
    (∑ c, margin incidence layer β l t c*f c)=
      ∑ e, if layer e=l then β e*f (incidence e t) else 0 := by
  classical
  simp only [margin,Finset.sum_mul,ite_mul,zero_mul]
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro e _
  by_cases hl : layer e=l <;> simp [hl]

theorem aggregate_margin_test (g : Mode → Label → Category)
    (B : Layer × (Mode → Label) → ℝ) (l : Layer) (t : Mode) (f : Category → ℝ) :
    (∑ c, margin Prod.snd Prod.fst (aggregate g B) l t c*f c)=
      ∑ i, labeledMargin B l t i*f (g t i) := by
  classical
  rw [margin_test]
  unfold labeledMargin
  rw [margin_test]
  have h := aggregate_test g B (fun e => if e.1=l then f (e.2 t) else 0)
  change (∑ e, aggregate g B e*(if e.1=l then f (e.2 t) else 0))=
    ∑ z, B z*(if z.1=l then f (g t (z.2 t)) else 0) at h
  simpa only [mul_ite,mul_zero] using h

theorem aggregate_margin (g : Mode → Label → Category)
    (B : Layer × (Mode → Label) → ℝ) (l : Layer) (t : Mode) (c : Category) :
    margin Prod.snd Prod.fst (aggregate g B) l t c=
      ∑ i ∈ Partitions.fiber (g t) c, labeledMargin B l t i := by
  have h := aggregate_margin_test g B l t (fun a => if a=c then 1 else 0)
  simpa [Partitions.fiber,Finset.sum_filter,mul_ite] using h

theorem aggregate_feasible {u : Layer → Category → ℝ}
    {allowed : Layer × (Mode → Category) → Prop} {g : Mode → Label → Category}
    {B : Layer × (Mode → Label) → ℝ} (hB : LabeledFeasible u allowed g B) :
    Feasible Prod.snd Prod.fst u allowed (counts g) (aggregate g B) := by
  classical
  refine ⟨fun t c => Partitions.count_nonneg (g t) c,?_,?_,?_⟩
  · intro e
    exact Finset.sum_nonneg (fun z _ => by
      split_ifs
      · exact hB.1 z
      · exact le_rfl)
  · intro e he
    apply Finset.sum_eq_zero
    intro z _
    split_ifs with hz
    · exact hB.2.1 z (by simpa only [hz] using he)
    · exact rfl
  · intro l t c
    rw [aggregate_margin]
    simp only [hB.2.2]
    calc
      _ = ∑ i ∈ Partitions.fiber (g t) c, u l c := by
        apply Finset.sum_congr rfl
        intro i hi
        rw [(Finset.mem_filter.mp hi).2]
      _ = counts g t c*u l c := by simp [counts,Partitions.count]

omit [DecidableEq Layer] in
theorem labeled_objective_zero (horizon : ℝ) (δ : Population Mode Label)
    (B : Layer × (Mode → Label) → ℝ) : labeledObjective horizon δ B 0=0 := by
  simp [labeledObjective]

omit [DecidableEq Layer] in
theorem labeled_energy_nonneg (horizon : ℝ) (δ : Population Mode Label)
    (B : Layer × (Mode → Label) → ℝ) : 0 ≤ labeledEnergy horizon δ B := by
  have h := le_iSup (fun p : Population Mode Label => (labeledObjective horizon δ B p : EReal)) 0
  simpa only [labeledEnergy,labeled_objective_zero,EReal.coe_zero] using h

end DegreeSix.GeneralPopulation.Labeled
