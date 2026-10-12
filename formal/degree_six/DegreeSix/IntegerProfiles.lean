import DegreeSix.IntegerData

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Coupling

def relaxedDegree (q : ℝ) (t : Fin 3) (i : Labels) : ℝ :=
  if (category t i).val<2 then (2*q-10)/9 else (q-5)/15

/-- A concrete integer tensor with central support, the prescribed first-layer
    profile, and all total margins. No asymptotic or optimality hypothesis. -/
def RealizesProfile (q : ℕ) (δ : Potential) (A : IntegerPlan) : Prop :=
  centralPlan A ∧
  (∀ t i, (integerMargin A 0 t i : ℝ)=relaxedDegree q t i+δ t i) ∧
  (∀ t i, integerMargin A 0 t i+integerMargin A 1 t i=q+highIndicator t i)

def canonicalPlan (k : ℕ) : IntegerPlan := seedPlan++scalePlan k incrementPlan

theorem canonicalPlan_supported (k : ℕ) : centralPlan (canonicalPlan k) :=
  centralPlan_append seed_supported (centralPlan_scale k increment_supported)

theorem canonicalPlan_first_margin (k : ℕ) (t : Fin 3) (i : Labels) :
    (integerMargin (canonicalPlan k) 0 t i : ℝ)=
      relaxedDegree (97+45*k) t i+charge t i := by
  simp only [canonicalPlan,integerMargin_append,integerMargin_scale,
    seed_margins,increment_margins,ite_true,Nat.cast_add,Nat.cast_mul]
  unfold seedLower incrementLower relaxedDegree charge
  generalize category t i=c
  fin_cases c <;> norm_num [categoryCharge] <;> ring

theorem canonicalPlan_total_margin (k : ℕ) (t : Fin 3) (i : Labels) :
    integerMargin (canonicalPlan k) 0 t i+integerMargin (canonicalPlan k) 1 t i=
      97+45*k+highIndicator t i := by
  simp only [canonicalPlan,integerMargin_append,integerMargin_scale,
    seed_margins,increment_margins]
  norm_num only [Fin.zero_eta,Fin.isValue,ite_true,Fin.reduceEq,ite_false]
  calc
    _ = (seedLower t i+(97+highIndicator t i-seedLower t i))+
        k*(incrementLower t i+(45-incrementLower t i)) := by ring
    _ = _ := by
      rw [Nat.add_sub_of_le (seed_lower_le t i),Nat.add_sub_of_le (increment_lower_le t i)]
      ring

theorem canonical_realizable (k : ℕ) :
    RealizesProfile (97+45*k) charge (canonicalPlan k) := by
  refine ⟨canonicalPlan_supported k,?_,canonicalPlan_total_margin k⟩
  intro t i
  simpa only [Nat.cast_add,Nat.cast_mul,Nat.cast_ofNat] using canonicalPlan_first_margin k t i

/-- All sufficiently large q in the entire class, rather than a bounded grid. -/
theorem canonical_eventually_realizable (q : ℕ) (hq : 97 ≤ q) (hmod : q%45=7) :
    ∃ A : IntegerPlan, RealizesProfile q charge A := by
  have hq' : q=97+45*((q-97)/45) := by omega
  rw [hq']
  exact ⟨canonicalPlan ((q-97)/45),canonical_realizable _⟩

/-- The list certificate is connected to actual nonnegative, integral, labeled tensors. -/
theorem canonical_integer_tensor (k : ℕ) :
    ∃ B : Weights,
      (∀ l i j r, ∃ n : ℕ, B l i j r=(n : ℝ)) ∧
      (∀ l i j r, 0≤B l i j r) ∧
      (∀ l i j r, ¬allowed l i j r → B l i j r=0) ∧
      (∀ t i, margin B 0 t i=relaxedDegree (97+45*k) t i+charge t i) ∧
      (∀ t i, margin B 0 t i+margin B 1 t i=97+45*(k : ℝ)+highIndicator t i) := by
  refine ⟨planTensor (canonicalPlan k),planTensor_integral _,planTensor_nonneg _,
    planTensor_supported (canonicalPlan_supported k),?_,?_⟩
  · intro t i
    exact (planTensor_margin _ _ _ _).trans (canonicalPlan_first_margin k t i)
  · intro t i
    rw [planTensor_margin,planTensor_margin,← Nat.cast_add,canonicalPlan_total_margin]
    push_cast
    ring

end DegreeSix.Coupling
