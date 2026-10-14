import DegreeSix.GeneralCausalPreparationMinimax
import DegreeSix.GeneralCausalOptimalSuccess

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralCausal
open scoped BigOperators Classical
open DegreeSix.Causal (Distribution pure bind map tv)

section FiniteTV
variable {α β : Type*} [Fintype α] [Fintype β]

theorem tv_symm (d e : Distribution α) : tv d e = tv e d := by
  simp only [tv, abs_sub_comm]

theorem tv_triangle (d e f : Distribution α) : tv d f ≤ tv d e + tv e f := by
  have hs : (∑ x, |d x - f x|) ≤ ∑ x, (|d x - e x| + |e x - f x|) :=
    Finset.sum_le_sum (fun x _ => abs_sub_le (d x) (e x) (f x))
  rw [Finset.sum_add_distrib] at hs
  unfold tv
  linarith

/-- Applying the same stochastic kernel contracts finite total variation. -/
theorem tv_bind_common_kernel_le (d e : Distribution α) (K : α → Distribution β) :
    tv (bind d K) (bind e K) ≤ tv d e := by
  have hcell (y : β) : |bind d K y - bind e K y| ≤
      ∑ x, |d x - e x| * K x y := by
    change |(∑ x, d x * K x y) - ∑ x, e x * K x y| ≤ _
    rw [← Finset.sum_sub_distrib]
    simp only [← sub_mul]
    calc
      |∑ x, (d x - e x) * K x y| ≤ ∑ x, |(d x - e x) * K x y| :=
        Finset.abs_sum_le_sum_abs _ _
      _ = ∑ x, |d x - e x| * K x y := by
        apply Finset.sum_congr rfl
        intro x _
        rw [abs_mul, abs_of_nonneg ((K x).nonnegative y)]
  have hs := Finset.sum_le_sum (fun y (_ : y ∈ Finset.univ) => hcell y)
  rw [Finset.sum_comm] at hs
  simp only [← Finset.mul_sum, Distribution.normalized, mul_one] at hs
  unfold tv
  linarith

/-- Both an input law and all rows of its kernel may change. -/
theorem tv_bind_perturbation_le (d e : Distribution α)
    (K H : α → Distribution β) (R : ℝ) (hR : ∀ x, tv (K x) (H x) ≤ R) :
    tv (bind d K) (bind e H) ≤ tv d e + R := by
  exact (tv_triangle (bind d K) (bind e K) (bind e H)).trans
    (add_le_add (tv_bind_common_kernel_le d e K)
      (DegreeSix.Causal.tv_common_mixture_bound e K H hR))

theorem tv_map_le (f : α → β) (d e : Distribution α) :
    tv (map f d) (map f e) ≤ tv d e :=
  tv_bind_common_kernel_le d e (fun x => pure (f x))

theorem tv_abs_difference_le (d e f : Distribution α) :
    |tv d f - tv e f| ≤ tv d e := by
  have h1 := tv_triangle d e f
  have h2 := tv_triangle e d f
  rw [tv_symm e d] at h2
  exact abs_le.mpr ⟨by linarith, by linarith⟩

theorem tv_coordinate_difference_le (d e : Distribution α) (x : α) :
    |d x - e x| ≤ tv d e := by
  have h := tv_abs_difference_le d e (pure x)
  rw [DegreeSix.Causal.tv_pure, DegreeSix.Causal.tv_pure] at h
  have hid : (1 - d x) - (1 - e x) = -(d x - e x) := by ring
  simpa only [hid, abs_neg] using h

end FiniteTV

section MachineStability
variable {T : ℕ} {L S A O : Type*}
variable [Fintype L] [Fintype S] [Fintype A] [Fintype O]

/-- The action law is the same at a fixed observable past. Its adaptive
dependence on that past causes no additional perturbation term. -/
omit [Fintype L] in
theorem advance_tv_le (M N : Machine T L S A O) (π : Policy T A O)
    (β : ℝ) (hK : ∀ t s a, tv (M.transition t s a) (N.transition t s a) ≤ β)
    (t : Fin T) (hs : History A O t.val × S) :
    tv (advance M π t hs) (advance N π t hs) ≤ β := by
  let f (a : A) : O × S → History A O (t.val+1) × S :=
    fun ys => (Fin.snoc hs.1 (a, ys.1), ys.2)
  change tv (bind (π t hs.1) (fun a => map (f a) (M.transition t hs.2 a)))
    (bind (π t hs.1) (fun a => map (f a) (N.transition t hs.2 a))) ≤ β
  exact DegreeSix.Causal.tv_common_mixture_bound (π t hs.1)
    (fun a => map (f a) (M.transition t hs.2 a))
    (fun a => map (f a) (N.transition t hs.2 a))
    (fun a => (tv_map_le (f a) (M.transition t hs.2 a)
      (N.transition t hs.2 a)).trans (hK t hs.2 a))

/-- A uniform bound on the genuine joint prefix/state laws, for any finite
horizon and every behavioral policy chosen after the two fixed machines. -/
theorem prefix_tv_le (M N : Machine T L S A O) (α β : ℝ)
    (hE : ∀ i, tv (M.encode i) (N.encode i) ≤ α)
    (hK : ∀ t s a, tv (M.transition t s a) (N.transition t s a) ≤ β)
    (π : Policy T A O) (i : L) (k : ℕ) (hk : k ≤ T) :
    tv (prefixLaw M π i k hk) (prefixLaw N π i k hk) ≤ α + (k : ℝ) * β := by
  induction k with
  | zero =>
      simp only [prefixLaw_zero, Nat.cast_zero, zero_mul, add_zero]
      exact (tv_map_le (fun s => (emptyHistory, s)) (M.encode i) (N.encode i)).trans (hE i)
  | succ k ih =>
      rw [prefixLaw_succ, prefixLaw_succ]
      have hb := tv_bind_perturbation_le
        (prefixLaw M π i k (Nat.le_of_succ_le hk))
        (prefixLaw N π i k (Nat.le_of_succ_le hk))
        (advance M π ⟨k, Nat.lt_of_succ_le hk⟩)
        (advance N π ⟨k, Nat.lt_of_succ_le hk⟩) β
        (fun hs => advance_tv_le M N π β hK ⟨k, Nat.lt_of_succ_le hk⟩ hs)
      have hp := ih (Nat.le_of_succ_le hk)
      push_cast
      linarith

/-- Initial simplex error plus `T` transition simplex errors bounds the
complete observable transcript, uniformly over every adaptive policy. -/
theorem transcript_tv_le (M N : Machine T L S A O) (α β : ℝ)
    (hE : ∀ i, tv (M.encode i) (N.encode i) ≤ α)
    (hK : ∀ t s a, tv (M.transition t s a) (N.transition t s a) ≤ β)
    (π : Policy T A O) (i : L) :
    tv (transcriptLaw M π i) (transcriptLaw N π i) ≤ α + (T : ℝ) * β :=
  (tv_map_le Prod.fst _ _).trans (prefix_tv_le M N α β hE hK π i T le_rfl)

/-- The same one-machine approximation bound holds for all preparations
and all behavioral policies, not only point labels or constant actions. -/
theorem preparation_tv_le (M N : Machine T L S A O) (α β : ℝ)
    (hE : ∀ i, tv (M.encode i) (N.encode i) ≤ α)
    (hK : ∀ t s a, tv (M.transition t s a) (N.transition t s a) ≤ β)
    (ρ : Distribution L) (π : Policy T A O) :
    tv (preparationLaw M π ρ) (preparationLaw N π ρ) ≤ α + (T : ℝ) * β :=
  DegreeSix.Causal.tv_common_mixture_bound ρ _ _ (transcript_tv_le M N α β hE hK π)

end MachineStability

section ObjectiveStability
variable {T : ℕ} {L S A : Type*} [Fintype L] [Fintype S] [Fintype A]

theorem worst_case_error_le_add_of_transcript_tv
    (response : L → A → L) (M N : Machine T L S A L) (a₀ : A) (i₀ : L)
    (R : ℝ) (hR : ∀ (π : Policy T A L) i, tv (transcriptLaw M π i) (transcriptLaw N π i) ≤ R) :
    worstCaseError response N ≤ worstCaseError response M + R := by
  apply csSup_le
  · exact ⟨_, Set.mem_range_self (i₀, deterministicPolicy (constantDeterministicPolicy a₀))⟩
  · rintro x ⟨⟨i, π⟩, rfl⟩
    have ht := tv_triangle (transcriptLaw N π i) (transcriptLaw M π i)
      (transcriptLaw (idealMachine response) π i)
    have hm := error_le_worst_case response M π i
    have hd : tv (transcriptLaw N π i) (transcriptLaw M π i) ≤ R := by
      rw [tv_symm]
      exact hR π i
    unfold error at hm ⊢
    linarith

theorem preparation_worst_case_error_le_add_of_transcript_tv
    (response : L → A → L) (M N : Machine T L S A L) (a₀ : A) (i₀ : L)
    (R : ℝ) (hR : ∀ (π : Policy T A L) i, tv (transcriptLaw M π i) (transcriptLaw N π i) ≤ R) :
    preparationWorstCaseError response N ≤ preparationWorstCaseError response M + R := by
  rw [preparation_worst_case_eq_point response N a₀ i₀,
    preparation_worst_case_eq_point response M a₀ i₀]
  exact worst_case_error_le_add_of_transcript_tv response M N a₀ i₀ R hR

theorem worst_constant_success_sub_le_of_transcript_tv
    (M N : Machine T L S A L) (a₀ : A) (i₀ : L)
    (R : ℝ) (hR : ∀ (π : Policy T A L) i, tv (transcriptLaw M π i) (transcriptLaw N π i) ≤ R) :
    worstConstantSuccess M a₀ - R ≤ worstConstantSuccess N a₀ := by
  apply le_csInf ⟨_, Set.mem_range_self i₀⟩
  rintro x ⟨i, rfl⟩
  have hc := (tv_coordinate_difference_le
    (transcriptLaw M (deterministicPolicy (constantDeterministicPolicy a₀)) i)
    (transcriptLaw N (deterministicPolicy (constantDeterministicPolicy a₀)) i)
    (constantTranscript a₀ i)).trans (hR _ i)
  have hm := worst_constant_success_le M a₀ i
  have hl := (abs_le.mp hc).2
  linarith

end ObjectiveStability
end DegreeSix.GeneralCausal
