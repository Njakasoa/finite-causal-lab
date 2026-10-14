import DegreeSix.ScalarParameter

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators
open DegreeSix.Coupling

def naturalPlanLayer (A : IntegerPlan) (l : Fin 2) (e : Cell) : ℕ :=
  (A.map fun c => if l=c.layer ∧ e.1=c.vertex 0 ∧ e.2.1=c.vertex 1 ∧ e.2.2=c.vertex 2
    then c.mass else 0).sum

def integerTensorOfPlan (A : IntegerPlan) : IntegerTensor := fun e => ∑ l, naturalPlanLayer A l e

def mergedTensor (B : Weights) : RealTensor := fun e => ∑ l, B l e.1 e.2.1 e.2.2

theorem natural_plan_layer_cast (A : IntegerPlan) (l : Fin 2) (e : Cell) :
    (naturalPlanLayer A l e : ℝ)=planTensor A l e.1 e.2.1 e.2.2 := by
  simp [naturalPlanLayer,planTensor,atom,Function.comp_def,apply_ite]

theorem cast_tensor_of_plan (A : IntegerPlan) :
    castTensor (integerTensorOfPlan A)=mergedTensor (planTensor A) := by
  funext e
  simp only [castTensor,integerTensorOfPlan,Nat.cast_sum,natural_plan_layer_cast,mergedTensor]

theorem merged_tensor_margin (B : Weights) (t : Fin 3) (i : Labels) :
    margin (mergedTensor B) t i=Coupling.margin B 0 t i+Coupling.margin B 1 t i := by
  fin_cases t <;> simp [margin,mergedTensor,Fintype.sum_prod_type,coordinate,Coupling.margin,
    Fin.sum_univ_two,Finset.sum_add_distrib,Finset.sum_ite_irrel]

theorem merged_tensor_mass (q : ℝ) (B : Weights)
    (hB : ∀ t i, Coupling.margin B 0 t i+Coupling.margin B 1 t i=q+highIndicator t i) :
    mass (mergedTensor B)=16*q+10 := by
  rw [← sum_margins (mergedTensor B) 0]
  simp only [merged_tensor_margin,hB,Finset.sum_add_distrib,
    DegreeSix.Balancing.high_indicator_real_sum,Finset.sum_const,Finset.card_univ,
    Fintype.card_fin,nsmul_eq_mul,Nat.cast_ofNat]

theorem realized_plan_mem_integer_domain (q : ℕ) (δ : Potential) (A : IntegerPlan)
    (hA : RealizesProfile q δ A) : integerTensorOfPlan A∈integerDomain q := by
  have ht (t : Fin 3) (i : Labels) :
      Coupling.margin (planTensor A) 0 t i+Coupling.margin (planTensor A) 1 t i=
        (q : ℝ)+highIndicator t i := by
    rw [planTensor_margin,planTensor_margin,← Nat.cast_add,hA.2.2,Nat.cast_add]
  have hm := merged_tensor_mass q (planTensor A) ht
  rw [← cast_tensor_of_plan,cast_tensor_mass] at hm
  change (∑ e, integerTensorOfPlan A e)=16*q+10
  exact_mod_cast hm

theorem canonical_plan_mem_integer_domain (k : ℕ) :
    integerTensorOfPlan (canonicalPlan k)∈integerDomain (97+45*k) :=
  realized_plan_mem_integer_domain _ charge _ (canonical_realizable k)

/-- The preexisting CP construction is connected to the actual integer
    minimum, not merely to a separate layer-count certificate. -/
theorem integer_minimum_upper_plan (q : ℕ) (δ : Potential) (A : IntegerPlan)
    (hA : RealizesProfile q δ A) : integerMinimum q≤norm (mergedTensor (planTensor A)) := by
  rw [← cast_tensor_of_plan]
  exact integer_minimum_le q (realized_plan_mem_integer_domain q δ A hA)

end DegreeSix.Tensor
