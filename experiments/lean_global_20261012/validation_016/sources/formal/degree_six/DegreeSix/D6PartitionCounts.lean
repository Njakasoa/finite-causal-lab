import DegreeSix.D6Reencoding

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Balancing
open scoped BigOperators

theorem degree_category_mark_iff (k : ℕ) (s r : Fin 2) (D : ℕ) :
    degreeCategory k s D=markedCategory r true ↔ s=r ∧ D=baseDegree k r+1 := by
  by_cases h : D=baseDegree k s+1
  · fin_cases s <;> fin_cases r <;> simp_all [degreeCategory,markedCategory,baseDegree]
  · fin_cases s <;> fin_cases r <;> simp_all [degreeCategory,markedCategory,baseDegree]

variable {I : Type*} [Fintype I]

theorem degree_partition_marked_count (k : ℕ) (g : Fin 3 → I → Fin 2)
    (D : (Fin 3 × I) → ℕ) (t : Fin 3) (s : Fin 2) :
    Partitions.count (degreePartition k g D t) (markedCategory s true)=
      (((Partitions.fiber (g t) s).filter
        (fun i => D (t,i)=baseDegree k s+1)).card : ℝ) := by
  classical
  have he : Partitions.fiber (degreePartition k g D t) (markedCategory s true)=
      (Partitions.fiber (g t) s).filter (fun i => D (t,i)=baseDegree k s+1) := by
    ext i
    simp [Partitions.fiber,degreePartition,degree_category_mark_iff]
  simp only [Partitions.count,he]

theorem degree_partition_side_count (k : ℕ) (g : Fin 3 → I → Fin 2)
    (D : (Fin 3 × I) → ℕ) (t : Fin 3) (s : Fin 2) :
    (∑ c, Partitions.count (degreePartition k g D t) c*
      (if c.val/2=s.val then (1 : ℝ) else 0))=Partitions.count (g t) s := by
  rw [Partitions.sum_counts]
  simp only [degreePartition,degree_category_side]
  simpa only [Fin.val_inj] using (Partitions.count_eq_indicator (g t) s).symm

theorem degree_partition_low_count (k : ℕ) (g : Fin 3 → I → Fin 2)
    (D : (Fin 3 × I) → ℕ) (t : Fin 3) :
    Partitions.count (degreePartition k g D t) 0+
      Partitions.count (degreePartition k g D t) 1=Partitions.count (g t) 0 := by
  simpa [Fin.sum_univ_four] using degree_partition_side_count k g D t 0

theorem degree_partition_high_count (k : ℕ) (g : Fin 3 → I → Fin 2)
    (D : (Fin 3 × I) → ℕ) (t : Fin 3) :
    Partitions.count (degreePartition k g D t) 2+
      Partitions.count (degreePartition k g D t) 3=Partitions.count (g t) 1 := by
  simpa [Fin.sum_univ_four] using degree_partition_side_count k g D t 1

/-- Exact canonical populations are recovered from block cardinalities and
    the proved marked counts, with all clone factors retained explicitly. -/
theorem degree_partition_population (k s : ℕ) (g : Fin 3 → I → Fin 2)
    (D : (Fin 3 × I) → ℕ) (j : Fin 3 → ℕ)
    (hj : ∀ t, 1≤j t ∧ j t≤2)
    (hL : ∀ t, (Partitions.fiber (g t) 0).card=s*6)
    (hH : ∀ t, (Partitions.fiber (g t) 1).card=s*10)
    (hLM : ∀ t, ((Partitions.fiber (g t) 0).filter (fun i => D (t,i)=10*k+1)).card=s*(4-j t))
    (hHM : ∀ t, ((Partitions.fiber (g t) 1).filter (fun i => D (t,i)=3*k+1)).card=s*j t) :
    ∀ t c, Partitions.count (degreePartition k g D t) c=(s : ℝ)*(markPopulation j t c : ℝ) := by
  intro t c
  have hj4 : j t≤4 := by have h := hj t; omega
  have hj10 : j t≤10 := by have h := hj t; omega
  have h1 : Partitions.count (degreePartition k g D t) 1=(s : ℝ)*(4-(j t : ℝ)) := by
    have h := degree_partition_marked_count k g D t 0
    simp only [baseDegree,ite_true] at h
    rw [hLM] at h
    simpa [markedCategory,Nat.cast_mul,Nat.cast_sub hj4] using h
  have h3 : Partitions.count (degreePartition k g D t) 3=(s : ℝ)*(j t : ℝ) := by
    have h := degree_partition_marked_count k g D t 1
    change Partitions.count (degreePartition k g D t) 3=
      (((Partitions.fiber (g t) 1).filter (fun i => D (t,i)=3*k+1)).card : ℝ) at h
    rw [hHM] at h
    simpa [markedCategory,Nat.cast_mul] using h
  have hLC : Partitions.count (g t) 0=(s : ℝ)*6 := by
    simp [Partitions.count,hL,Nat.cast_mul]
  have hHC : Partitions.count (g t) 1=(s : ℝ)*10 := by
    simp [Partitions.count,hH,Nat.cast_mul]
  have h0 : Partitions.count (degreePartition k g D t) 0=(s : ℝ)*(2+(j t : ℝ)) := by
    have h := degree_partition_low_count k g D t
    rw [h1,hLC] at h
    nlinarith
  have h2 : Partitions.count (degreePartition k g D t) 2=(s : ℝ)*(10-(j t : ℝ)) := by
    have h := degree_partition_high_count k g D t
    rw [h3,hHC] at h
    nlinarith
  fin_cases c
  · simpa [markPopulation,Nat.cast_add] using h0
  · simpa [markPopulation,Nat.cast_sub hj4] using h1
  · simpa [markPopulation,Nat.cast_sub hj10] using h2
  · simpa [markPopulation] using h3

end DegreeSix.Balancing
