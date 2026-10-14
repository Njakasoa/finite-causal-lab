import DegreeSix.CausalFiniteProbability

set_option autoImplicit false
noncomputable section

namespace DegreeSix.GeneralCausal
open scoped BigOperators
open DegreeSix.Causal (Distribution bind tv)

variable {α β : Type*} [Fintype α] [Fintype β]

/-- A common portion of the ideal law gives a total variation bound even
    when the ideal law is randomized rather than a point mass. -/
theorem tv_le_one_sub_of_domination (d e : Distribution α) (R : ℝ)
    (_hR0 : 0 ≤ R) (hR1 : R ≤ 1) (h : ∀ x, R * e x ≤ d x) :
    tv d e ≤ 1 - R := by
  have hcell (x : α) : |d x - e x| ≤ d x + e x - 2 * R * e x := by
    apply abs_le.mpr
    constructor
    · linarith [h x]
    · have hh := mul_le_mul_of_nonneg_right hR1 (e.nonnegative x)
      linarith
  have hs := Finset.sum_le_sum (fun x (_ : x ∈ Finset.univ) => hcell x)
  rw [Finset.sum_sub_distrib, Finset.sum_add_distrib, ← Finset.mul_sum,
    d.normalized, e.normalized] at hs
  unfold tv
  linarith

/-- Mixing point preparations preserves the same dominated portion.
    The encoder and policy are not reselected for each mixture. -/
theorem common_mixture_domination (ρ : Distribution α)
    (F G : α → Distribution β) (R : ℝ)
    (h : ∀ i x, R * G i x ≤ F i x) (x : β) :
    R * bind ρ G x ≤ bind ρ F x := by
  simp only [DegreeSix.Causal.bind, Finset.mul_sum]
  apply Finset.sum_le_sum
  intro i _
  have hi := mul_le_mul_of_nonneg_left (h i x) (ρ.nonnegative i)
  simpa only [mul_left_comm R (ρ i)] using hi

/-- The finite conditional action draw may be arbitrary; it preserves
    any uniform dominated portion of the next-step laws. -/
theorem common_action_domination (π : Distribution α)
    (K J : α → Distribution β) (R : ℝ)
    (h : ∀ a x, R * J a x ≤ K a x) (x : β) :
    R * bind π J x ≤ bind π K x :=
  common_mixture_domination π K J R h x

end DegreeSix.GeneralCausal
