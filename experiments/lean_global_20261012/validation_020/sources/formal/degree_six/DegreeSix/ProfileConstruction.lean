import DegreeSix.CentralIntegerConstruction
import DegreeSix.TensorPlanBridge

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Balancing
open scoped BigOperators
open DegreeSix.Coupling

/-- Sufficiency of the manuscript's explicit CP conditions for every profile
    in the D6 congruence class. No canonical-profile, large-q, symmetry, or
    strictly positive degree hypothesis is used. -/
theorem profile_conditions_realizable (k : ℕ) (δ : Potential)
    (hδ : ProfileConditions (45*k+7) δ) :
    ∃ A : IntegerPlan, RealizesProfile (45*k+7) δ A := by
  classical
  obtain ⟨D,hD,hrow,hhigh,hcharge⟩ := profile_conditions_degrees k δ hδ
  let d : Fin 2 → Fin 3 → Labels → ℕ := fun l t i =>
    if l=0 then D (t,i) else 45*k+7+(physicalSide t i).val-D (t,i)
  let N : Fin 2 → ℕ := fun l => if l=0 then 90*k+4 else 630*k+118
  have hdrow : ∀ l t, (∑ i, d l t i)=N l := by
    intro l t
    fin_cases l
    · exact hrow t
    · have hc := sum_natural_complements
        (fun i => 45*k+7+(physicalSide t i).val) (fun i => D (t,i))
        (fun i => hD (t,i))
      rw [physical_total_degree_sum,hrow] at hc
      change (∑ i, (45*k+7+(physicalSide t i).val-D (t,i)))=630*k+118
      omega
  have hlocal (t : Fin 3) :
      (∑ i, if physicalSide t i=1 then d 1 t i else 0)+
        (∑ i, if physicalSide t i=1 then D (t,i) else 0)=10*(45*k+7+1) := by
    rw [← physical_high_degree_sum (45*k+7) t,← Finset.sum_add_distrib]
    apply Finset.sum_congr rfl
    intro i _
    by_cases hi : physicalSide t i=1
    · simp only [hi,ite_true,d,Fin.reduceEq,ite_false]
      simpa only [hi] using Nat.sub_add_cancel (hD (t,i))
    · simp only [hi,ite_false,zero_add]
  have hdhigh : ∀ l, (∑ t, ∑ i, if physicalSide t i=1 then d l t i else 0)=
      (l.val+1)*N l := by
    intro l
    fin_cases l
    · simpa [d,N] using hhigh
    · have hh : (∑ t, ∑ i, if physicalSide t i=1 then d 1 t i else 0)+
          (∑ t, ∑ i, if physicalSide t i=1 then D (t,i) else 0)=30*(45*k+7+1) := by
        rw [← Finset.sum_add_distrib]
        simp only [hlocal,Fin.sum_univ_three]
        omega
      rw [hhigh] at hh
      change (∑ t, ∑ i, if physicalSide t i=1 then d 1 t i else 0)=2*(630*k+118)
      omega
  obtain ⟨A,hc,hm⟩ := exists_central_plan_with_margins N d hdrow hdhigh
  refine ⟨A,hc,?_,?_⟩
  · intro t i
    rw [hm]
    simp only [d,ite_true,Nat.cast_add,Nat.cast_mul,Nat.cast_ofNat]
    rw [← physical_reference_degree]
    have he := congrFun (congrFun hcharge t) i
    change (D (t,i) : ℝ)-referenceDegree k (physicalSide t i)=δ t i at he
    linarith
  · intro t i
    rw [hm,hm]
    change D (t,i)+(45*k+7+(physicalSide t i).val-D (t,i))=_
    rw [Nat.add_sub_of_le (hD (t,i)),physical_side_indicator]

/-- Exact equivalence, quantified over all real profiles, between the explicit
    CP conditions and existence of a genuine central integer plan. -/
theorem profile_conditions_iff_realizable (k : ℕ) (δ : Potential) :
    ProfileConditions (45*k+7) δ ↔ ∃ A : IntegerPlan, RealizesProfile (45*k+7) δ A := by
  constructor
  · exact profile_conditions_realizable k δ
  · rintro ⟨A,hA⟩
    exact realized_profile_conditions k δ A hA

theorem profile_conditions_iff_realizable_congruence (q : ℕ) (hq : q%45=7)
    (δ : Potential) : ProfileConditions q δ ↔ ∃ A : IntegerPlan, RealizesProfile q δ A := by
  have he : q=45*(q/45)+7 := by omega
  rw [he]
  exact profile_conditions_iff_realizable (q/45) δ

/-- The constructed CP plan belongs to the actual tensor integer domain;
    this is not a separate table of category counts. -/
theorem profile_conditions_integer_competitor (q : ℕ) (hq : q%45=7)
    (δ : Potential) (hδ : ProfileConditions q δ) :
    ∃ A : IntegerPlan, RealizesProfile q δ A ∧
      Tensor.integerTensorOfPlan A∈Tensor.integerDomain q ∧
      Tensor.integerMinimum q≤Tensor.norm (Tensor.mergedTensor (planTensor A)) := by
  obtain ⟨A,hA⟩ := (profile_conditions_iff_realizable_congruence q hq δ).mp hδ
  exact ⟨A,hA,Tensor.realized_plan_mem_integer_domain q δ A hA,
    Tensor.integer_minimum_upper_plan q δ A hA⟩

end DegreeSix.Balancing
