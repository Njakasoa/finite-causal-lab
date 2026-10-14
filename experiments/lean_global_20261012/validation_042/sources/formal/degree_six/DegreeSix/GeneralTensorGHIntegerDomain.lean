import DegreeSix.GeneralTensorRelaxedDomain

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators

/-- An entry of a natural tensor cannot exceed its total mass. No
balance or layer condition is imposed on the integer domain. -/
theorem integer_entry_le {m T q r : ℕ} {A : IntegerTensor m T}
    (hA : A ∈ integerDomain m T q r) (e : Cell m T) :
    A e ≤ m * q + r := by
  change (∑ e, A e) = m * q + r at hA
  rw [← hA]
  exact Finset.single_le_sum (fun _ _ => Nat.zero_le _) (Finset.mem_univ e)

/-- The integer competitors form a finite set, despite being represented as
functions into the unbounded natural numbers. -/
theorem integer_domain_finite (m T q r : ℕ) :
    (integerDomain m T q r).Finite := by
  classical
  apply (Set.finite_range
    (fun B : Cell m T → Fin (m * q + r + 1) =>
      fun e => (B e).val)).subset
  intro A hA
  refine ⟨fun e => ⟨A e, ?_⟩, rfl⟩
  have h := integer_entry_le hA e
  omega

/-- A single occupied cell supplies a competitor for every positive label
count and every mass; its margins need not be balanced. -/
theorem integer_domain_nonempty {m T q r : ℕ} (hm : 0 < m) :
    (integerDomain m T q r).Nonempty := by
  let i₀ : Fin m := ⟨0, hm⟩
  exact ⟨spikeTensor (T := T) q r i₀, spike_tensor_mem q r i₀⟩

/-- True minimum of the same independent-mode tensor norm, restricted only
to natural entries and the prescribed total mass. -/
def integerMinimum (m T q r : ℕ) : ℝ :=
  sInf ((fun A : IntegerTensor m T => norm (integerToReal A)) ''
    integerDomain m T q r)

theorem integer_minimum_attained {m T q r : ℕ} (hm : 0 < m) :
    ∃ A : IntegerTensor m T,
      A ∈ integerDomain m T q r ∧
      (∀ B : IntegerTensor m T, B ∈ integerDomain m T q r →
        norm (integerToReal A) ≤ norm (integerToReal B)) ∧
      integerMinimum m T q r = norm (integerToReal A) := by
  obtain ⟨A, hA, hmin⟩ := Set.exists_min_image (integerDomain m T q r)
    (fun A : IntegerTensor m T => norm (integerToReal A))
    (integer_domain_finite m T q r) (integer_domain_nonempty hm)
  have hg : IsLeast
      ((fun A : IntegerTensor m T => norm (integerToReal A)) ''
        integerDomain m T q r) (norm (integerToReal A)) := by
    refine ⟨Set.mem_image_of_mem _ hA, ?_⟩
    rintro v ⟨B, hB, rfl⟩
    exact hmin B hB
  exact ⟨A, hA, hmin, hg.csInf_eq⟩

theorem integer_minimum_le {m T q r : ℕ} (hm : 0 < m)
    {A : IntegerTensor m T} (hA : A ∈ integerDomain m T q r) :
    integerMinimum m T q r ≤ norm (integerToReal A) := by
  obtain ⟨B, hB, hmin, he⟩ := integer_minimum_attained hm
  rw [he]
  exact hmin A hA

theorem relaxed_le_integer {m T q r : ℕ}
    (hm : 0 < m) (hT : 0 < T) :
    relaxedMinimum m T q r ≤ integerMinimum m T q r := by
  obtain ⟨A, hA, _, he⟩ := integer_minimum_attained hm
  rw [he]
  exact relaxed_minimum_le hm hT (cast_integer_mem_relaxed hA)

theorem integer_gap_nonnegative {m T q r : ℕ}
    (hm : 0 < m) (hT : 0 < T) :
    0 ≤ integerMinimum m T q r - relaxedMinimum m T q r := by
  exact sub_nonneg.mpr (relaxed_le_integer hm hT)

/-- Equality of integer and relaxed values is equivalent to the existence
of an integer tensor that realizes the relaxed value. -/
theorem integer_minimum_eq_relaxed_iff {m T q r : ℕ}
    (hm : 0 < m) (hT : 0 < T) :
    integerMinimum m T q r = relaxedMinimum m T q r ↔
      ∃ A : IntegerTensor m T, A ∈ integerDomain m T q r ∧
        norm (integerToReal A) = relaxedMinimum m T q r := by
  constructor
  · intro heq
    obtain ⟨A, hA, _, hmin⟩ := integer_minimum_attained hm
    exact ⟨A, hA, by rw [← hmin, heq]⟩
  · rintro ⟨A, hA, heq⟩
    have hi := integer_minimum_le hm hA
    rw [heq] at hi
    exact le_antisymm hi (relaxed_le_integer hm hT)

/-- A finite integer domain has a strictly larger minimum whenever none
of its members realizes the relaxed value. This is the generic strict-gap
bridge, before any GH.5 divisibility criterion is supplied. -/
theorem integer_gap_pos_of_no_relaxed_equality {m T q r : ℕ}
    (hm : 0 < m) (hT : 0 < T)
    (hno : ∀ A : IntegerTensor m T, A ∈ integerDomain m T q r →
      norm (integerToReal A) ≠ relaxedMinimum m T q r) :
    0 < integerMinimum m T q r - relaxedMinimum m T q r := by
  obtain ⟨A, hA, _, he⟩ := integer_minimum_attained hm
  have hle := relaxed_minimum_le hm hT (cast_integer_mem_relaxed hA)
  have hne := hno A hA
  rw [he]
  exact sub_pos.mpr (lt_of_le_of_ne hle (Ne.symm hne))

end DegreeSix.GeneralTensor
