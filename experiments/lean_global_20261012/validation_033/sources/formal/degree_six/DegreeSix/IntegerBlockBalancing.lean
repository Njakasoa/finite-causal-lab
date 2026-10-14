import DegreeSix.LabelComparison

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Blocks
open scoped BigOperators

variable {J B : Type*} [Fintype J] [DecidableEq J]

def transfer (D : J → ℕ) (x y : J) : J → ℕ :=
  fun r => if r=x then D x-1 else if r=y then D y+1 else D r

def measure (D : J → ℕ) : ℕ := ∑ r, (D r)^2

omit [Fintype J] [DecidableEq J] in
theorem transfer_distinct {D : J → ℕ} {x y : J} (hd : D y+2≤D x) : x≠y := by
  intro he
  subst y
  omega

theorem sum_extract_pair {M : Type*} [AddCommMonoid M] (f : J → M) {x y : J} (hne : x≠y) :
    (∑ r, f r)=f x+f y+∑ r ∈ (Finset.univ.erase x).erase y, f r := by
  have hy : y ∈ Finset.univ.erase x := by simp [Ne.symm hne]
  calc
    _ = f x+∑ r ∈ Finset.univ.erase x, f r :=
      (Finset.add_sum_erase _ f (Finset.mem_univ x)).symm
    _ = f x+(f y+∑ r ∈ (Finset.univ.erase x).erase y, f r) := by
      rw [Finset.add_sum_erase _ f hy]
    _ = _ := (add_assoc _ _ _).symm

theorem sum_transfer_test {M : Type*} [AddCommMonoid M] (f : ℕ → M)
    (D : J → ℕ) {x y : J} (hne : x≠y) :
    (∑ r, f (transfer D x y r))=
      f (D x-1)+f (D y+1)+∑ r ∈ (Finset.univ.erase x).erase y, f (D r) := by
  have hr : (∑ r ∈ (Finset.univ.erase x).erase y, f (transfer D x y r))=
      ∑ r ∈ (Finset.univ.erase x).erase y, f (D r) := by
    apply Finset.sum_congr rfl
    intro r h
    have hy := (Finset.mem_erase.mp h).1
    have hx := (Finset.mem_erase.mp (Finset.mem_erase.mp h).2).1
    simp [transfer,hx,hy]
  rw [sum_extract_pair (fun r => f (transfer D x y r)) hne,hr]
  simp [transfer,Ne.symm hne]

theorem transfer_measure_descent {D : J → ℕ} {x y : J} (hd : D y+2≤D x) :
    measure (transfer D x y)<measure D := by
  have hne := transfer_distinct hd
  have hx : D x-1+1=D x := Nat.sub_add_cancel (by omega)
  unfold measure
  rw [sum_transfer_test (fun n => n^2) D hne,sum_extract_pair (fun r => (D r)^2) hne]
  nlinarith

theorem transfer_sum {D : J → ℕ} {x y : J} (hd : D y+2≤D x) :
    (∑ r, transfer D x y r)=∑ r, D r := by
  have hne := transfer_distinct hd
  rw [sum_transfer_test (fun n => n) D hne,sum_extract_pair D hne]
  omega

/-- Any linear block constraint is preserved when the two labels have the
    same weight. Indicator weights give each block's degree sum. -/
theorem transfer_weighted_sum (w : J → ℝ) {D : J → ℕ} {x y : J}
    (hd : D y+2≤D x) (hw : w x=w y) :
    (∑ r, (transfer D x y r : ℝ)*w r)=∑ r, (D r : ℝ)*w r := by
  have hne := transfer_distinct hd
  have hr : (∑ r ∈ (Finset.univ.erase x).erase y, (transfer D x y r : ℝ)*w r)=
      ∑ r ∈ (Finset.univ.erase x).erase y, (D r : ℝ)*w r := by
    apply Finset.sum_congr rfl
    intro r h
    have hy := (Finset.mem_erase.mp h).1
    have hx := (Finset.mem_erase.mp (Finset.mem_erase.mp h).2).1
    simp [transfer,hx,hy]
  rw [sum_extract_pair (fun r => (transfer D x y r : ℝ)*w r) hne,
    sum_extract_pair (fun r => (D r : ℝ)*w r) hne,hr]
  simp only [transfer,ite_true,Ne.symm hne,ite_false,
    Nat.cast_sub (by omega : 1≤D x),Nat.cast_add,Nat.cast_one,hw]
  ring

def Balanced (γ : J → B) (D : J → ℕ) : Prop :=
  ∀ x y, γ x=γ y → D x≤D y+1

inductive Moves (γ : J → B) : (J → ℕ) → (J → ℕ) → Prop
  | refl (D : J → ℕ) : Moves γ D D
  | step {D E : J → ℕ} (prior : Moves γ D E) (x y : J)
      (hγ : γ x=γ y) (hd : E y+2≤E x) : Moves γ D (transfer E x y)

omit [Fintype J] in
theorem moves_trans {γ : J → B} {D E F : J → ℕ} (h : Moves γ D E) (h' : Moves γ E F) :
    Moves γ D F := by
  induction h' with
  | refl => exact h
  | step prior x y hγ hd ih => exact .step ih x y hγ hd

/-- Terminating integer balancing on any finite collection of side/mode
    blocks, with no size or degree bound and no accessibility hypothesis. -/
theorem exists_balanced_moves (γ : J → B) (D : J → ℕ) :
    ∃ E, Moves γ D E ∧ Balanced γ E := by
  have aux : ∀ N : ℕ, ∀ D : J → ℕ, measure D=N → ∃ E, Moves γ D E ∧ Balanced γ E := by
    intro N
    induction N using Nat.strong_induction_on with
    | h N ih =>
      intro D hN
      by_cases hb : Balanced γ D
      · exact ⟨D,.refl D,hb⟩
      · unfold Balanced at hb
        push Not at hb
        obtain ⟨x,y,hγ,hd⟩ := hb
        have hd' : D y+2≤D x := by omega
        have hlt : measure (transfer D x y)<N := by
          rw [← hN]
          exact transfer_measure_descent hd'
        obtain ⟨E,hE,hb⟩ := ih _ hlt (transfer D x y) rfl
        exact ⟨E,moves_trans (.step (.refl D) x y hγ hd') hE,hb⟩
  exact aux (measure D) D rfl

theorem moves_sum {γ : J → B} {D E : J → ℕ} (h : Moves γ D E) :
    (∑ r, E r)=∑ r, D r := by
  induction h with
  | refl => rfl
  | step prior x y hγ hd ih => rw [transfer_sum hd,ih]

theorem moves_block_moment {γ : J → B} {D E : J → ℕ} (h : Moves γ D E) (w : B → ℝ) :
    (∑ r, (E r : ℝ)*w (γ r))=∑ r, (D r : ℝ)*w (γ r) := by
  induction h with
  | refl => rfl
  | step prior x y hγ hd ih => rw [transfer_weighted_sum (fun r => w (γ r)) hd (by rw [hγ]),ih]

omit [Fintype J] in
theorem transfer_bounds (γ : J → B) {D : J → ℕ} {x y : J}
    (hγ : γ x=γ y) (hd : D y+2≤D x) (L U : B → ℕ)
    (hD : ∀ r, L (γ r)≤D r ∧ D r≤U (γ r)) :
    ∀ r, L (γ r)≤transfer D x y r ∧ transfer D x y r≤U (γ r) := by
  intro r
  have hx := hD x
  have hy := hD y
  unfold transfer
  split_ifs with hrx hry
  · subst r
    rw [hγ] at hx ⊢
    omega
  · subst r
    rw [hγ] at hx
    omega
  · exact hD r

omit [Fintype J] in
theorem moves_bounds {γ : J → B} {D E : J → ℕ} (h : Moves γ D E)
    (L U : B → ℕ) (hD : ∀ r, L (γ r)≤D r ∧ D r≤U (γ r)) :
    ∀ r, L (γ r)≤E r ∧ E r≤U (γ r) := by
  induction h with
  | refl => exact hD
  | step prior x y hγ hd ih => exact transfer_bounds γ hγ hd L U ih

end DegreeSix.Blocks
