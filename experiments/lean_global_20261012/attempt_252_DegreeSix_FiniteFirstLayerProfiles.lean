import DegreeSix.FirstLayerStability
import Mathlib.Data.Fintype.Pi

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators
open DegreeSix.Coupling

def scaledFirstLayerProfile (q : ℕ) (A : IntegerTensor) : Fin 3 × Labels → ℤ :=
  fun v => 45*(naturalMargin (splitCentralNatural A 0) v.1 v.2 : ℤ)-
    (if highIndicator v.1 v.2=0 then 10*(q : ℤ)-50 else 3*(q : ℤ)-15)

def boundedFirstLayerIntegerFamily (K : ℝ) : Set (Fin 3 × Labels → ℤ) :=
  {z | ∀ v, (z v : ℝ)^2 ≤ 2025*firstLayerSquareBound K}

def firstLayerProfileFamily (K : ℝ) : Set Potential :=
  (fun z : Fin 3 × Labels → ℤ => fun r i => (z (r,i) : ℝ)/45) '' boundedFirstLayerIntegerFamily K

/-- The grid is exact for every q; no congruence or floating rounding is used. -/
theorem scaled_first_layer_profile_cast (q : ℕ) (A : IntegerTensor) (r : Fin 3) (i : Labels) :
    (scaledFirstLayerProfile q A (r,i) : ℝ)=45*firstLayerProfile q A r i := by
  unfold scaledFirstLayerProfile firstLayerProfile
  rw [split_central_margin_cast]
  generalize naturalMargin (splitCentralNatural A 0) r i=n
  unfold relaxedDegree highIndicator
  by_cases h : (category r i).val<2
  · simp only [h,ite_true,Int.cast_sub,Int.cast_mul,Int.cast_ofNat,Int.cast_natCast]
    norm_num
    ring
  · simp only [h,ite_false,Int.cast_sub,Int.cast_mul,Int.cast_ofNat,Int.cast_natCast]
    norm_num
    ring

theorem bounded_first_layer_integer_family_finite (K : ℝ) :
    (boundedFirstLayerIntegerFamily K).Finite := by
  obtain ⟨N,hN⟩ := exists_nat_gt (2025*firstLayerSquareBound K)
  apply (Set.Finite.pi' (fun _ : Fin 3 × Labels =>
    Set.finite_Icc (-((N : ℤ)+1)) ((N : ℤ)+1))).subset
  intro z hz v
  have hs : (z v : ℝ)^2 ≤ (N : ℝ) := (hz v).trans hN.le
  have hlo : -((N : ℝ)+1) ≤ (z v : ℝ) := by
    nlinarith only [hs,sq_nonneg ((z v : ℝ)+1/2)]
  have hhi : (z v : ℝ) ≤ (N : ℝ)+1 := by
    nlinarith only [hs,sq_nonneg ((z v : ℝ)-1/2)]
  constructor
  · exact_mod_cast hlo
  · exact_mod_cast hhi

theorem first_layer_profile_family_finite (K : ℝ) : (firstLayerProfileFamily K).Finite :=
  (bounded_first_layer_integer_family_finite K).image _

theorem first_layer_profile_family_mem (K : ℝ) (q : ℕ) (A : IntegerTensor)
    (hbound : ∀ r i, (firstLayerProfile q A r i)^2 ≤ firstLayerSquareBound K) :
    firstLayerProfile q A ∈ firstLayerProfileFamily K := by
  refine ⟨scaledFirstLayerProfile q A,?_,?_⟩
  · intro v
    rw [scaled_first_layer_profile_cast,mul_pow]
    norm_num
    exact hbound v.1 v.2
  · funext r i
    change (scaledFirstLayerProfile q A (r,i) : ℝ)/45=firstLayerProfile q A r i
    rw [scaled_first_layer_profile_cast]
    ring

/-- A single finite family independent of q contains the canonical first-layer
    profiles of all K/q^3 near integer tensors, including all zero cells. -/
theorem all_near_integer_finite_first_layer_profiles (K : ℝ) (hK : 0 ≤ K) :
    (firstLayerProfileFamily K).Finite ∧
    ∃ Q : ℕ, 48 ≤ Q ∧ ∀ q : ℕ, Q ≤ q → ∀ A : IntegerTensor,
      A ∈ integerDomain q → norm (castTensor A)-relaxedMinimum q ≤ K/(q : ℝ)^3 →
      ∃ π : TensorPermutations,
        permuteIntegerTensor π A ∈ integerDomain q ∧
        norm (castTensor (permuteIntegerTensor π A))=norm (castTensor A) ∧
        (∀ r i, naturalMargin (permuteIntegerTensor π A) r i=q+highIndicator r i) ∧
        (∀ e, ¬centralCell e → permuteIntegerTensor π A e=0) ∧
        firstLayerProfile q (permuteIntegerTensor π A) ∈ firstLayerProfileFamily K := by
  refine ⟨first_layer_profile_family_finite K,?_⟩
  obtain ⟨Q,hQ,h⟩ := near_integer_bounded_first_layer_profiles K hK
  refine ⟨Q,hQ,?_⟩
  intro q hq A hA hnear
  obtain ⟨π,hAp,hnorm,hd,hc,hbound⟩ := h q hq A hA hnear
  exact ⟨π,hAp,hnorm,hd,hc,first_layer_profile_family_mem K q _ hbound⟩

theorem all_integer_minimizers_finite_first_layer_profiles :
    (firstLayerProfileFamily integerGapConstant).Finite ∧
    ∃ Q : ℕ, 7200 ≤ Q ∧ ∀ q : ℕ, Q ≤ q → ∀ A : IntegerTensor,
      A ∈ integerDomain q → norm (castTensor A)=integerMinimum q →
      ∃ π : TensorPermutations,
        permuteIntegerTensor π A ∈ integerDomain q ∧
        norm (castTensor (permuteIntegerTensor π A))=norm (castTensor A) ∧
        (∀ r i, naturalMargin (permuteIntegerTensor π A) r i=q+highIndicator r i) ∧
        (∀ e, ¬centralCell e → permuteIntegerTensor π A e=0) ∧
        firstLayerProfile q (permuteIntegerTensor π A) ∈ firstLayerProfileFamily integerGapConstant := by
  obtain ⟨hf,Q,hQ,h⟩ := all_near_integer_finite_first_layer_profiles integerGapConstant
    (by norm_num [integerGapConstant,normGapConstant])
  refine ⟨hf,max Q 7200,le_max_right _ _,?_⟩
  intro q hq A hA hmin
  apply h q ((le_max_left _ _).trans hq) A hA
  rw [hmin]
  exact (integer_norm_gap_upper q ((le_max_right _ _).trans hq)).2

end DegreeSix.Tensor
