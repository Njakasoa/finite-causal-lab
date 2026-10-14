import DegreeSix.GeneralTensorGHIntegerDomain
import DegreeSix.GeneralTensorGHIntegerArithmetic
import DegreeSix.GeneralTensorGHIntegerConstruction

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor

/-- GH.5 for the actual integer competitors: exact relaxed attainment is
equivalent to the two divisibilities. Balance and layer support are not
assumptions on the tensor in the existential statement. -/
theorem finite_gh_integer_attainment_iff {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hq : 1 ≤ q)
    (hr : 0 < r) (hrm : r < m) :
    (∃ A : IntegerTensor m T, A ∈ integerDomain m T q r ∧
      norm (integerToReal A) = relaxedMinimum m T q r) ↔
      finiteGHIntegerCriterion m T r q := by
  constructor
  · rintro ⟨A, hA, heq⟩
    exact finite_gh_integer_attainment_necessary hm hT hq hr hrm A hA heq
  · rintro ⟨hhigh, hlow⟩
    exact finite_gh_integer_realization hm hT hq hr hrm hhigh hlow

/-- Equality of the genuine integer and real integer-margin minima has
exactly the GH.5 divisibility criterion. -/
theorem finite_gh_integer_minimum_eq_iff {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hq : 1 ≤ q)
    (hr : 0 < r) (hrm : r < m) :
    integerMinimum m T q r = relaxedMinimum m T q r ↔
      finiteGHIntegerCriterion m T r q := by
  exact (integer_minimum_eq_relaxed_iff (by omega : 0 < m)
    (by omega : 0 < T)).trans
      (finite_gh_integer_attainment_iff hm hT hq hr hrm)

/-- Failure of GH.5 forces a strictly positive gap in the true integer
minimum. Finiteness of the full integer domain, rather than a grid search,
supplies the attained minimizer used here. -/
theorem finite_gh_integer_gap_pos_iff {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hq : 1 ≤ q)
    (hr : 0 < r) (hrm : r < m) :
    0 < integerMinimum m T q r - relaxedMinimum m T q r ↔
      ¬ finiteGHIntegerCriterion m T r q := by
  constructor
  · intro hgap hcrit
    have heq := (finite_gh_integer_minimum_eq_iff hm hT hq hr hrm).mpr hcrit
    rw [heq, sub_self] at hgap
    exact (lt_irrefl 0) hgap
  · intro hcrit
    apply integer_gap_pos_of_no_relaxed_equality (by omega : 0 < m)
      (by omega : 0 < T)
    intro A hA heq
    exact hcrit (finite_gh_integer_attainment_necessary hm hT hq hr hrm A hA heq)

end DegreeSix.GeneralTensor
