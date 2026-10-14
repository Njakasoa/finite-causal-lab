import DegreeSix.CausalConstantExecution

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Causal
open scoped BigOperators Classical
variable {L S A O : Type*} [Fintype S] [Nonempty S] [Fintype O]

theorem emission_max_exists (M : Machine L S A O) (a : A) (t : Fin 3) (y : O) :
    ∃ s : S, ∀ s', emissionLaw M a t s' y≤emissionLaw M a t s y := by
  obtain ⟨s,_,hs⟩ := Finset.exists_max_image Finset.univ
    (fun s : S => emissionLaw M a t s y) ⟨Classical.choice inferInstance,Finset.mem_univ _⟩
  exact ⟨s,fun s' => hs s' (Finset.mem_univ _)⟩

def bestEmissionState (M : Machine L S A O) (a : A) (t : Fin 3) (y : O) : S :=
  Classical.choose (emission_max_exists M a t y)

theorem emission_le_best (M : Machine L S A O) (a : A) (t : Fin 3) (s : S) (y : O) :
    emissionLaw M a t s y≤emissionLaw M a t (bestEmissionState M a t y) y :=
  Classical.choose_spec (emission_max_exists M a t y) s

def bestEmission (M : Machine L S A O) (a : A) (t : Fin 3) (y : O) : ℝ :=
  emissionLaw M a t (bestEmissionState M a t y) y

theorem best_emission_bounds (M : Machine L S A O) (a : A) (t : Fin 3) (y : O) :
    0≤bestEmission M a t y ∧ bestEmission M a t y≤1 :=
  ⟨(emissionLaw M a t _).nonnegative y,distribution_weight_le_one _ y⟩

variable [Fintype A]

/-- A single simultaneous upper bound for every preparation and every
    constant observation word. No positive path probabilities are needed. -/
theorem constant_probability_le_emission_product (M : Machine L S A O)
    (a : A) (i : L) (y : O) :
    transcriptLaw M (deterministicPolicy (constantDeterministicPolicy a)) i
      (constantTranscript a y)≤
      bestEmission M a 0 y*(bestEmission M a 1 y*bestEmission M a 2 y) := by
  have h2 (s : S) : (∑ s', M.transition 2 s a (y,s'))≤bestEmission M a 2 y := by
    rw [← emission_law_weight]
    exact emission_le_best M a 2 s y
  have h1 (s : S) : (∑ s2, M.transition 1 s a (y,s2)*
      (∑ s3, M.transition 2 s2 a (y,s3)))≤
      bestEmission M a 1 y*bestEmission M a 2 y := by
    calc
      _ ≤ ∑ s2, M.transition 1 s a (y,s2)*bestEmission M a 2 y :=
        Finset.sum_le_sum (fun s2 _ => mul_le_mul_of_nonneg_left (h2 s2)
          ((M.transition 1 s a).nonnegative _))
      _ = emissionLaw M a 1 s y*bestEmission M a 2 y := by
        rw [← Finset.sum_mul,emission_law_weight]
      _ ≤ _ := mul_le_mul_of_nonneg_right (emission_le_best M a 1 s y)
        (best_emission_bounds M a 2 y).1
  have h0 (s : S) : (∑ s1, M.transition 0 s a (y,s1)*
      (∑ s2, M.transition 1 s1 a (y,s2)*(∑ s3, M.transition 2 s2 a (y,s3))))≤
      bestEmission M a 0 y*(bestEmission M a 1 y*bestEmission M a 2 y) := by
    calc
      _ ≤ ∑ s1, M.transition 0 s a (y,s1)*(bestEmission M a 1 y*bestEmission M a 2 y) :=
        Finset.sum_le_sum (fun s1 _ => mul_le_mul_of_nonneg_left (h1 s1)
          ((M.transition 0 s a).nonnegative _))
      _ = emissionLaw M a 0 s y*(bestEmission M a 1 y*bestEmission M a 2 y) := by
        rw [← Finset.sum_mul,emission_law_weight]
      _ ≤ _ := mul_le_mul_of_nonneg_right (emission_le_best M a 0 s y)
        (mul_nonneg (best_emission_bounds M a 1 y).1 (best_emission_bounds M a 2 y).1)
  rw [constant_transcript_probability]
  calc
    _ ≤ ∑ s0, M.encode i s0*(bestEmission M a 0 y*
        (bestEmission M a 1 y*bestEmission M a 2 y)) :=
      Finset.sum_le_sum (fun s0 _ => mul_le_mul_of_nonneg_left (h0 s0) ((M.encode i).nonnegative _))
    _ = _ := by rw [← Finset.sum_mul,(M.encode i).normalized,one_mul]

end DegreeSix.Causal
