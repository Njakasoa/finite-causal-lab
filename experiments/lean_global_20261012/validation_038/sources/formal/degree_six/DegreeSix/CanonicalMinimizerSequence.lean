import DegreeSix.FiniteFirstLayerProfiles

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped Classical
open DegreeSix.Coupling Filter

/-- True minimizers are chosen first, then the proved norm-preserving
    permutations put them in canonical form. No balance is assumed. -/
theorem canonical_minimizer_sequence (q : ℕ → ℕ) (hq : Tendsto q atTop atTop) :
    ∃ A : ℕ → IntegerTensor,
      (∀ n, A n ∈ integerDomain (q n) ∧ norm (castTensor (A n))=integerMinimum (q n)) ∧
      ∀ᶠ n in atTop,
        (∀ r i, naturalMargin (A n) r i=q n+highIndicator r i) ∧
        (∀ e, ¬centralCell e → A n e=0) ∧
        firstLayerProfile (q n) (A n) ∈ firstLayerProfileFamily integerGapConstant := by
  obtain ⟨_,Q,_,h⟩ := all_integer_minimizers_finite_first_layer_profiles
  have hex : ∀ n : ℕ, ∃ A : IntegerTensor,
      A ∈ integerDomain (q n) ∧ norm (castTensor A)=integerMinimum (q n) ∧
      (Q ≤ q n → (∀ r i, naturalMargin A r i=q n+highIndicator r i) ∧
        (∀ e, ¬centralCell e → A e=0) ∧
        firstLayerProfile (q n) A ∈ firstLayerProfileFamily integerGapConstant) := by
    intro n
    obtain ⟨A,hA,_,hmin⟩ := integer_minimum_attained (q n)
    by_cases hn : Q ≤ q n
    · obtain ⟨π,hAp,hnorm,hd,hc,hp⟩ := h (q n) hn A hA hmin.symm
      exact ⟨permuteIntegerTensor π A,hAp,hnorm.trans hmin.symm,fun _ => ⟨hd,hc,hp⟩⟩
    · exact ⟨A,hA,hmin.symm,fun hh => (hn hh).elim⟩
  choose A hA hmin hstruct using hex
  refine ⟨A,fun n => ⟨hA n,hmin n⟩,?_⟩
  filter_upwards [hq.eventually (eventually_ge_atTop Q)] with n hn
  exact hstruct n hn

end DegreeSix.Tensor
