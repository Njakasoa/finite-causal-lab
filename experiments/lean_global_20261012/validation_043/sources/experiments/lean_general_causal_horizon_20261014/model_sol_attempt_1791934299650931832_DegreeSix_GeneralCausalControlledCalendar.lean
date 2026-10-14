import DegreeSix.GeneralCausalExecution
import DegreeSix.GeneralCausalCalendarData
import DegreeSix.GeneralCausalDomination

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralCausal
open scoped BigOperators Classical
open DegreeSix.Causal (Distribution)

variable {T : ℕ} {L S A O : Type*}
variable [Fintype L] [Fintype S] [Fintype A] [Fintype O]

def calendarState (f : Calendar T L S) (sFinal : S) (k : ℕ) (i : L) : S :=
  if hk : k<T then f ⟨k,hk⟩ i else sFinal

omit [Fintype L] [Fintype S] [Fintype A] [Fintype O] in
theorem calendar_state_at_round (f : Calendar T L S) (sFinal : S) (t : Fin T) (i : L) :
    calendarState f sFinal t.val i=f t i := by simp [calendarState,t.isLt]

omit [Fintype L] [Fintype S] [Fintype A] [Fintype O] in
theorem calendar_state_final (f : Calendar T L S) (sFinal : S) (i : L) :
    calendarState f sFinal T i=sFinal := by simp [calendarState]

/-- One fixed machine, with the same state type S, for all preparations
    and all adaptive policies. Only the chosen action reaches the kernel.
    The next state stores the next calendar block of the freshly drawn
    label, rather than the preparation or any additional history. -/
def controlledCalendarMachine (response : L → A → O) (hT : 0<T)
    (f : Calendar T L S) (b : CalendarEmissions T L S) (sFinal : S) :
    Machine T L S A O where
  encode i := DegreeSix.Causal.pure (f ⟨0,hT⟩ i)
  transition t s a := DegreeSix.Causal.map
    (fun z => (response z a,calendarState f sFinal (t.val+1) z)) (b t s)

def prefixCalendarSuccess (f : Calendar T L S) (b : CalendarEmissions T L S)
    (i : L) (k : ℕ) (hk : k ≤ T) : ℝ :=
  ((prefixTimes k hk).map (fun t => b t (f t i) i)).prod

omit [Fintype S] [Fintype A] [Fintype O] in
theorem prefix_calendar_success_zero (f : Calendar T L S) (b : CalendarEmissions T L S)
    (i : L) (hk : 0 ≤ T) : prefixCalendarSuccess f b i 0 hk=1 := rfl

omit [Fintype S] [Fintype A] [Fintype O] in
theorem prefix_calendar_success_succ (f : Calendar T L S) (b : CalendarEmissions T L S)
    (i : L) (k : ℕ) (hk : k+1 ≤ T) :
    prefixCalendarSuccess f b i (k+1) hk=
      prefixCalendarSuccess f b i k (Nat.le_of_succ_le hk) *
        b ⟨k,Nat.lt_of_succ_le hk⟩ (f ⟨k,Nat.lt_of_succ_le hk⟩ i) i := by
  simp [prefixCalendarSuccess,prefixTimes,List.map_append,List.prod_append]

omit [Fintype S] [Fintype A] [Fintype O] in
theorem prefix_calendar_success_full (f : Calendar T L S) (b : CalendarEmissions T L S)
    (i : L) : prefixCalendarSuccess f b i T le_rfl=calendarSuccess f b i := by
  rw [prefixCalendarSuccess,prefix_times_full,← List.ofFn_eq_map,List.prod_ofFn]
  rfl

omit [Fintype S] [Fintype A] [Fintype O] in
theorem calendar_success_le_one (f : Calendar T L S) (b : CalendarEmissions T L S)
    (i : L) : calendarSuccess f b i ≤ 1 := by
  apply Finset.prod_le_one₀
  · intro t _
    exact (b t (f t i)).nonnegative i
  · intro t _
    exact DegreeSix.Causal.distribution_weight_le_one _ i

omit [Fintype L] in
theorem bind_advance_weight (M : Machine T L S A O) (π : Policy T A O) (t : Fin T)
    (d : Distribution (History A O t.val × S)) (h : History A O t.val)
    (a : A) (y : O) (s' : S) :
    DegreeSix.Causal.bind d (advance M π t) (Fin.snoc h (a,y),s')=
      π t h a * ∑ s, d (h,s) * M.transition t s a (y,s') := by
  simp [DegreeSix.Causal.bind,advance,DegreeSix.Causal.pure,
    Fintype.sum_prod_type_right,Fin.snoc_inj,ite_and,Finset.mul_sum,eq_comm,
    mul_left_comm,mul_assoc]

omit [Fintype S] in
theorem ideal_prefix_succ_weight (response : L → A → O) (π : Policy T A O)
    (i : L) (k : ℕ) (hk : k+1 ≤ T) (h : History A O k) (a : A) (y : O) (s : L) :
    prefixLaw (idealMachine response) π i (k+1) hk (Fin.snoc h (a,y),s)=
      if y=response s a then π ⟨k,Nat.lt_of_succ_le hk⟩ h a *
        prefixLaw (idealMachine response) π i k (Nat.le_of_succ_le hk) (h,s) else 0 := by
  rw [prefixLaw_succ,bind_advance_weight _ _ ⟨k,Nat.lt_of_succ_le hk⟩]
  change π ⟨k,Nat.lt_of_succ_le hk⟩ h a *
    (∑ j, prefixLaw (idealMachine response) π i k (Nat.le_of_succ_le hk) (h,j) *
      DegreeSix.Causal.pure (response j a,j) (y,s))=_
  have hsum : (∑ j, prefixLaw (idealMachine response) π i k (Nat.le_of_succ_le hk) (h,j) *
      DegreeSix.Causal.pure (response j a,j) (y,s))=
      prefixLaw (idealMachine response) π i k (Nat.le_of_succ_le hk) (h,s) *
        DegreeSix.Causal.pure (response s a,s) (y,s) := by
    apply Finset.sum_eq_single s
    · intro j _ hjs
      simp [DegreeSix.Causal.pure,Ne.symm hjs]
    · simp
  rw [hsum]
  by_cases hy : y=response s a <;>
    simp [DegreeSix.Causal.pure,hy]

omit [Fintype L] [Fintype S] [Fintype A] [Fintype O] in
theorem history_snoc_cases {k : ℕ} (h : History A O (k+1)) :
    ∃ h0 : History A O k, ∃ a : A, ∃ y : O, h=Fin.snoc h0 (a,y) :=
  ⟨Fin.init h,(h (Fin.last k)).1,(h (Fin.last k)).2,(Fin.snoc_init_self h).symm⟩

omit [Fintype S] in
theorem ideal_prefix_other_state (response : L → A → O) (π : Policy T A O)
    (i : L) (k : ℕ) (hk : k ≤ T) (h : History A O k) (s : L) (hs : s ≠ i) :
    prefixLaw (idealMachine response) π i k hk (h,s)=0 := by
  induction k with
  | zero =>
      have he : h=emptyHistory := Subsingleton.elim _ _
      subst h
      simp [prefixLaw,initialLaw,idealMachine,DegreeSix.Causal.map,DegreeSix.Causal.bind,
        DegreeSix.Causal.pure,hs]
  | succ k ih =>
      obtain ⟨h0,a,y,rfl⟩ := history_snoc_cases h
      rw [ideal_prefix_succ_weight]
      simp [ih]

omit [Fintype S] in
theorem ideal_transcript_weight (response : L → A → O) (π : Policy T A O)
    (i : L) (h : History A O T) :
    transcriptLaw (idealMachine response) π i h=
      prefixLaw (idealMachine response) π i T le_rfl (h,i) := by
  rw [transcript_law_weight]
  apply Finset.sum_eq_single i
  · intro s _ hs
    exact ideal_prefix_other_state response π i T le_rfl h s hs
  · simp

omit [Fintype S] [Fintype A] [Fintype O] in
theorem map_weight_ge_preimage {α β : Type*} [Fintype α] [Fintype β]
    (d : Distribution α) (g : α → β) (z : α) :
    d z ≤ DegreeSix.Causal.map g d (g z) := by
  change d z ≤ ∑ w, d w * DegreeSix.Causal.pure (g w) (g z)
  calc
    d z = d z * DegreeSix.Causal.pure (g z) (g z) := by simp [DegreeSix.Causal.pure]
    _ ≤ _ := Finset.single_le_sum (f := fun w => d w * DegreeSix.Causal.pure (g w) (g z))
      (fun w _ => mul_nonneg (d.nonnegative w) ((DegreeSix.Causal.pure (g w)).nonnegative (g z)))
      (Finset.mem_univ z)

omit [Fintype A] in
theorem controlled_transition_branch (response : L → A → O) (hT : 0<T)
    (f : Calendar T L S) (b : CalendarEmissions T L S) (sFinal : S)
    (t : Fin T) (s : S) (a : A) (i : L) :
    b t s i ≤ (controlledCalendarMachine response hT f b sFinal).transition t s a
      (response i a,calendarState f sFinal (t.val+1) i) :=
  map_weight_ge_preimage (b t s) _ i

/-- Every ideal observable prefix has at least its prescribed product
    weight in the calendar machine. The same behavioral policy is used
    on both sides. Responses need not be injective for this inequality. -/
theorem controlled_prefix_domination (response : L → A → O) (hT : 0<T)
    (f : Calendar T L S) (b : CalendarEmissions T L S) (sFinal : S)
    (π : Policy T A O) (i : L) (k : ℕ) (hk : k ≤ T) (h : History A O k) :
    prefixCalendarSuccess f b i k hk * prefixLaw (idealMachine response) π i k hk (h,i) ≤
      prefixLaw (controlledCalendarMachine response hT f b sFinal) π i k hk
        (h,calendarState f sFinal k i) := by
  induction k with
  | zero =>
      have he : h=emptyHistory := Subsingleton.elim _ _
      subst h
      simp [prefix_calendar_success_zero,prefixLaw,initialLaw,idealMachine,controlledCalendarMachine,
        calendarState,hT,DegreeSix.Causal.map,DegreeSix.Causal.bind,DegreeSix.Causal.pure]
  | succ k ih =>
      obtain ⟨h0,a,y,rfl⟩ := history_snoc_cases h
      rw [ideal_prefix_succ_weight]
      by_cases hy : y=response i a
      · rw [ite_eq_left hy,hy,prefix_calendar_success_succ,prefixLaw_succ,
          bind_advance_weight _ _ ⟨k,Nat.lt_of_succ_le hk⟩]
        let t : Fin T := ⟨k,Nat.lt_of_succ_le hk⟩
        let R := prefixCalendarSuccess f b i k (Nat.le_of_succ_le hk)
        let p := prefixLaw (idealMachine response) π i k (Nat.le_of_succ_le hk) (h0,i)
        let q := prefixLaw (controlledCalendarMachine response hT f b sFinal) π i k
          (Nat.le_of_succ_le hk) (h0,calendarState f sFinal k i)
        have hprev : R*p ≤ q := ih _ h0
        have hπ : 0 ≤ π t h0 a := (π t h0).nonnegative a
        have hb : 0 ≤ b t (f t i) i := (b t (f t i)).nonnegative i
        have hq : 0 ≤ q := (prefixLaw (controlledCalendarMachine response hT f b sFinal)
          π i k (Nat.le_of_succ_le hk)).nonnegative _
        have hbranch := controlled_transition_branch response hT f b sFinal t
          (calendarState f sFinal k i) a i
        have hstate : calendarState f sFinal k i=f t i := calendar_state_at_round f sFinal t i
        rw [hstate] at hbranch
        calc
          _ = (R*p) * (π t h0 a * b t (f t i) i) := by dsimp [R,p,t]; ring
          _ ≤ q * (π t h0 a * b t (f t i) i) :=
            mul_le_mul_of_nonneg_right hprev (mul_nonneg hπ hb)
          _ = π t h0 a * (q * b t (f t i) i) := by ring
          _ ≤ π t h0 a * (q *
              (controlledCalendarMachine response hT f b sFinal).transition t
                (calendarState f sFinal k i) a
                  (response i a,calendarState f sFinal (k+1) i)) := by
            apply mul_le_mul_of_nonneg_left _ hπ
            apply mul_le_mul_of_nonneg_left _ hq
            simpa only [hstate] using hbranch
          _ ≤ _ := by
            apply mul_le_mul_of_nonneg_left _ hπ
            exact Finset.single_le_sum
              (fun s _ => mul_nonneg
                ((prefixLaw (controlledCalendarMachine response hT f b sFinal) π i k
                  (Nat.le_of_succ_le hk)).nonnegative (h0,s))
                (((controlledCalendarMachine response hT f b sFinal).transition t s a).nonnegative _))
              (Finset.mem_univ (calendarState f sFinal k i))
      · rw [ite_eq_right hy,mul_zero]
        exact (prefixLaw (controlledCalendarMachine response hT f b sFinal) π i (k+1) hk).nonnegative _

/-- Full transcript domination is valid for every adaptive randomized
    policy, using one common simulator and all point preparations. -/
theorem controlled_transcript_domination (response : L → A → O) (hT : 0<T)
    (f : Calendar T L S) (b : CalendarEmissions T L S) (sFinal : S)
    (π : Policy T A O) (i : L) (h : History A O T) :
    calendarSuccess f b i * transcriptLaw (idealMachine response) π i h ≤
      transcriptLaw (controlledCalendarMachine response hT f b sFinal) π i h := by
  rw [ideal_transcript_weight,transcript_law_weight]
  calc
    _ ≤ prefixLaw (controlledCalendarMachine response hT f b sFinal) π i T le_rfl (h,sFinal) := by
      simpa only [prefix_calendar_success_full,calendar_state_final] using
        controlled_prefix_domination response hT f b sFinal π i T le_rfl h
    _ ≤ _ := Finset.single_le_sum
      (fun s _ => (prefixLaw (controlledCalendarMachine response hT f b sFinal) π i T le_rfl).nonnegative _)
      (Finset.mem_univ sFinal)

theorem controlled_calendar_error_le (response : L → A → O) (hT : 0<T)
    (f : Calendar T L S) (b : CalendarEmissions T L S) (sFinal : S)
    (π : Policy T A O) (i : L) :
    DegreeSix.Causal.tv (transcriptLaw (controlledCalendarMachine response hT f b sFinal) π i)
      (transcriptLaw (idealMachine response) π i) ≤ 1-calendarSuccess f b i :=
  tv_le_one_sub_of_domination _ _ _ (calendar_success_nonnegative f b i)
    (calendar_success_le_one f b i) (controlled_transcript_domination response hT f b sFinal π i)

end DegreeSix.GeneralCausal
