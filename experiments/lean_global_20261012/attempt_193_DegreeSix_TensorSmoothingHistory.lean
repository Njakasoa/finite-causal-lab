import DegreeSix.TransferWindowEnergy
import DegreeSix.TensorBalancedDegrees

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators
open DegreeSix.Coupling

structure SmoothingStep where
  mode : Fin 3
  source : Labels
  target : Labels
  gap : ℕ
  deriving DecidableEq

def applySmoothingStep (s : SmoothingStep) (A : RealTensor) : RealTensor :=
  mixTensor (1/(s.gap : ℝ)) A (permuteTensor (DegreeSix.Partitions.swapLabels s.mode s.source s.target) A)

def smoothTensor (L : List SmoothingStep) (A : RealTensor) : RealTensor :=
  L.foldl (fun X s => applySmoothingStep s X) A

inductive SmoothingHistory : DegreeTable → List SmoothingStep → DegreeTable → Prop
  | nil (D : DegreeTable) : SmoothingHistory D [] D
  | snoc {D E : DegreeTable} {L : List SmoothingStep}
      (prior : SmoothingHistory D L E) (s : SmoothingStep)
      (hgap : s.gap=E (s.mode,s.source)-E (s.mode,s.target))
      (hd : E (s.mode,s.target)+2 ≤ E (s.mode,s.source)) :
      SmoothingHistory D (L++[s]) (DegreeSix.Blocks.transfer E (s.mode,s.source) (s.mode,s.target))

theorem smooth_tensor_nil (A : RealTensor) : smoothTensor [] A=A := rfl

theorem smooth_tensor_append (L K : List SmoothingStep) (A : RealTensor) :
    smoothTensor (L++K) A=smoothTensor K (smoothTensor L A) := by
  exact List.foldl_append

theorem smooth_tensor_snoc (L : List SmoothingStep) (s : SmoothingStep) (A : RealTensor) :
    smoothTensor (L++[s]) A=applySmoothingStep s (smoothTensor L A) := by
  rw [smooth_tensor_append]
  rfl

theorem smoothing_history_moves {D E : DegreeTable} {L : List SmoothingStep}
    (h : SmoothingHistory D L E) : DegreeSix.Blocks.Moves (fun r : Fin 3 × Labels => r.1) D E := by
  induction h with
  | nil => exact .refl _
  | snoc prior s hgap hd ih => exact .step ih (s.mode,s.source) (s.mode,s.target) rfl hd

theorem smoothing_history_append_transfer {D E : DegreeTable} {L : List SmoothingStep}
    (h : SmoothingHistory D L E) (t : Fin 3) (i j : Labels)
    (hd : E (t,j)+2 ≤ E (t,i)) :
    ∃ K : List SmoothingStep,
      SmoothingHistory D K (DegreeSix.Blocks.transfer E (t,i) (t,j)) := by
  let s : SmoothingStep := ⟨t,i,j,E (t,i)-E (t,j)⟩
  exact ⟨L++[s],.snoc h s rfl hd⟩

/-- Every terminating block-balancing path has an explicit list of tensor
    operations with the exact natural degree gaps retained. -/
theorem moves_smoothing_history {D E : DegreeTable}
    (h : DegreeSix.Blocks.Moves (fun r : Fin 3 × Labels => r.1) D E) :
    ∃ L : List SmoothingStep, SmoothingHistory D L E := by
  induction h with
  | refl => exact ⟨[],.nil _⟩
  | step prior x y hγ hd ih =>
    obtain ⟨t,i⟩ := x
    obtain ⟨r,j⟩ := y
    change t=r at hγ
    subst r
    obtain ⟨L,hL⟩ := ih
    exact smoothing_history_append_transfer hL t i j hd

/-- Each actual step consumes at least two units of translated square
    energy. This bounds the path length independently of the base q. -/
theorem smoothing_history_length_energy {D E : DegreeTable} {L : List SmoothingStep}
    (h : SmoothingHistory D L E) (q : ℝ) :
    2*(L.length : ℝ)+DegreeSix.Blocks.windowEnergy q E ≤ DegreeSix.Blocks.windowEnergy q D := by
  induction h with
  | nil => simp
  | snoc prior s hgap hd ih =>
    have hs := DegreeSix.Blocks.transfer_window_energy_drop q hd
    simp only [List.length_append,List.length_singleton,Nat.cast_add,Nat.cast_one]
    linarith

theorem smoothing_history_letters_window {D E : DegreeTable} {L : List SmoothingStep}
    (h : SmoothingHistory D L E) (q N : ℕ)
    (hD : ∀ r, q-N ≤ D r ∧ D r ≤ q+N) :
    ∀ s ∈ L, 2 ≤ s.gap ∧ s.gap ≤ 2*N := by
  induction h with
  | nil => simp
  | @snoc E L prior s hgap hd ih =>
    intro u hu
    rw [List.mem_append,List.mem_singleton] at hu
    rcases hu with hu | hu
    · exact ih hD u hu
    · subst u
      have hE := DegreeSix.Blocks.moves_bounds (smoothing_history_moves prior)
        (fun _ => q-N) (fun _ => q+N) hD
      have hb := DegreeSix.Blocks.degree_window_gap_bound q N E hE (s.mode,s.source) (s.mode,s.target)
      rw [hgap]
      constructor <;> omega

theorem smoothing_history_length_window {D E : DegreeTable} {L : List SmoothingStep}
    (h : SmoothingHistory D L E) (q N : ℕ)
    (hD : ∀ r, q-N ≤ D r ∧ D r ≤ q+N) : L.length ≤ 24*N^2 := by
  have he := smoothing_history_length_energy h (q : ℝ)
  have hb := DegreeSix.Blocks.window_energy_window_bound q N D hD
  have hn := DegreeSix.Blocks.window_energy_nonnegative (q : ℝ) E
  simp only [Fintype.card_prod,Fintype.card_fin,Nat.cast_mul,Nat.cast_ofNat] at hb
  have hl : (L.length : ℝ) ≤ 24*(N : ℝ)^2 := by nlinarith
  exact_mod_cast hl

theorem exists_bounded_balanced_smoothing (q N : ℕ) (D : DegreeTable)
    (hD : ∀ r, q-N ≤ D r ∧ D r ≤ q+N) :
    ∃ (E : DegreeTable) (L : List SmoothingStep), SmoothingHistory D L E ∧
      BalancedDegrees E ∧ L.length ≤ 24*N^2 ∧ (∀ s ∈ L, 2 ≤ s.gap ∧ s.gap ≤ 2*N) := by
  obtain ⟨E,h,hb⟩ := DegreeSix.Blocks.exists_balanced_moves (fun r : Fin 3 × Labels => r.1) D
  obtain ⟨L,hL⟩ := moves_smoothing_history h
  exact ⟨E,L,hL,fun t i j => hb (t,i) (t,j) rfl,
    smoothing_history_length_window hL q N hD,smoothing_history_letters_window hL q N hD⟩

end DegreeSix.Tensor
