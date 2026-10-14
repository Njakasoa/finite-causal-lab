import DegreeSix.ProfileBalancing

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralPopulation.Balancing
open scoped BigOperators

variable {M C : Type*} [Fintype M] [DecidableEq M]

abbrev Population (M C : Type*) := M → C → ℝ

def mix (a : ℝ) (n p : Population M C) : Population M C :=
  fun t c => (1-a)*n t c+a*p t c

def exchange (s t : M) (n : Population M C) : Population M C :=
  fun r c => n (Equiv.swap s t r) c

def transferDegrees (H : M → ℕ) (s t : M) : M → ℕ :=
  fun r => if r=s then H s-1 else if r=t then H t+1 else H r

def degreeMeasure (H : M → ℕ) : ℕ := ∑ t, (H t)^2

def transferWeight (H : M → ℕ) (s t : M) : ℝ := 1/((H s : ℝ)-(H t : ℝ))

def transferPopulation (H : M → ℕ) (s t : M) (n : Population M C) : Population M C :=
  mix (transferWeight H s t) n (exchange s t n)

theorem sum_pair_split {A : Type*} [AddCommMonoid A] (f : M → A) {s t : M} (hne : s≠t) :
    (∑ r, f r)=f s+f t+∑ r∈(Finset.univ.erase s).erase t, f r := by
  have hs : s∈(Finset.univ : Finset M) := Finset.mem_univ s
  have ht : t∈(Finset.univ : Finset M).erase s :=
    Finset.mem_erase.mpr ⟨Ne.symm hne,Finset.mem_univ t⟩
  rw [← Finset.add_sum_erase _ _ hs,← Finset.add_sum_erase _ _ ht]
  ac_rfl

omit [Fintype M] [DecidableEq M] in
theorem transfer_distinct {H : M → ℕ} {s t : M} (h : H t+2≤H s) : s≠t := by
  intro he; subst t; omega

omit [Fintype M] in
theorem transfer_pair_values {H : M → ℕ} {s t : M} (h : H t+2≤H s) :
    transferDegrees H s t s=H s-1 ∧ transferDegrees H s t t=H t+1 := by
  have hne := transfer_distinct h
  simp [transferDegrees,Ne.symm hne]

theorem transfer_measure_descent {H : M → ℕ} {s t : M} (h : H t+2≤H s) :
    degreeMeasure (transferDegrees H s t)<degreeMeasure H := by
  have hne := transfer_distinct h
  have hrest : (∑ r∈(Finset.univ.erase s).erase t, (transferDegrees H s t r)^2)=
      ∑ r∈(Finset.univ.erase s).erase t, (H r)^2 := by
    apply Finset.sum_congr rfl
    intro r hr
    have hrs : r≠s := (Finset.mem_erase.mp (Finset.mem_erase.mp hr).2).1
    have hrt : r≠t := (Finset.mem_erase.mp hr).1
    simp [transferDegrees,hrs,hrt]
  unfold degreeMeasure
  rw [sum_pair_split _ hne,sum_pair_split (fun r => (H r)^2) hne,
    (transfer_pair_values h).1,(transfer_pair_values h).2,hrest]
  have hs : H s-1+1=H s := Nat.sub_add_cancel (by omega)
  nlinarith

theorem transfer_degree_sum {H : M → ℕ} {s t : M} (h : H t+2≤H s) :
    (∑ r, transferDegrees H s t r)=∑ r, H r := by
  have hne := transfer_distinct h
  have hrest : (∑ r∈(Finset.univ.erase s).erase t, transferDegrees H s t r)=
      ∑ r∈(Finset.univ.erase s).erase t, H r := by
    apply Finset.sum_congr rfl
    intro r hr
    have hrs : r≠s := (Finset.mem_erase.mp (Finset.mem_erase.mp hr).2).1
    have hrt : r≠t := (Finset.mem_erase.mp hr).1
    simp [transferDegrees,hrs,hrt]
  rw [sum_pair_split _ hne,sum_pair_split H hne,
    (transfer_pair_values h).1,(transfer_pair_values h).2,hrest]
  omega

omit [Fintype M] [DecidableEq M] in
theorem transfer_weight_bounds {H : M → ℕ} {s t : M} (h : H t+2≤H s) :
    0≤transferWeight H s t ∧ transferWeight H s t≤1 := by
  have hr : (H t : ℝ)+2≤(H s : ℝ) := by exact_mod_cast h
  exact ⟨(DegreeSix.Coupling.balancing_weight hr).1,
    (DegreeSix.Coupling.balancing_weight hr).2.1⟩

/-- Every step is an explicitly constructed rational mixture of two mode rows. -/
inductive Moves : (M → ℕ) → Population M C → (M → ℕ) → Population M C → Prop
  | refl (H : M → ℕ) (n : Population M C) : Moves H n H n
  | step {H K : M → ℕ} {n p : Population M C}
      (prior : Moves H n K p) (s t : M) (h : K t+2≤K s) :
      Moves H n (transferDegrees K s t) (transferPopulation K s t p)

omit [Fintype M] in
theorem moves_trans {H K L : M → ℕ} {n p z : Population M C}
    (h : Moves H n K p) (h' : Moves K p L z) : Moves H n L z := by
  induction h' with
  | refl => exact h
  | step prior s t hd ih => exact .step (ih h) s t hd

theorem exists_balanced_moves (H : M → ℕ) (n : Population M C) :
    ∃ K p, Moves H n K p ∧ ∀ s t, K s≤K t+1 := by
  have aux : ∀ N : ℕ, ∀ H : M → ℕ, ∀ n : Population M C, degreeMeasure H=N →
      ∃ K p, Moves H n K p ∧ ∀ s t, K s≤K t+1 := by
    intro N
    induction N using Nat.strong_induction_on with
    | h N ih =>
      intro H n hN
      by_cases hb : ∀ s t, H s≤H t+1
      · exact ⟨H,n,.refl H n,hb⟩
      · push Not at hb
        obtain ⟨s,t,hd⟩ := hb
        have hd' : H t+2≤H s := by omega
        have hlt : degreeMeasure (transferDegrees H s t)<N := by
          rw [← hN]
          exact transfer_measure_descent hd'
        obtain ⟨K,p,hp,hb⟩ := ih _ hlt (transferDegrees H s t)
          (transferPopulation H s t n) rfl
        exact ⟨K,p,moves_trans (.step (.refl H n) s t hd') hp,hb⟩
  exact aux (degreeMeasure H) H n rfl

theorem moves_degree_sum {H K : M → ℕ} {n p : Population M C}
    (h : Moves H n K p) : (∑ r, K r)=∑ r, H r := by
  induction h with
  | refl => rfl
  | step prior s t hd ih => rw [transfer_degree_sum hd,ih]

def moment [Fintype C] (w : C → ℝ) (n : Population M C) (t : M) : ℝ := ∑ c, n t c*w c

omit [Fintype M] in
theorem moment_transfer [Fintype C] (w : C → ℝ) (H : M → ℕ) (s t r : M) (n : Population M C) :
    moment w (transferPopulation H s t n) r=
      (1-transferWeight H s t)*moment w n r+
        transferWeight H s t*moment w n (Equiv.swap s t r) := by
  simp [moment,transferPopulation,mix,exchange,add_mul,mul_assoc,
    Finset.sum_add_distrib,← Finset.mul_sum]

omit [Fintype M] in
theorem moment_transfer_degrees [Fintype C] (w : C → ℝ) {H : M → ℕ} {s t : M}
    {n : Population M C} (h : H t+2≤H s) (hn : ∀ r, moment w n r=(H r : ℝ)) :
    ∀ r, moment w (transferPopulation H s t n) r=(transferDegrees H s t r : ℝ) := by
  intro r
  have hr : (H t : ℝ)+2≤(H s : ℝ) := by exact_mod_cast h
  have hw := DegreeSix.Coupling.balancing_weight hr
  have hne := transfer_distinct h
  rw [moment_transfer,hn,hn]
  by_cases hrs : r=s
  · subst r
    rw [Equiv.swap_apply_left]
    change (1-1/((H s : ℝ)-(H t : ℝ)))*(H s : ℝ)+
      1/((H s : ℝ)-(H t : ℝ))*(H t : ℝ)=(transferDegrees H s t s : ℝ)
    rw [hw.2.2.1]
    simp only [transferDegrees,ite_true]
    simpa only [Nat.cast_one] using (Nat.cast_sub (R := ℝ) (by omega : 1≤H s)).symm
  by_cases hrt : r=t
  · subst r
    rw [Equiv.swap_apply_right]
    have ht : transferDegrees H s t t=H t+1 := by simp [transferDegrees,Ne.symm hne]
    rw [ht,Nat.cast_add,Nat.cast_one]
    unfold transferWeight
    nlinarith [hw.2.2.2]
  · rw [Equiv.swap_apply_of_ne_of_ne hrs hrt]
    simp only [transferDegrees,hrs,hrt,ite_false]
    ring

omit [Fintype M] in
theorem moves_moments [Fintype C] (w : C → ℝ) {H K : M → ℕ} {n p : Population M C}
    (h : Moves H n K p) (hn : ∀ r, moment w n r=(H r : ℝ)) :
    ∀ r, moment w p r=(K r : ℝ) := by
  induction h with
  | refl => exact hn
  | step prior s t hd ih => exact moment_transfer_degrees w hd (ih hn)

end DegreeSix.GeneralPopulation.Balancing
