import DegreeSix.GeneralCausalStability
import DegreeSix.GeneralRationalAffineDensity

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralCausal
open scoped BigOperators Classical
open DegreeSix.Causal (Distribution tv)

/-- Exact rational weights in an already normalized finite distribution. -/
def RationalDistribution {α : Type*} [Fintype α] (d : Distribution α) : Prop :=
  ∀ x, ∃ q : ℚ, d x = (q : ℝ)

/-- Rationality constrains every encoder and transition row of the same
machine. Normalization remains part of `Distribution`, not an approximation. -/
def RationalMachine {T : ℕ} {L S A O : Type*} [Fintype S] [Fintype O]
    (M : Machine T L S A O) : Prop :=
  (∀ i, RationalDistribution (M.encode i)) ∧
  ∀ t s a, RationalDistribution (M.transition t s a)

/-- The nonnegative rational affine density theorem preserves normalization
and the complete zero support, while making finite total variation small. -/
theorem exists_rational_distribution_approx {α : Type*} [Fintype α]
    (d : Distribution α) (ε : ℝ) (hε : 0 < ε) :
    ∃ e : Distribution α, RationalDistribution e ∧
      (∀ x, e x = 0 ↔ d x = 0) ∧ tv d e < ε := by
  let δ : ℝ := ε / ((Fintype.card α : ℝ) + 1)
  have hc : (0 : ℝ) ≤ (Fintype.card α : ℝ) := Nat.cast_nonneg _
  have hden : 0 < (Fintype.card α : ℝ) + 1 := by positivity
  have hδ : 0 < δ := div_pos hε hden
  obtain ⟨q, hq, hq0, hqz, hclose⟩ :=
    DegreeSix.RationalAffine.nonnegative_affine_fiber_approx
      (fun (_ : Unit) (_ : α) => (1 : ℚ)) (fun (_ : Unit) => (1 : ℚ))
      (fun x => d x) (fun _ => by simpa using d.normalized)
      d.nonnegative δ hδ
  have hqsum : ∑ x, q x = 1 := by simpa using hq ()
  let e : Distribution α :=
    { weight := fun x => (q x : ℝ)
      nonnegative := fun x => by exact_mod_cast hq0 x
      normalized := by exact_mod_cast hqsum }
  refine ⟨e, (fun x => ⟨q x, rfl⟩), ?_, ?_⟩
  · intro x
    change (q x : ℝ) = 0 ↔ d x = 0
    constructor
    · intro hx
      exact (hqz x).mp (by exact_mod_cast hx)
    · intro hx
      have hz := (hqz x).mpr hx
      exact_mod_cast hz
  · have hs : (∑ x, |d x - e x|) ≤ (Fintype.card α : ℝ) * δ := by
      calc
        _ ≤ ∑ _x : α, δ := by
          apply Finset.sum_le_sum
          intro x _
          change |d x - (q x : ℝ)| ≤ δ
          rw [abs_sub_comm]
          exact (hclose x).le
        _ = _ := by simp
    have hid : δ * ((Fintype.card α : ℝ) + 1) = ε :=
      div_mul_cancel₀ ε (ne_of_gt hden)
    have ht : 0 ≤ (∑ x, |d x - e x|) := Finset.sum_nonneg (fun x _ => abs_nonneg _)
    unfold tv
    nlinarith

section MachineApproximation
variable {T : ℕ} {L S A O : Type*}
variable [Fintype L] [Fintype S] [Fintype A] [Fintype O]

/-- Every encoder and transition simplex can be rationalized simultaneously
at any prescribed row tolerance, preserving each zero exactly. -/
omit [Fintype L] [Fintype A] in
theorem exists_rational_machine_row_approx (M : Machine T L S A O)
    (δ : ℝ) (hδ : 0 < δ) :
    ∃ N : Machine T L S A O, RationalMachine N ∧
      (∀ i s, N.encode i s = 0 ↔ M.encode i s = 0) ∧
      (∀ t s a y, N.transition t s a y = 0 ↔ M.transition t s a y = 0) ∧
      (∀ i, tv (M.encode i) (N.encode i) < δ) ∧
      (∀ t s a, tv (M.transition t s a) (N.transition t s a) < δ) := by
  have hE := fun i => exists_rational_distribution_approx (M.encode i) δ hδ
  choose E hEr hEz hEd using hE
  have hK := fun t s a => exists_rational_distribution_approx (M.transition t s a) δ hδ
  choose K hKr hKz hKd using hK
  let N : Machine T L S A O := { encode := E, transition := K }
  exact ⟨N, ⟨hEr, hKr⟩, hEz, hKz, hEd, hKd⟩

/-- One rational, exactly normalized machine approximates the genuine
transcript laws uniformly over all preparations and all adaptive behavioral
policies. There is no restriction to a rational policy or a finite grid. -/
theorem exists_rational_machine_uniform_approx (M : Machine T L S A O)
    (ε : ℝ) (hε : 0 < ε) :
    ∃ N : Machine T L S A O, RationalMachine N ∧
      (∀ i s, N.encode i s = 0 ↔ M.encode i s = 0) ∧
      (∀ t s a y, N.transition t s a y = 0 ↔ M.transition t s a y = 0) ∧
      (∀ (π : Policy T A O) i, tv (transcriptLaw M π i) (transcriptLaw N π i) < ε) ∧
      (∀ (ρ : Distribution L) (π : Policy T A O),
        tv (preparationLaw M π ρ) (preparationLaw N π ρ) < ε) := by
  let δ : ℝ := ε / (2 * ((T : ℝ) + 1))
  have ht : (0 : ℝ) ≤ (T : ℝ) := Nat.cast_nonneg _
  have hden : 0 < 2 * ((T : ℝ) + 1) := by positivity
  have hδ : 0 < δ := div_pos hε hden
  obtain ⟨N, hNr, hEz, hKz, hE, hK⟩ := exists_rational_machine_row_approx M δ hδ
  have hid : δ * (2 * ((T : ℝ) + 1)) = ε :=
    div_mul_cancel₀ ε (ne_of_gt hden)
  have hsmall : δ + (T : ℝ) * δ < ε := by nlinarith
  refine ⟨N, hNr, hEz, hKz, ?_, ?_⟩
  · intro π i
    exact (transcript_tv_le M N δ δ (fun i => (hE i).le)
      (fun t s a => (hK t s a).le) π i).trans_lt hsmall
  · intro ρ π
    exact (preparation_tv_le M N δ δ (fun i => (hE i).le)
      (fun t s a => (hK t s a).le) ρ π).trans_lt hsmall

end MachineApproximation
end DegreeSix.GeneralCausal
