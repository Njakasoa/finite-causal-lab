import DegreeSix.NearIndividualBalance
import Mathlib.Logic.Equiv.Set

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators
open DegreeSix.Coupling

theorem canonical_high_type_counts (r : Fin 3) :
    (Finset.univ.filter (fun i => highIndicator r i=0)).card=6 ∧
      (Finset.univ.filter (fun i => highIndicator r i=1)).card=10 := by
  fin_cases r <;> decide +kernel

/-- Equal finite fiber counts construct an actual independent permutation
    in each mode. Its direction is canonical labels -> original labels. -/
theorem exists_canonical_group_permutations (σ : HighTypes) (hσ : ∀ r i, σ r i ≤ 1)
    (hcounts : ∀ r, (Finset.univ.filter (fun i => σ r i=0)).card=6 ∧
      (Finset.univ.filter (fun i => σ r i=1)).card=10) :
    ∃ π : TensorPermutations, ∀ r i, σ r (π r i)=highIndicator r i := by
  classical
  have hc (r : Fin 3) (n : ℕ) : Fintype.card {i : Labels // highIndicator r i=n}=
      Fintype.card {i : Labels // σ r i=n} := by
    rw [Fintype.card_subtype,Fintype.card_subtype]
    by_cases h0 : n=0
    · subst n
      rw [(canonical_high_type_counts r).1,(hcounts r).1]
    · by_cases h1 : n=1
      · subst n
        rw [(canonical_high_type_counts r).2,(hcounts r).2]
      · have he1 : Finset.univ.filter (fun i => highIndicator r i=n)=∅ := by
          apply Finset.eq_empty_iff_forall_not_mem.mpr
          intro i hi
          have hh := (Finset.mem_filter.mp hi).2
          have hb := high_indicator_binary r i
          omega
        have he2 : Finset.univ.filter (fun i => σ r i=n)=∅ := by
          apply Finset.eq_empty_iff_forall_not_mem.mpr
          intro i hi
          have hh := (Finset.mem_filter.mp hi).2
          have hb := hσ r i
          omega
        rw [he1,he2]
  let e (r : Fin 3) (n : ℕ) : {i : Labels // highIndicator r i=n} ≃ {i : Labels // σ r i=n} :=
    Fintype.equivOfCardEq (hc r n)
  let π : TensorPermutations := fun r => (Equiv.sigmaFiberEquiv (highIndicator r)).symm.trans
    ((Equiv.sigmaCongrRight (e r)).trans (Equiv.sigmaFiberEquiv (σ r)))
  refine ⟨π,fun r i => ?_⟩
  exact (e r (highIndicator r i) ⟨i,rfl⟩).property

def permuteIntegerTensor (π : TensorPermutations) (A : IntegerTensor) : IntegerTensor :=
  fun e => A (π 0 e.1,π 1 e.2.1,π 2 e.2.2)

theorem cast_permute_integer (π : TensorPermutations) (A : IntegerTensor) :
    castTensor (permuteIntegerTensor π A)=permuteTensor π (castTensor A) := rfl

theorem natural_margin_permute_integer (π : TensorPermutations) (A : IntegerTensor)
    (r : Fin 3) (i : Labels) :
    naturalMargin (permuteIntegerTensor π A) r i=naturalMargin A r (π r i) := by
  have h := margin_permute π (castTensor A) r i
  rw [← cast_permute_integer,cast_tensor_margin,cast_tensor_margin] at h
  exact_mod_cast h

theorem integer_domain_permute (π : TensorPermutations) (q : ℕ)
    (A : IntegerTensor) (hA : A ∈ integerDomain q) : permuteIntegerTensor π A ∈ integerDomain q := by
  have h := mass_permute π (castTensor A)
  rw [← cast_permute_integer,cast_tensor_mass,cast_tensor_mass,hA] at h
  exact_mod_cast h

theorem integer_norm_permute (π : TensorPermutations) (A : IntegerTensor) :
    norm (castTensor (permuteIntegerTensor π A))=norm (castTensor A) := by
  rw [cast_permute_integer,norm_permute]

theorem central_type_permute (σ : HighTypes) (π : TensorPermutations)
    (hπ : ∀ r i, σ r (π r i)=highIndicator r i) (e : Cell) :
    centralTypesCell σ (π 0 e.1,π 1 e.2.1,π 2 e.2.2) ↔ centralCell e := by
  unfold centralTypesCell cellHigh centralCell
  simp only [hπ]
  omega

/-- All near tensors admit a canonical, norm-preserving relabeling which
    is central and has the exact individual total margins q+highIndicator. -/
theorem near_integer_canonical_central_balance (K : ℝ) (hK : 0 ≤ K) :
    ∃ Q : ℕ, 48 ≤ Q ∧ ∀ q : ℕ, Q ≤ q → ∀ A : IntegerTensor,
      A ∈ integerDomain q → norm (castTensor A)-relaxedMinimum q ≤ K/(q : ℝ)^3 →
      ∃ π : TensorPermutations,
        permuteIntegerTensor π A ∈ integerDomain q ∧
        norm (castTensor (permuteIntegerTensor π A))=norm (castTensor A) ∧
        (∀ r i, naturalMargin (permuteIntegerTensor π A) r i=q+highIndicator r i) ∧
        (∀ e, ¬centralCell e → permuteIntegerTensor π A e=0) := by
  obtain ⟨Q,hQ,h⟩ := near_integer_balanced_central_groups K hK
  refine ⟨Q,hQ,?_⟩
  intro q hq A hA hnear
  obtain ⟨σ,hσ,_,hcounts,hb,hc⟩ := h q hq A hA hnear
  obtain ⟨π,hπ⟩ := exists_canonical_group_permutations σ hσ hcounts
  refine ⟨π,integer_domain_permute π q A hA,integer_norm_permute π A,?_,?_⟩
  · intro r i
    rw [natural_margin_permute_integer,hb,hπ]
  · intro e he
    exact hc _ (fun hh => he ((central_type_permute σ π hπ e).mp hh))

theorem integer_minimizer_canonical_central_balance :
    ∃ Q : ℕ, 7200 ≤ Q ∧ ∀ q : ℕ, Q ≤ q → ∀ A : IntegerTensor,
      A ∈ integerDomain q → norm (castTensor A)=integerMinimum q →
      ∃ π : TensorPermutations,
        permuteIntegerTensor π A ∈ integerDomain q ∧
        norm (castTensor (permuteIntegerTensor π A))=norm (castTensor A) ∧
        (∀ r i, naturalMargin (permuteIntegerTensor π A) r i=q+highIndicator r i) ∧
        (∀ e, ¬centralCell e → permuteIntegerTensor π A e=0) := by
  obtain ⟨Q,hQ,h⟩ := near_integer_canonical_central_balance integerGapConstant
    (by norm_num [integerGapConstant,normGapConstant])
  refine ⟨max Q 7200,le_max_right _ _,?_⟩
  intro q hq A hA hmin
  apply h q ((le_max_left _ _).trans hq) A hA
  rw [hmin]
  exact (integer_norm_gap_upper q ((le_max_right _ _).trans hq)).2

end DegreeSix.Tensor
