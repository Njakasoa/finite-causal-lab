import DegreeSix.TensorDomains

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open DegreeSix.Coupling

def integerMinimum (q : ℕ) : ℝ :=
  sInf ((fun A => norm (castTensor A)) '' integerDomain q)

def relaxedMinimum (q : ℕ) : ℝ := sInf (norm '' relaxedDomain q)

theorem integer_minimum_attained (q : ℕ) :
    ∃ A, A∈integerDomain q ∧
      (∀ B, B∈integerDomain q → norm (castTensor A)≤norm (castTensor B)) ∧
      integerMinimum q=norm (castTensor A) := by
  obtain ⟨A,hA,hmin⟩ := Set.exists_min_image (integerDomain q)
    (fun A => norm (castTensor A)) (integer_domain_finite q) (integer_domain_nonempty q)
  have hg : IsLeast ((fun A => norm (castTensor A)) '' integerDomain q)
      (norm (castTensor A)) := by
    refine ⟨Set.mem_image_of_mem _ hA,?_⟩
    rintro v ⟨B,hB,rfl⟩
    exact hmin B hB
  exact ⟨A,hA,hmin,hg.csInf_eq⟩

theorem relaxed_minimum_attained (q : ℕ) :
    ∃ A, A∈relaxedDomain q ∧ IsMinOn norm (relaxedDomain q) A ∧
      relaxedMinimum q=norm A := by
  obtain ⟨A,hA,hmin⟩ := (relaxed_domain_compact q).exists_isMinOn
    (relaxed_domain_nonempty q) norm_continuous.continuousOn
  have hg : IsLeast (norm '' relaxedDomain q) (norm A) := by
    refine ⟨Set.mem_image_of_mem _ hA,?_⟩
    rintro v ⟨B,hB,rfl⟩
    exact hmin hB
  exact ⟨A,hA,hmin,hg.csInf_eq⟩

theorem integer_minimum_le (q : ℕ) {A : IntegerTensor} (hA : A∈integerDomain q) :
    integerMinimum q≤norm (castTensor A) := by
  obtain ⟨B,hB,hmin,he⟩ := integer_minimum_attained q
  rw [he]
  exact hmin A hA

theorem relaxed_minimum_le (q : ℕ) {A : RealTensor} (hA : A∈relaxedDomain q) :
    relaxedMinimum q≤norm A := by
  obtain ⟨B,hB,hmin,he⟩ := relaxed_minimum_attained q
  rw [he]
  exact hmin hA

theorem relaxed_le_integer (q : ℕ) : relaxedMinimum q ≤ integerMinimum q := by
  obtain ⟨A,hA,_,he⟩ := integer_minimum_attained q
  rw [he]
  exact relaxed_minimum_le q (cast_integer_mem_relaxed hA)

theorem integer_minimum_nonnegative (q : ℕ) : 0 ≤ integerMinimum q := by
  obtain ⟨A,_,_,he⟩ := integer_minimum_attained q
  rw [he]
  exact norm_nonnegative (fun e => Nat.cast_nonneg _)

theorem relaxed_minimum_nonnegative (q : ℕ) : 0≤relaxedMinimum q := by
  obtain ⟨A,hA,_,he⟩ := relaxed_minimum_attained q
  rw [he]
  exact norm_nonnegative hA.1

end DegreeSix.Tensor
