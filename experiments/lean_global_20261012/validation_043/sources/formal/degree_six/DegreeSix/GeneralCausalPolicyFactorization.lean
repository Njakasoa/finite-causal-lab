import DegreeSix.GeneralCausalControlledCalendar

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralCausal
open scoped BigOperators Classical
open DegreeSix.Causal (Distribution)

variable {T : ℕ} {L S A O : Type*}

/-- The tester's product of action probabilities along the recorded
    public history. No simulator, preparation label or state occurs here. -/
def realizationWeight [Fintype A] (π : Policy T A O) :
    (k : ℕ) → k ≤ T → History A O k → ℝ
  | 0, _, _ => 1
  | k+1, hk, h =>
      realizationWeight π k (Nat.le_of_succ_le hk) (Fin.init h) *
        π ⟨k,Nat.lt_of_succ_le hk⟩ (Fin.init h) (h (Fin.last k)).1

/-- Interventional environment weight: every displayed action is forced,
    and the original joint observation/next-state kernel is retained.
    This is not conditioning on a possibly null observable history. -/
def environmentWeight [Fintype S] [Fintype O]
    (M : Machine T L S A O) (i : L) :
    (k : ℕ) → k ≤ T → History A O k → S → ℝ
  | 0, _, _, s => M.encode i s
  | k+1, hk, h, s' => ∑ s,
      environmentWeight M i k (Nat.le_of_succ_le hk) (Fin.init h) s *
        M.transition ⟨k,Nat.lt_of_succ_le hk⟩ s (h (Fin.last k)).1
          ((h (Fin.last k)).2,s')

@[simp]
theorem realizationWeight_zero [Fintype A] (π : Policy T A O)
    (hk : 0 ≤ T) (h : History A O 0) : realizationWeight π 0 hk h=1 := rfl

@[simp]
theorem realizationWeight_snoc [Fintype A] (π : Policy T A O)
    (k : ℕ) (hk : k+1 ≤ T) (h : History A O k) (a : A) (y : O) :
    realizationWeight π (k+1) hk (Fin.snoc h (a,y))=
      realizationWeight π k (Nat.le_of_succ_le hk) h *
        π ⟨k,Nat.lt_of_succ_le hk⟩ h a := by
  simp [realizationWeight]

@[simp]
theorem environmentWeight_zero [Fintype S] [Fintype O]
    (M : Machine T L S A O) (i : L) (hk : 0 ≤ T)
    (h : History A O 0) (s : S) : environmentWeight M i 0 hk h s=M.encode i s := rfl

@[simp]
theorem environmentWeight_snoc [Fintype S] [Fintype O]
    (M : Machine T L S A O) (i : L) (k : ℕ) (hk : k+1 ≤ T)
    (h : History A O k) (a : A) (y : O) (s' : S) :
    environmentWeight M i (k+1) hk (Fin.snoc h (a,y)) s'=
      ∑ s, environmentWeight M i k (Nat.le_of_succ_le hk) h s *
        M.transition ⟨k,Nat.lt_of_succ_le hk⟩ s a (y,s') := by
  simp [environmentWeight]

theorem realizationWeight_nonnegative [Fintype A] (π : Policy T A O)
    (k : ℕ) (hk : k ≤ T) (h : History A O k) :
    0 ≤ realizationWeight π k hk h := by
  induction k with
  | zero => simp
  | succ k ih =>
      exact mul_nonneg (ih _ _) ((π _ _).nonnegative _)

theorem environmentWeight_nonnegative [Fintype S] [Fintype O]
    (M : Machine T L S A O) (i : L) (k : ℕ) (hk : k ≤ T)
    (h : History A O k) (s' : S) : 0 ≤ environmentWeight M i k hk h s' := by
  induction k generalizing s' with
  | zero => exact (M.encode i).nonnegative s'
  | succ k ih =>
      exact Finset.sum_nonneg (fun s _ =>
        mul_nonneg (ih _ _ s) ((M.transition _ s _).nonnegative _))

/-- Exact factorization of the actual prefix/state law already defined
    by causal bind. Actions precede observations; all simulator memory
    stays in S, and the tester reads only its full public history. -/
theorem prefixLaw_factorization [Fintype S] [Fintype A] [Fintype O]
    (M : Machine T L S A O) (π : Policy T A O) (i : L)
    (k : ℕ) (hk : k ≤ T) (h : History A O k) (s' : S) :
    prefixLaw M π i k hk (h,s')=
      realizationWeight π k hk h * environmentWeight M i k hk h s' := by
  induction k generalizing s' with
  | zero =>
      have he : h=emptyHistory := Subsingleton.elim _ _
      subst h
      simp [prefixLaw,initialLaw,DegreeSix.Causal.map,DegreeSix.Causal.bind,
        DegreeSix.Causal.pure]
  | succ k ih =>
      obtain ⟨h0,a,y,rfl⟩ := history_snoc_cases h
      rw [prefixLaw_succ,bind_advance_weight _ _ ⟨k,Nat.lt_of_succ_le hk⟩,
        realizationWeight_snoc,environmentWeight_snoc]
      simp_rw [ih]
      simp only [mul_assoc]
      rw [← Finset.mul_sum]
      ring

/-- The interventional environment coefficient after forgetting only
    the current simulator state. -/
def environmentTranscriptWeight [Fintype S] [Fintype O]
    (M : Machine T L S A O) (i : L) (h : History A O T) : ℝ :=
  ∑ s, environmentWeight M i T le_rfl h s

theorem transcriptLaw_factorization [Fintype S] [Fintype A] [Fintype O]
    (M : Machine T L S A O) (π : Policy T A O) (i : L) (h : History A O T) :
    transcriptLaw M π i h=
      realizationWeight π T le_rfl h * environmentTranscriptWeight M i h := by
  rw [transcript_law_weight]
  simp_rw [prefixLaw_factorization]
  exact (Finset.mul_sum _ _ _).symm

def environmentPreparationWeight [Fintype L] [Fintype S] [Fintype O]
    (M : Machine T L S A O) (ρ : Distribution L) (h : History A O T) : ℝ :=
  ∑ i, ρ i * environmentTranscriptWeight M i h

theorem preparationLaw_factorization [Fintype L] [Fintype S] [Fintype A] [Fintype O]
    (M : Machine T L S A O) (π : Policy T A O)
    (ρ : Distribution L) (h : History A O T) :
    preparationLaw M π ρ h=
      realizationWeight π T le_rfl h * environmentPreparationWeight M ρ h := by
  change (∑ i, ρ i * transcriptLaw M π i h)=_
  simp_rw [transcriptLaw_factorization]
  simp only [environmentPreparationWeight,Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro i _
  ring

end DegreeSix.GeneralCausal
