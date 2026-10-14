import DegreeSix.BalancedBlockCounts

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Balancing
open scoped BigOperators

theorem degree_offsets (k : ℕ) :
    (((2 : ℝ)*(45*(k : ℝ)+7)-10)/9=10*(k : ℝ)+4/9) ∧
    (((45*(k : ℝ)+7)-5)/15=3*(k : ℝ)+2/15) := by constructor <;> ring

/-- All balanced high degree totals of the D6 class have these two values.
    The statement is uniform in k, not a finite residue check. -/
theorem balanced_high_totals (k : ℕ) (H : Fin 3 → ℕ)
    (hs : (∑ t, H t)=90*k+4) (hb : ∀ s t, H s≤H t+1) :
    ∀ t, 30*k+1≤H t ∧ H t≤30*k+2 := by
  simp only [Fin.sum_univ_three] at hs
  have h01 := hb 0 1
  have h02 := hb 0 2
  have h10 := hb 1 0
  have h12 := hb 1 2
  have h20 := hb 2 0
  have h21 := hb 2 1
  have h0 : 30*k+1≤H 0 ∧ H 0≤30*k+2 := by omega
  have h1 : 30*k+1≤H 1 ∧ H 1≤30*k+2 := by omega
  have h2 : 30*k+1≤H 2 ∧ H 2≤30*k+2 := by omega
  intro t
  fin_cases t
  · exact h0
  · exact h1
  · exact h2

def highMarks (k : ℕ) (H : Fin 3 → ℕ) (t : Fin 3) : ℕ := H t-30*k

theorem high_marks_bounds (k : ℕ) (H : Fin 3 → ℕ)
    (hs : (∑ t, H t)=90*k+4) (hb : ∀ s t, H s≤H t+1) :
    ∀ t, 1≤highMarks k H t ∧ highMarks k H t≤2 := by
  intro t
  have h := balanced_high_totals k H hs hb t
  unfold highMarks
  omega

theorem high_marks_sum (k : ℕ) (H : Fin 3 → ℕ)
    (hs : (∑ t, H t)=90*k+4) (hb : ∀ s t, H s≤H t+1) :
    (∑ t, highMarks k H t)=4 := by
  have h0 := balanced_high_totals k H hs hb 0
  have h1 := balanced_high_totals k H hs hb 1
  have h2 := balanced_high_totals k H hs hb 2
  simp only [Fin.sum_univ_three] at hs ⊢
  unfold highMarks
  omega

theorem high_marks_cases (k : ℕ) (H : Fin 3 → ℕ)
    (hs : (∑ t, H t)=90*k+4) (hb : ∀ s t, H s≤H t+1) :
    (highMarks k H 0=1 ∧ highMarks k H 1=1 ∧ highMarks k H 2=2) ∨
    (highMarks k H 0=1 ∧ highMarks k H 1=2 ∧ highMarks k H 2=1) ∨
    (highMarks k H 0=2 ∧ highMarks k H 1=1 ∧ highMarks k H 2=1) := by
  have hs' := high_marks_sum k H hs hb
  have h0 := high_marks_bounds k H hs hb 0
  have h1 := high_marks_bounds k H hs hb 1
  have h2 := high_marks_bounds k H hs hb 2
  simp only [Fin.sum_univ_three] at hs'
  omega

theorem balanced_replicated_block {I : Type*} (S : Finset I) (D : I → ℕ)
    (b s N j : ℕ) (hs : 0<s) (hj : 0<j) (hjN : j<N)
    (hb : ∀ i ∈ S, ∀ j ∈ S, D i≤D j+1)
    (hcard : S.card=s*N) (hsum : (∑ i ∈ S, D i)=s*(N*b+j)) :
    (∀ i ∈ S, b≤D i ∧ D i≤b+1) ∧ (S.filter (fun i => D i=b+1)).card=s*j := by
  have hp : 0<s*j := Nat.mul_pos hs hj
  have ht : s*j<s*N := Nat.mul_lt_mul_of_pos_left hjN hs
  have hl : S.card*b<∑ i ∈ S, D i := by rw [hcard,hsum]; nlinarith
  have hu : (∑ i ∈ S, D i)<S.card*(b+1) := by rw [hcard,hsum]; nlinarith
  have hD := Blocks.balanced_two_levels S D b hb hl hu
  exact ⟨hD,Blocks.replicated_mark_count S D b s N j hD hcard hsum⟩

theorem high_block_marks {I : Type*} (S : Finset I) (D : I → ℕ) (k s j : ℕ)
    (hs : 0<s) (hj : 1≤j ∧ j≤2) (hb : ∀ i ∈ S, ∀ j ∈ S, D i≤D j+1)
    (hcard : S.card=s*10) (hsum : (∑ i ∈ S, D i)=s*(30*k+j)) :
    (∀ i ∈ S, 3*k≤D i ∧ D i≤3*k+1) ∧
      (S.filter (fun i => D i=3*k+1)).card=s*j := by
  apply balanced_replicated_block S D (3*k) s 10 j hs (by omega) (by omega) hb hcard
  simpa only [show 10*(3*k)=30*k by omega] using hsum

theorem low_block_marks {I : Type*} (S : Finset I) (D : I → ℕ) (k s j : ℕ)
    (hs : 0<s) (hj : 1≤j ∧ j≤2) (hb : ∀ i ∈ S, ∀ j ∈ S, D i≤D j+1)
    (hcard : S.card=s*6) (hsum : (∑ i ∈ S, D i)=s*(60*k+(4-j))) :
    (∀ i ∈ S, 10*k≤D i ∧ D i≤10*k+1) ∧
      (S.filter (fun i => D i=10*k+1)).card=s*(4-j) := by
  apply balanced_replicated_block S D (10*k) s 6 (4-j) hs (by omega) (by omega) hb hcard
  simpa only [show 6*(10*k)=60*k by omega] using hsum

def markPopulation (j : Fin 3 → ℕ) (t : Fin 3) : Fin 4 → ℕ :=
  ![2+j t,4-j t,10-j t,j t]

theorem mark_population_canonical (k : ℕ) (H : Fin 3 → ℕ)
    (hs : (∑ t, H t)=90*k+4) (hb : ∀ s t, H s≤H t+1) :
    markPopulation (highMarks k H)=Coupling.population ∨
      Populations.exchangePopulation 1 2
        (fun t c => (markPopulation (highMarks k H) t c : ℝ))=
          (fun t c => (Coupling.population t c : ℝ)) ∨
      Populations.exchangePopulation 0 2
        (fun t c => (markPopulation (highMarks k H) t c : ℝ))=
          (fun t c => (Coupling.population t c : ℝ)) := by
  rcases high_marks_cases k H hs hb with h | h | h
  · left
    funext t c
    fin_cases t <;> fin_cases c <;> simp [markPopulation,Coupling.population,h.1,h.2.1,h.2.2]
  · right; left
    funext t c
    fin_cases t <;> fin_cases c <;>
      simp [Populations.exchangePopulation,Equiv.swap_apply_def,markPopulation,
        Coupling.population,h.1,h.2.1,h.2.2]
  · right; right
    funext t c
    fin_cases t <;> fin_cases c <;>
      simp [Populations.exchangePopulation,Equiv.swap_apply_def,markPopulation,
        Coupling.population,h.1,h.2.1,h.2.2]

end DegreeSix.Balancing
