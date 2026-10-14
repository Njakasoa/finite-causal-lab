import DegreeSix.GeneralCausalPolicyFactorization

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralCausal
open scoped BigOperators Classical
open DegreeSix.Causal (Distribution pure bind map)

variable {T : ℕ} {L S A O : Type*}

/-- The complete observable past strictly before a recorded decision.
    Its action coordinates are retained, which expresses perfect recall. -/
def historyPrefix {k : ℕ} (h : History A O k) (j : Fin k) : History A O j.val :=
  fun v => h ⟨v.val,Nat.lt_trans v.isLt j.isLt⟩

@[simp]
theorem historyPrefix_snoc_castSucc {k : ℕ} (h : History A O k)
    (p : A × O) (j : Fin k) :
    historyPrefix (Fin.snoc h p) j.castSucc=historyPrefix h j := by
  funext v
  simpa [historyPrefix] using
    (Fin.snoc_castSucc h p ⟨v.val,Nat.lt_trans v.isLt j.isLt⟩)

@[simp]
theorem historyPrefix_snoc_last {k : ℕ} (h : History A O k) (p : A × O) :
    historyPrefix (Fin.snoc h p) (Fin.last k)=h := by
  funext v
  simpa [historyPrefix] using (Fin.snoc_castSucc h p v)

/-- A contingent table agrees with every action already recorded. The
    full table contains only tester decisions, not machine state or label. -/
def tableCompatible (d : DeterministicPolicy T A O)
    (k : ℕ) (hk : k ≤ T) (h : History A O k) : Prop :=
  ∀ j : Fin k, d ⟨j.val,Nat.lt_of_lt_of_le j.isLt hk⟩ (historyPrefix h j)=(h j).1

@[simp]
theorem tableCompatible_zero (d : DeterministicPolicy T A O)
    (hk : 0 ≤ T) (h : History A O 0) : tableCompatible d 0 hk h := by
  intro j
  exact Fin.elim0 j

theorem tableCompatible_snoc (d : DeterministicPolicy T A O)
    (k : ℕ) (hk : k+1 ≤ T) (h : History A O k) (a : A) (y : O) :
    tableCompatible d (k+1) hk (Fin.snoc h (a,y)) ↔
      tableCompatible d k (Nat.le_of_succ_le hk) h ∧
        d ⟨k,Nat.lt_of_succ_le hk⟩ h=a := by
  unfold tableCompatible
  constructor
  · intro hc
    constructor
    · intro j
      simpa only [historyPrefix_snoc_castSucc,Fin.snoc_castSucc] using hc j.castSucc
    · simpa only [historyPrefix_snoc_last,Fin.snoc_last] using hc (Fin.last k)
  · rintro ⟨hc,ha⟩ j
    refine Fin.lastCases ?_ (fun v => ?_) j
    · simpa only [historyPrefix_snoc_last,Fin.snoc_last] using ha
    · simpa only [historyPrefix_snoc_castSucc,Fin.snoc_castSucc] using hc v

variable [Fintype A] [Fintype O]

/-- The initial probability law on complete contingent tables is fixed
    before every machine, label and preparation. -/
def compatibleWeight (μ : Distribution (DeterministicPolicy T A O))
    (k : ℕ) (hk : k ≤ T) (h : History A O k) : ℝ :=
  ∑ d, if tableCompatible d k hk h then μ d else 0

/-- Direct action refinement of compatible weight. In particular this
    definition does not require an observation or a child history. -/
def compatibleActionWeight (μ : Distribution (DeterministicPolicy T A O))
    (t : Fin T) (h : History A O t.val) (a : A) : ℝ :=
  ∑ d, if tableCompatible d t.val (Nat.le_of_lt t.isLt) h ∧ d t h=a then μ d else 0

@[simp]
theorem compatibleWeight_zero (μ : Distribution (DeterministicPolicy T A O))
    (hk : 0 ≤ T) (h : History A O 0) : compatibleWeight μ 0 hk h=1 := by
  simpa [compatibleWeight] using μ.normalized

theorem compatibleWeight_snoc (μ : Distribution (DeterministicPolicy T A O))
    (k : ℕ) (hk : k+1 ≤ T) (h : History A O k) (a : A) (y : O) :
    compatibleWeight μ (k+1) hk (Fin.snoc h (a,y))=
      compatibleActionWeight μ ⟨k,Nat.lt_of_succ_le hk⟩ h a := by
  simp only [compatibleWeight,compatibleActionWeight,tableCompatible_snoc]

theorem compatibleWeight_nonnegative (μ : Distribution (DeterministicPolicy T A O))
    (k : ℕ) (hk : k ≤ T) (h : History A O k) : 0 ≤ compatibleWeight μ k hk h := by
  apply Finset.sum_nonneg
  intro d _
  split
  · exact μ.nonnegative d
  · rfl

theorem compatibleActionWeight_nonnegative (μ : Distribution (DeterministicPolicy T A O))
    (t : Fin T) (h : History A O t.val) (a : A) :
    0 ≤ compatibleActionWeight μ t h a := by
  apply Finset.sum_nonneg
  intro d _
  split
  · exact μ.nonnegative d
  · rfl

theorem compatibleActionWeight_le (μ : Distribution (DeterministicPolicy T A O))
    (t : Fin T) (h : History A O t.val) (a : A) :
    compatibleActionWeight μ t h a ≤ compatibleWeight μ t.val (Nat.le_of_lt t.isLt) h := by
  apply Finset.sum_le_sum
  intro d _
  by_cases hc : tableCompatible d t.val (Nat.le_of_lt t.isLt) h
  · by_cases ha : d t h=a <;> simp [hc,ha,μ.nonnegative d]
  · simp [hc]

theorem compatibleActionWeight_sum (μ : Distribution (DeterministicPolicy T A O))
    (t : Fin T) (h : History A O t.val) :
    (∑ a, compatibleActionWeight μ t h a)=
      compatibleWeight μ t.val (Nat.le_of_lt t.isLt) h := by
  unfold compatibleActionWeight compatibleWeight
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro d _
  by_cases hc : tableCompatible d t.val (Nat.le_of_lt t.isLt) h
  · simp [hc,eq_comm]
  · simp [hc]

/-- One behavioral policy for all environments and all preparations.
    Only tester realization weights are normalized; null histories use
    the explicit fallback action. Observation may be an empty type. -/
def policyFromTables (μ : Distribution (DeterministicPolicy T A O))
    (a0 : A) : Policy T A O := fun t h =>
  if hW : 0 < compatibleWeight μ t.val (Nat.le_of_lt t.isLt) h then
    ⟨fun a => compatibleActionWeight μ t h a /
        compatibleWeight μ t.val (Nat.le_of_lt t.isLt) h,
      fun a => div_nonneg (compatibleActionWeight_nonnegative μ t h a) (le_of_lt hW),
      by rw [← Finset.sum_div,compatibleActionWeight_sum,div_self (ne_of_gt hW)]⟩
  else pure a0

/-- The cancellation identity stays valid at zero tester weight. Its
    statement divides by neither a history nor an environment weight. -/
theorem compatibleWeight_mul_policyFromTables
    (μ : Distribution (DeterministicPolicy T A O)) (a0 : A)
    (t : Fin T) (h : History A O t.val) (a : A) :
    compatibleWeight μ t.val (Nat.le_of_lt t.isLt) h * policyFromTables μ a0 t h a=
      compatibleActionWeight μ t h a := by
  by_cases hW : 0 < compatibleWeight μ t.val (Nat.le_of_lt t.isLt) h
  · simp only [policyFromTables,dif_pos hW]
    field_simp
  · have hz : compatibleWeight μ t.val (Nat.le_of_lt t.isLt) h=0 :=
      le_antisymm (le_of_not_gt hW) (compatibleWeight_nonnegative μ _ _ _)
    have hv : compatibleActionWeight μ t h a=0 :=
      le_antisymm (by simpa only [hz] using compatibleActionWeight_le μ t h a)
        (compatibleActionWeight_nonnegative μ t h a)
    simp only [hz,zero_mul,hv]

theorem realizationWeight_policyFromTables
    (μ : Distribution (DeterministicPolicy T A O)) (a0 : A)
    (k : ℕ) (hk : k ≤ T) (h : History A O k) :
    realizationWeight (policyFromTables μ a0) k hk h=compatibleWeight μ k hk h := by
  induction k with
  | zero => simp
  | succ k ih =>
      obtain ⟨h0,a,y,rfl⟩ := history_snoc_cases h
      rw [realizationWeight_snoc,ih,compatibleWeight_snoc,
        compatibleWeight_mul_policyFromTables]

theorem realizationWeight_deterministic_eq_indicator
    (d : DeterministicPolicy T A O) (k : ℕ) (hk : k ≤ T) (h : History A O k) :
    realizationWeight (deterministicPolicy d) k hk h=
      if tableCompatible d k hk h then 1 else 0 := by
  induction k with
  | zero => simp
  | succ k ih =>
      obtain ⟨h0,a,y,rfl⟩ := history_snoc_cases h
      rw [realizationWeight_snoc,ih]
      simp only [tableCompatible_snoc]
      by_cases hc : tableCompatible d k (Nat.le_of_succ_le hk) h0 <;>
        by_cases ha : d ⟨k,Nat.lt_of_succ_le hk⟩ h0=a <;>
        simp [deterministicPolicy,DegreeSix.Causal.pure,hc,ha,eq_comm]

/-- The actual law obtained by privately selecting one table once and
    then using the original causal simulator, with an independent seed. -/
def mixedPrefixLaw [Fintype S] (M : Machine T L S A O)
    (μ : Distribution (DeterministicPolicy T A O)) (i : L) (k : ℕ) (hk : k ≤ T) :
    Distribution (History A O k × S) :=
  bind μ (fun d => prefixLaw M (deterministicPolicy d) i k hk)

def mixedTranscriptLaw [Fintype S] (M : Machine T L S A O)
    (μ : Distribution (DeterministicPolicy T A O)) (i : L) :
    Distribution (History A O T) := bind μ (fun d => transcriptLaw M (deterministicPolicy d) i)

def mixedPreparationLaw [Fintype L] [Fintype S] (M : Machine T L S A O)
    (μ : Distribution (DeterministicPolicy T A O)) (ρ : Distribution L) :
    Distribution (History A O T) := bind μ (fun d => preparationLaw M (deterministicPolicy d) ρ)

theorem mixedPrefixLaw_factorization [Fintype S] (M : Machine T L S A O)
    (μ : Distribution (DeterministicPolicy T A O)) (i : L)
    (k : ℕ) (hk : k ≤ T) (h : History A O k) (s : S) :
    mixedPrefixLaw M μ i k hk (h,s)=
      compatibleWeight μ k hk h * environmentWeight M i k hk h s := by
  change (∑ d, μ d * prefixLaw M (deterministicPolicy d) i k hk (h,s))=_
  simp_rw [prefixLaw_factorization,realizationWeight_deterministic_eq_indicator]
  rw [compatibleWeight,Finset.sum_mul]
  apply Finset.sum_congr rfl
  intro d _
  split <;> simp_all

/-- A single behavioral policy is simultaneously realization-equivalent
    to the initial table mixture for every machine and point preparation. -/
theorem prefixLaw_policyFromTables [Fintype S] (M : Machine T L S A O)
    (μ : Distribution (DeterministicPolicy T A O)) (a0 : A) (i : L)
    (k : ℕ) (hk : k ≤ T) :
    prefixLaw M (policyFromTables μ a0) i k hk=mixedPrefixLaw M μ i k hk := by
  apply DegreeSix.Causal.distribution_ext
  rintro ⟨h,s⟩
  rw [prefixLaw_factorization,realizationWeight_policyFromTables,mixedPrefixLaw_factorization]

theorem mixedTranscriptLaw_factorization [Fintype S] (M : Machine T L S A O)
    (μ : Distribution (DeterministicPolicy T A O)) (i : L) (h : History A O T) :
    mixedTranscriptLaw M μ i h=compatibleWeight μ T le_rfl h * environmentTranscriptWeight M i h := by
  change (∑ d, μ d * transcriptLaw M (deterministicPolicy d) i h)=_
  simp_rw [transcriptLaw_factorization,realizationWeight_deterministic_eq_indicator]
  rw [compatibleWeight,Finset.sum_mul]
  apply Finset.sum_congr rfl
  intro d _
  split <;> simp_all

theorem transcriptLaw_policyFromTables [Fintype S] (M : Machine T L S A O)
    (μ : Distribution (DeterministicPolicy T A O)) (a0 : A) (i : L) :
    transcriptLaw M (policyFromTables μ a0) i=mixedTranscriptLaw M μ i := by
  apply DegreeSix.Causal.distribution_ext
  intro h
  rw [transcriptLaw_factorization,realizationWeight_policyFromTables,mixedTranscriptLaw_factorization]

theorem mixedPreparationLaw_factorization [Fintype L] [Fintype S] (M : Machine T L S A O)
    (μ : Distribution (DeterministicPolicy T A O)) (ρ : Distribution L) (h : History A O T) :
    mixedPreparationLaw M μ ρ h=
      compatibleWeight μ T le_rfl h * environmentPreparationWeight M ρ h := by
  change (∑ d, μ d * preparationLaw M (deterministicPolicy d) ρ h)=_
  simp_rw [preparationLaw_factorization,realizationWeight_deterministic_eq_indicator]
  rw [compatibleWeight,Finset.sum_mul]
  apply Finset.sum_congr rfl
  intro d _
  split <;> simp_all

theorem preparationLaw_policyFromTables [Fintype L] [Fintype S] (M : Machine T L S A O)
    (μ : Distribution (DeterministicPolicy T A O)) (a0 : A) (ρ : Distribution L) :
    preparationLaw M (policyFromTables μ a0) ρ=mixedPreparationLaw M μ ρ := by
  apply DegreeSix.Causal.distribution_ext
  intro h
  rw [preparationLaw_factorization,realizationWeight_policyFromTables,mixedPreparationLaw_factorization]

end DegreeSix.GeneralCausal
