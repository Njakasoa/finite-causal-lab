import DegreeSix.GeneralIGLayerSlopes
import Mathlib.Algebra.Order.AbsoluteValue.Basic
import Mathlib.Data.Rat.Floor

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralPopulation.CP
open scoped BigOperators

def IntegerValued (x : ℝ) : Prop := ∃ z : ℤ, (z : ℝ)=x

/-- A nonnegative affine slope has an eventual lower bound precisely when
    its zero-slope intercept is nonnegative. No rounding of the intercept is used. -/
theorem affine_eventually_nonnegative {u v : ℝ} (hu : 0≤u)
    (hz : u=0 → 0≤v) :
    ∃ Q : ℕ, ∀ q : ℕ, Q≤q → 0≤u*(q : ℝ)+v := by
  by_cases h : u=0
  · exact ⟨0,fun _ _ => by simpa only [h,zero_mul,zero_add] using hz h⟩
  have hp : 0<u := lt_of_le_of_ne hu (Ne.symm h)
  obtain ⟨Q,hQ⟩ := exists_nat_gt (-v/u)
  refine ⟨Q,?_⟩
  intro q hq
  have hcast : (Q : ℝ)≤(q : ℝ) := by exact_mod_cast hq
  have hv := (div_lt_iff₀ hp).mp (hQ.trans_le hcast)
  nlinarith

theorem affine_eventually_bounded {u v σ : ℝ} (hu : u ∈ Set.Icc 0 1)
    (hzero : u=0 → 0≤v) (hone : u=1 → v≤σ) :
    ∃ Q : ℕ, ∀ q : ℕ, Q≤q → 0≤u*(q : ℝ)+v ∧ u*(q : ℝ)+v≤(q : ℝ)+σ := by
  obtain ⟨Q0,h0⟩ := affine_eventually_nonnegative hu.1 hzero
  have hz : 1-u=0 → 0≤σ-v := by intro h; exact sub_nonneg.mpr (hone (by linarith))
  obtain ⟨Q1,h1⟩ := affine_eventually_nonnegative (sub_nonneg.mpr hu.2) hz
  refine ⟨max Q0 Q1,?_⟩
  intro q hq
  have hlo := h0 q ((le_max_left Q0 Q1).trans hq)
  have hhi := h1 q ((le_max_right Q0 Q1).trans hq)
  exact ⟨hlo,by nlinarith⟩

/-- Persistent slope-zero/one conditions follow from one feasible index,
    independently of its size or congruence class. -/
theorem persistent_bounds_of_one_index {u v σ : ℝ} (q : ℕ)
    (hq : 0≤u*(q : ℝ)+v ∧ u*(q : ℝ)+v≤(q : ℝ)+σ) :
    (u=0 → 0≤v) ∧ (u=1 → v≤σ) := by
  constructor
  · intro h; simpa only [h,zero_mul,zero_add] using hq.1
  · intro h; rw [h,one_mul] at hq; linarith [hq.2]

/-- A single common natural threshold works for every vertex of a finite
    profile, including an empty vertex set. -/
theorem finite_affine_bounds_iff {V : Type*} [Fintype V]
    (u v σ : V → ℝ) (hu : ∀ x, u x ∈ Set.Icc 0 1) :
    (∃ Q : ℕ, ∀ q : ℕ, Q≤q → ∀ x,
      0≤u x*(q : ℝ)+v x ∧ u x*(q : ℝ)+v x≤(q : ℝ)+σ x) ↔
      (∀ x, u x=0 → 0≤v x) ∧ (∀ x, u x=1 → v x≤σ x) := by
  classical
  constructor
  · rintro ⟨Q,hQ⟩
    exact ⟨fun x => (persistent_bounds_of_one_index Q (hQ Q le_rfl x)).1,
      fun x => (persistent_bounds_of_one_index Q (hQ Q le_rfl x)).2⟩
  · rintro ⟨hzero,hone⟩
    have h : ∀ x, ∃ Q : ℕ, ∀ q : ℕ, Q≤q →
        0≤u x*(q : ℝ)+v x ∧ u x*(q : ℝ)+v x≤(q : ℝ)+σ x :=
      fun x => affine_eventually_bounded (hu x) (hzero x) (hone x)
    choose Q hQ using h
    refine ⟨Finset.univ.sup Q,?_⟩
    intro q hq x
    exact hQ x q ((Finset.le_sup (Finset.mem_univ x)).trans hq)

/-- Integer affine values propagate in both directions along a natural
    residue class if the period times the slope is integer. The period-zero
    identity is also valid; nonempty unbounded classes require P>0 separately. -/
theorem affine_integer_residue_iff {u v : ℝ} {P s q : ℕ}
    (hperiod : IntegerValued (u*(P : ℝ))) (hmod : q%P=s) :
    IntegerValued (u*(q : ℝ)+v) ↔ IntegerValued (u*(s : ℝ)+v) := by
  obtain ⟨z,hz⟩ := hperiod
  have hq : (q : ℝ)=(P : ℝ)*(q/P : ℕ)+(s : ℝ) := by
    have h := Nat.mod_add_div q P
    rw [hmod] at h
    exact_mod_cast (by omega : q=P*(q/P)+s)
  have he : u*(q : ℝ)+v=u*(s : ℝ)+v+(z : ℝ)*(q/P : ℕ) := by
    rw [hq]
    calc
      _=u*(s : ℝ)+v+(u*(P : ℝ))*(q/P : ℕ) := by ring
      _=_ := by rw [← hz]
  constructor
  · rintro ⟨w,hw⟩
    refine ⟨w-z*(q/P : ℕ),?_⟩
    simp only [Int.cast_sub,Int.cast_mul,Int.cast_natCast]
    linarith
  · rintro ⟨w,hw⟩
    refine ⟨w+z*(q/P : ℕ),?_⟩
    simp only [Int.cast_add,Int.cast_mul,Int.cast_natCast]
    rw [he,← hw]

end DegreeSix.GeneralPopulation.CP
