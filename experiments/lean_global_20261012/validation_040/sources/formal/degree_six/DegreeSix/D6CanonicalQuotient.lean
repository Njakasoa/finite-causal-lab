import DegreeSix.D6PartitionCounts

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Balancing
open scoped BigOperators

theorem category_allowed_swap01 (l : Fin 2) (i j k : Fin 4) :
    Coupling.categoryAllowed l i j k ↔ Coupling.categoryAllowed l j i k := by
  unfold Coupling.categoryAllowed
  omega

theorem category_allowed_swap12 (l : Fin 2) (i j k : Fin 4) :
    Coupling.categoryAllowed l i j k ↔ Coupling.categoryAllowed l i k j := by
  unfold Coupling.categoryAllowed
  omega

theorem mark_population_certificate_to_canonical (k : ℕ) (H : Fin 3 → ℕ) (R : ℝ)
    (hs : (∑ t, H t)=90*k+4) (hb : ∀ s t, H s≤H t+1)
    (hc : Populations.Certificate Coupling.categoryTarget Coupling.categoryAllowed
      Coupling.categoryCharge (fun t c => (markPopulation (highMarks k H) t c : ℝ)) R) :
    Populations.Certificate Coupling.categoryTarget Coupling.categoryAllowed
      Coupling.categoryCharge (fun t c => (Coupling.population t c : ℝ)) R := by
  rcases mark_population_canonical k H hs hb with he | he | he
  · simpa only [he] using hc
  · have h := Populations.certificate_exchange hc category_allowed_swap01 category_allowed_swap12 1 2
    rwa [he] at h
  · have h := Populations.certificate_exchange hc category_allowed_swap01 category_allowed_swap12 0 2
    rwa [he] at h

theorem side_cases (s : Fin 2) : s=0 ∨ s=1 := by fin_cases s <;> simp

variable {I : Type*} [Fintype I]

/-- Return from every balanced D6 clone to the actual sixteen-label canonical
    population certificate. All cardinalities, degree sums and clone factors
    are explicit; canonical identification is proved rather than assumed. -/
theorem canonical_quotient_certificate (k s : ℕ) (g : Fin 3 → I → Fin 2)
    (D : (Fin 3 × I) → ℕ) (H : Fin 3 → ℕ) (R : ℝ) (hs : 0<s)
    (hHsum : (∑ t, H t)=90*k+4) (hHbal : ∀ r t, H r≤H t+1)
    (hL : ∀ t, (Partitions.fiber (g t) 0).card=s*6)
    (hH : ∀ t, (Partitions.fiber (g t) 1).card=s*10)
    (hLsum : ∀ t, (∑ i ∈ Partitions.fiber (g t) 0, D (t,i))=
      s*(60*k+(4-highMarks k H t)))
    (hHsum' : ∀ t, (∑ i ∈ Partitions.fiber (g t) 1, D (t,i))=
      s*(30*k+highMarks k H t))
    (hbal : ∀ t i j, g t i=g t j → D (t,i)≤D (t,j)+1)
    (hc : Partitions.ProfileCertificate sideTarget sideAllowed g
      (Partitions.degreeCharge (referenceDegree k) g D) ((s : ℝ)*R)) :
    Populations.Certificate Coupling.categoryTarget Coupling.categoryAllowed
      Coupling.categoryCharge (fun t c => (Coupling.population t c : ℝ)) R := by
  have hj := high_marks_bounds k H hHsum hHbal
  have hl : ∀ t, (∀ i ∈ Partitions.fiber (g t) 0, 10*k≤D (t,i) ∧ D (t,i)≤10*k+1) ∧
      ((Partitions.fiber (g t) 0).filter (fun i => D (t,i)=10*k+1)).card=s*(4-highMarks k H t) := by
    intro t
    apply low_block_marks _ (fun i => D (t,i)) k s (highMarks k H t) hs (hj t) _ (hL t) (hLsum t)
    intro i hi j hj
    exact hbal t i j ((Finset.mem_filter.mp hi).2.trans (Finset.mem_filter.mp hj).2.symm)
  have hh : ∀ t, (∀ i ∈ Partitions.fiber (g t) 1, 3*k≤D (t,i) ∧ D (t,i)≤3*k+1) ∧
      ((Partitions.fiber (g t) 1).filter (fun i => D (t,i)=3*k+1)).card=s*highMarks k H t := by
    intro t
    apply high_block_marks _ (fun i => D (t,i)) k s (highMarks k H t) hs (hj t) _ (hH t) (hHsum' t)
    intro i hi j hj
    exact hbal t i j ((Finset.mem_filter.mp hi).2.trans (Finset.mem_filter.mp hj).2.symm)
  have hD : ∀ t i, baseDegree k (g t i)≤D (t,i) ∧ D (t,i)≤baseDegree k (g t i)+1 := by
    intro t i
    rcases side_cases (g t i) with hi | hi
    · simpa only [baseDegree,hi,ite_true] using (hl t).1 i (by simp [Partitions.fiber,hi])
    · simpa [baseDegree,hi] using
        (hh t).1 i (by simp [Partitions.fiber,hi])
  have hcount := degree_partition_population k s g D (highMarks k H) hj hL hH
    (fun t => (hl t).2) (fun t => (hh t).2)
  have hc' := degree_partition_certificate k g D ((s : ℝ)*R) hD hc
  have he : (fun t => Partitions.count (degreePartition k g D t))=
      (s : ℝ) • (fun t c => (markPopulation (highMarks k H) t c : ℝ)) := by
    funext t c
    exact hcount t c
  rw [he] at hc'
  have hcert := (Partitions.certificate_smul_iff Coupling.categoryTarget Coupling.categoryAllowed
    Coupling.categoryCharge _ R (s : ℝ) (by exact_mod_cast hs)).mp hc'
  exact mark_population_certificate_to_canonical k H R hHsum hHbal hcert

theorem canonical_certificate_lower_bound {θ : ℝ} (hθ : θ ∈ Set.Ioo lower upper)
    (hf : thetaPoly.aeval θ=0) {R : ℝ}
    (hc : Populations.Certificate Coupling.categoryTarget Coupling.categoryAllowed
      Coupling.categoryCharge (fun t c => (Coupling.population t c : ℝ)) R) :
    pencilEnergy θ≤R := by
  obtain ⟨β,hβ,hR⟩ := hc
  have hn : (fun t => Partitions.count (Coupling.category t))=
      (fun t c => (Coupling.population t c : ℝ)) := by
    funext t c
    exact Partitions.d6_population_count t c
  have hβ' : Populations.Feasible Coupling.categoryTarget Coupling.categoryAllowed
      (fun t => Partitions.count (Coupling.category t)) β := by rwa [hn]
  have hlow := Partitions.d6_population_lower_bound hθ hf hβ'
  rw [hn] at hlow
  have hu : Partitions.populationEnergy Coupling.categoryCharge
      (fun t c => (Coupling.population t c : ℝ)) β≤(R : EReal) :=
    iSup_le (fun x => EReal.coe_le_coe_iff.mpr (hR x))
  exact EReal.coe_le_coe_iff.mp (hlow.trans hu)

end DegreeSix.Balancing
