import DegreeSix.ProfileComparison

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000
set_option maxRecDepth 8192

namespace DegreeSix.Coupling
open scoped BigOperators

def uniformCategory (l : Fin 2) (i j k : Fin 4) : ℝ :=
  if i.val/2+j.val/2+k.val/2=l.val+1 then (if l=0 then 1/540 else 7/900) else 0

def uniformCoupling : Weights := liftWeights uniformCategory

theorem uniform_nonneg (l : Fin 2) (i j k : Labels) : 0≤uniformCoupling l i j k := by
  unfold uniformCoupling liftWeights uniformCategory
  split
  · split <;> norm_num
  · norm_num

theorem uniform_supported (l : Fin 2) (i j k : Labels) (h : ¬allowed l i j k) :
    uniformCoupling l i j k=0 := by
  simp only [uniformCoupling,liftWeights,uniformCategory,
    show ¬((category 0 i).val/2+(category 1 j).val/2+(category 2 k).val/2=l.val+1) from h,
    ↓reduceIte]

theorem uniform_margins (l : Fin 2) (t : Fin 3) (i : Labels) :
    margin uniformCoupling l t i=target l t i := by
  rw [uniformCoupling,lift_margin]
  change categoryMargin uniformCategory l t (category t i)=categoryTarget l (category t i)
  generalize category t i=c
  fin_cases l <;> fin_cases t <;> fin_cases c <;>
    norm_num [categoryMargin,uniformCategory,categoryAllowed,population,
      Fin.sum_univ_succ,categoryTarget]

theorem uniform_feasible : Feasible uniformCoupling :=
  ⟨uniform_nonneg,uniform_supported,uniform_margins⟩

theorem uniform_positive (l : Fin 2) (i j k : Labels) (h : allowed l i j k) :
    0<uniformCoupling l i j k := by
  unfold uniformCoupling liftWeights uniformCategory
  have hc : (category 0 i).val/2+(category 1 j).val/2+(category 2 k).val/2=l.val+1 := h
  rw [ite_eq_left hc]
  split <;> norm_num

/-- The period 2700 clears both positive uniform layer masses exactly. -/
theorem uniform_integer_increment (l : Fin 2) (i j k : Labels) (h : allowed l i j k) :
    2700*uniformCoupling l i j k=if l=0 then 5 else 21 := by
  unfold uniformCoupling liftWeights uniformCategory
  have hc : (category 0 i).val/2+(category 1 j).val/2+(category 2 k).val/2=l.val+1 := h
  rw [ite_eq_left hc]
  split <;> norm_num

theorem quadratic_mix (a : ℝ) (B C : Weights) (p : Potential) :
    quadratic (mixWeights a B C) p=(1-a)*quadratic B p+a*quadratic C p := by
  unfold quadratic bilinear mixWeights
  simp only [add_mul,mul_assoc,total_add,total_smul]

theorem regularized_positive {B : Weights} (hB : Feasible B) {a : ℝ}
    (ha : 0<a) (ha' : a≤1) (l : Fin 2) (i j k : Labels) (h : allowed l i j k) :
    0<mixWeights a B uniformCoupling l i j k := by
  exact add_pos_of_nonneg_of_pos (mul_nonneg (sub_nonneg.mpr ha') (hB.1 l i j k))
    (mul_pos ha (uniform_positive l i j k h))

/-- Variational regularization inequality, proved directly from positivity of
    the auxiliary quadratic form. It requires no inverse on a singular face. -/
theorem regularized_bound {B : Weights} {δ : Potential} {R a : ℝ}
    (hR : EnergyBound B δ R) (ha : 0≤a) (ha' : a<1) :
    EnergyBound (mixWeights a B uniformCoupling) δ (R/(1-a)) := by
  intro p hp
  have hs : 0<1-a := sub_pos.mpr ha'
  have hq := quadratic_nonneg uniform_nonneg p
  have hR' := hR ((1-a) • p) (centered_smul _ hp)
  rw [objective,dot_smul_right,quadratic_smul] at hR'
  rw [le_div_iff₀ hs]
  unfold objective
  rw [quadratic_mix]
  nlinarith [mul_nonneg (mul_nonneg ha (le_of_lt hs)) hq]

theorem candidate_regularization {t : ℝ} (ht : t ∈ Set.Ioo lower upper)
    {a : ℝ} (ha : 0<a) (ha' : a<1) :
    Feasible (mixWeights a (candidate t) uniformCoupling) ∧
      (∀ l i j k, allowed l i j k → 0<mixWeights a (candidate t) uniformCoupling l i j k) ∧
      energy (mixWeights a (candidate t) uniformCoupling) charge≤
        ((pencilEnergy t/(1-a) : ℝ) : EReal) := by
  have hR : EnergyBound (candidate t) charge (pencilEnergy t) :=
    (bound_iff_energy_le _ _ _).mpr (le_of_eq (candidate_energy ht))
  exact ⟨feasible_mix (le_of_lt ha) (le_of_lt ha') (candidate_feasible ht) uniform_feasible,
    fun l i j k h => regularized_positive (candidate_feasible ht) ha (le_of_lt ha') l i j k h,
    (bound_iff_energy_le _ _ _).mp (regularized_bound hR (le_of_lt ha) ha')⟩

end DegreeSix.Coupling
