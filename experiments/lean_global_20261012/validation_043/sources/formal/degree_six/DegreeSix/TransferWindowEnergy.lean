import DegreeSix.IntegerBlockBalancing

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Blocks
open scoped BigOperators

variable {J B : Type*} [Fintype J] [DecidableEq J]

def windowEnergy (q : ℝ) (D : J → ℕ) : ℝ := ∑ r, ((D r : ℝ)-q)^2

omit [DecidableEq J] in
theorem window_energy_nonnegative (q : ℝ) (D : J → ℕ) : 0 ≤ windowEnergy q D :=
  Finset.sum_nonneg (fun _ _ => sq_nonneg _)

/-- Exact descent in a translated energy; the reference level q need not
    be integral or positive. No bound on the initial degrees is assumed. -/
theorem transfer_window_energy (q : ℝ) {D : J → ℕ} {x y : J} (hd : D y+2 ≤ D x) :
    windowEnergy q (transfer D x y)=windowEnergy q D-2*((D x : ℝ)-(D y : ℝ)-1) := by
  have hne := transfer_distinct hd
  have hx : 1 ≤ D x := by omega
  unfold windowEnergy
  rw [sum_transfer_test (fun n => ((n : ℝ)-q)^2) D hne,
    sum_extract_pair (fun r => ((D r : ℝ)-q)^2) hne]
  simp only [Nat.cast_sub hx,Nat.cast_add,Nat.cast_one]
  ring

theorem transfer_window_energy_drop (q : ℝ) {D : J → ℕ} {x y : J}
    (hd : D y+2 ≤ D x) : windowEnergy q (transfer D x y)+2 ≤ windowEnergy q D := by
  rw [transfer_window_energy q hd]
  have hr : (D y : ℝ)+2 ≤ D x := by exact_mod_cast hd
  linarith

theorem moves_window_energy_le {γ : J → B} {D E : J → ℕ} (h : Moves γ D E) (q : ℝ) :
    windowEnergy q E ≤ windowEnergy q D := by
  induction h with
  | refl => rfl
  | step prior x y hγ hd ih =>
    have hs := transfer_window_energy_drop q hd
    linarith

omit [Fintype J] [DecidableEq J] in
theorem degree_window_gap_bound (q N : ℕ) (D : J → ℕ)
    (hD : ∀ r, q-N ≤ D r ∧ D r ≤ q+N) (x y : J) : D x-D y ≤ 2*N := by
  have hx := hD x
  have hy := hD y
  omega

omit [Fintype J] [DecidableEq J] in
theorem degree_window_coordinate_square (q N : ℕ) (D : J → ℕ)
    (hD : ∀ r, q-N ≤ D r ∧ D r ≤ q+N) (r : J) :
    ((D r : ℝ)-(q : ℝ))^2 ≤ (N : ℝ)^2 := by
  have hu : D r ≤ q+N := (hD r).2
  have hl : q ≤ D r+N := by have h := (hD r).1; omega
  have hur : (D r : ℝ) ≤ (q : ℝ)+N := by exact_mod_cast hu
  have hlr : (q : ℝ) ≤ (D r : ℝ)+N := by exact_mod_cast hl
  have hn : (0 : ℝ) ≤ N := Nat.cast_nonneg N
  nlinarith only [hur,hlr,hn]

omit [DecidableEq J] in
theorem window_energy_window_bound (q N : ℕ) (D : J → ℕ)
    (hD : ∀ r, q-N ≤ D r ∧ D r ≤ q+N) :
    windowEnergy q D ≤ (Fintype.card J : ℝ)*(N : ℝ)^2 := by
  calc
    _ ≤ ∑ _r : J, (N : ℝ)^2 :=
      Finset.sum_le_sum (fun r _ => degree_window_coordinate_square q N D hD r)
    _ = _ := by simp

end DegreeSix.Blocks
