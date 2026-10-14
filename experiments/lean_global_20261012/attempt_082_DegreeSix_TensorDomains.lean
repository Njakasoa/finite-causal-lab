import DegreeSix.TensorContinuity
import Mathlib.Data.Set.Finite.Lemmas

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators
open DegreeSix.Coupling

def coordinate (e : Cell) (t : Fin 3) : Labels := ![e.1,e.2.1,e.2.2] t
def mass (A : RealTensor) : ℝ := ∑ e, A e
def margin (A : RealTensor) (t : Fin 3) (i : Labels) : ℝ :=
  ∑ e, if coordinate e t=i then A e else 0
def naturalMargin (A : IntegerTensor) (t : Fin 3) (i : Labels) : ℕ :=
  ∑ e, if coordinate e t=i then A e else 0
def castTensor (A : IntegerTensor) : RealTensor := fun e => (A e : ℝ)

def integerDomain (q : ℕ) : Set IntegerTensor := {A | (∑ e, A e)=16*q+10}

/-- Cells are real, while all one-index margins remain integers. The finite
    bound on each margin follows from the fixed total mass, as proved below. -/
def relaxedDomain (q : ℕ) : Set RealTensor :=
  {A | (∀ e, 0≤A e) ∧ mass A=((16*q+10 : ℕ) : ℝ) ∧
    ∀ t i, ∃ d : Fin (16*q+11), margin A t i=(d.val : ℝ)}

theorem mass_continuous : Continuous mass := by unfold mass; fun_prop

theorem margin_continuous (t : Fin 3) (i : Labels) : Continuous (fun A => margin A t i) := by
  unfold margin
  apply continuous_finset_sum
  intro e _
  by_cases h : coordinate e t=i
  · simp only [h,ite_true]
    exact continuous_apply e
  · simp only [h,ite_false]
    exact continuous_const

theorem margin_bounds {A : RealTensor} (hA : ∀ e, 0≤A e) (t : Fin 3) (i : Labels) :
    0≤margin A t i ∧ margin A t i≤mass A := by
  constructor
  · exact Finset.sum_nonneg (fun e _ => by split <;> simp_all only [le_refl])
  · apply Finset.sum_le_sum
    intro e _
    split <;> simp_all only [le_refl]

theorem sum_margins (A : RealTensor) (t : Fin 3) : (∑ i, margin A t i)=mass A := by
  unfold margin mass
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro e _
  simp

theorem cast_tensor_mass (A : IntegerTensor) : mass (castTensor A)=((∑ e, A e : ℕ) : ℝ) := by
  simp only [mass,castTensor,Nat.cast_sum]

theorem cast_tensor_margin (A : IntegerTensor) (t : Fin 3) (i : Labels) :
    margin (castTensor A) t i=(naturalMargin A t i : ℝ) := by
  simp only [margin,naturalMargin,castTensor,Nat.cast_sum,Nat.cast_ite,Nat.cast_zero]

theorem natural_margin_le (A : IntegerTensor) (t : Fin 3) (i : Labels) :
    naturalMargin A t i≤∑ e, A e := by
  apply Finset.sum_le_sum
  intro e _
  split <;> simp

theorem integer_entry_le {q : ℕ} {A : IntegerTensor} (hA : A∈integerDomain q) (e : Cell) :
    A e≤16*q+10 := by
  rw [← hA]
  exact Finset.single_le_sum (fun _ _ => Nat.zero_le _) (Finset.mem_univ e)

theorem integer_domain_finite (q : ℕ) : (integerDomain q).Finite := by
  apply (Set.finite_range (fun B : Cell → Fin (16*q+11) => fun e => (B e).val)).subset
  intro A hA
  refine ⟨fun e => ⟨A e,?_⟩,rfl⟩
  have h := integer_entry_le hA e
  omega

def spikeTensor (q : ℕ) : IntegerTensor := fun e => if e=(0,0,0) then 16*q+10 else 0

theorem spike_tensor_mem (q : ℕ) : spikeTensor q∈integerDomain q := by
  simp [integerDomain,spikeTensor]

theorem integer_domain_nonempty (q : ℕ) : (integerDomain q).Nonempty :=
  ⟨spikeTensor q,spike_tensor_mem q⟩

theorem cast_integer_mem_relaxed {q : ℕ} {A : IntegerTensor} (hA : A∈integerDomain q) :
    castTensor A∈relaxedDomain q := by
  refine ⟨fun e => Nat.cast_nonneg _,?_,?_⟩
  · rw [cast_tensor_mass,hA]
  · intro t i
    have h := natural_margin_le A t i
    rw [hA] at h
    exact ⟨⟨naturalMargin A t i,by omega⟩,cast_tensor_margin A t i⟩

theorem relaxed_domain_nonempty (q : ℕ) : (relaxedDomain q).Nonempty :=
  ⟨castTensor (spikeTensor q),cast_integer_mem_relaxed (spike_tensor_mem q)⟩

theorem relaxed_iff_integer_margins (q : ℕ) (A : RealTensor) :
    A∈relaxedDomain q ↔ (∀ e, 0≤A e) ∧ mass A=((16*q+10 : ℕ) : ℝ) ∧
      ∀ t i, ∃ d : ℕ, margin A t i=(d : ℝ) := by
  constructor
  · rintro ⟨hp,hm,hi⟩
    exact ⟨hp,hm,fun t i => let ⟨d,hd⟩ := hi t i; ⟨d.val,hd⟩⟩
  · rintro ⟨hp,hm,hi⟩
    refine ⟨hp,hm,fun t i => ?_⟩
    obtain ⟨d,hd⟩ := hi t i
    have hb := (margin_bounds hp t i).2
    rw [hm,hd] at hb
    have hn : d≤16*q+10 := by exact_mod_cast hb
    exact ⟨⟨d,by omega⟩,hd⟩

theorem relaxed_domain_closed (q : ℕ) : IsClosed (relaxedDomain q) := by
  unfold relaxedDomain
  simp only [Set.ofPred_and,Set.ofPred_forall,Set.ofPred_exists]
  refine (isClosed_iInter (fun e => isClosed_le continuous_const (by fun_prop))).inter
    ((isClosed_eq mass_continuous continuous_const).inter ?_)
  exact isClosed_iInter (fun t => isClosed_iInter (fun i =>
    isClosed_iUnion_of_finite (fun _ => isClosed_eq (margin_continuous t i) continuous_const)))

theorem relaxed_domain_compact (q : ℕ) : IsCompact (relaxedDomain q) := by
  apply (isCompact_Icc (a := (0 : RealTensor))
    (b := (fun _ => ((16*q+10 : ℕ) : ℝ)))).of_isClosed_subset (relaxed_domain_closed q)
  intro A hA
  refine ⟨hA.1,fun e => ?_⟩
  rw [← hA.2.1]
  exact Finset.single_le_sum (fun e _ => hA.1 e) (Finset.mem_univ e)

end DegreeSix.Tensor
