import Mathlib.Algebra.Order.Floor.Semiring
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Each exceptional mode supplies independent uniform indices of sizes K and J
to its two endpoints. A deterministic threshold at each endpoint and agreement
with the left endpoint at the center preserve both same-output events. -/

set_option autoImplicit false
noncomputable section
namespace DegreeSix.SwitchedParallelDeterministic

def count (K : ℕ) (x : ℝ) : ℕ := ⌈(K : ℝ)*x⌉₊
def rate (K : ℕ) (x : ℝ) : ℝ := (count K x : ℝ)/K

theorem rate_bounds {K : ℕ} (hK : 0 < K) {x : ℝ} (hx : x ∈ Set.Icc 0 1) :
    count K x ≤ K ∧ x ≤ rate K x ∧ rate K x ≤ 1 ∧ rate K x - x ≤ 1/(K : ℝ) := by
  have k : (0 : ℝ) < K := by exact_mod_cast hK
  have hkx : (K : ℝ)*x ≤ K := by nlinarith [mul_nonneg k.le (sub_nonneg.mpr hx.2)]
  have hn : count K x ≤ K := Nat.ceil_le.mpr hkx
  have hl := Nat.le_ceil ((K : ℝ)*x)
  have hh := Nat.ceil_lt_add_one (mul_nonneg k.le hx.1)
  refine ⟨hn, (le_div_iff₀ k).mpr ?_, (div_le_one k).mpr (by exact_mod_cast hn), ?_⟩
  · simpa only [count, mul_comm x] using hl
  · unfold rate count
    rw [sub_le_iff_le_add]
    apply (div_le_iff₀ k).mpr
    rw [add_mul, one_div_mul_cancel k.ne']
    linarith

theorem threshold_card {K : ℕ} (hK : 0 < K) {x : ℝ} (hx : x ∈ Set.Icc 0 1) :
    ((Finset.range K).filter (fun i => i < count K x)).card = count K x := by
  have hn := (rate_bounds hK hx).1
  have he : (Finset.range K).filter (fun i => i < count K x) = Finset.range (count K x) := by
    ext i
    simp only [Finset.mem_range, Finset.mem_filter]
    exact ⟨And.right, fun hi => ⟨lt_of_lt_of_le hi hn, hi⟩⟩
  simp [he]

def loss (t p q : ℝ) : ℝ := (p-t)^2/p + (1-p)*(q-t^2/p)

theorem correction {K J : ℕ} (hK : 0 < K) (hJ : 0 < J) {t : ℝ}
    (ht : 0 < t) (ht1 : t ≤ 1) :
    let p := rate K t
    let q := rate J (t^2/p)
    t^2 ≤ p*q ∧ (1-t)^2 - (1-p)*(1-q) = loss t p q ∧
      0 ≤ loss t p q ∧ loss t p q ≤ 1/(t*(K : ℝ)^2) + 1/(J : ℝ) := by
  dsimp only
  let p := rate K t
  let q := rate J (t^2/p)
  obtain ⟨_,hpt,hp1,hpd⟩ := rate_bounds hK ⟨ht.le,ht1⟩
  change t ≤ p at hpt
  change p ≤ 1 at hp1
  change p-t ≤ 1/(K:ℝ) at hpd
  have hp := ht.trans_le hpt
  have hsq : t^2/p ≤ 1 := (div_le_one hp).mpr (by nlinarith [mul_nonneg ht.le (sub_nonneg.mpr ht1)])
  obtain ⟨_,hqt,_,hqd⟩ := rate_bounds hJ ⟨div_nonneg (sq_nonneg _) hp.le,hsq⟩
  change t^2/p ≤ q at hqt
  change q-t^2/p ≤ 1/(J:ℝ) at hqd
  change t^2 ≤ p*q ∧ (1-t)^2 - (1-p)*(1-q) = loss t p q ∧ _
  refine ⟨by linarith only [(div_le_iff₀ hp).mp hqt], ?_, ?_, ?_⟩
  · unfold loss; field_simp; ring
  · exact add_nonneg (div_nonneg (sq_nonneg _) hp.le)
      (mul_nonneg (sub_nonneg.mpr hp1) (sub_nonneg.mpr hqt))
  · have term : (p-t)^2 / p ≤ (1/(K : ℝ))^2 / t :=
      div_le_div₀ (by positivity) (pow_le_pow_left₀ (sub_nonneg.mpr hpt) hpd 2) ht hpt
    have aux : (1/(K : ℝ))^2 / t = 1/(t*(K : ℝ)^2) := by ring
    rw [aux] at term
    exact add_le_add term ((mul_le_of_le_one_left (sub_nonneg.mpr hqt)
      (show 1-p ≤ 1 by linarith)).trans hqd)

/-- Overlap in mode units after h pure modes per label, r distinct split
primaries and one secondary. Its two clipped terms correspond respectively to
each primary and to the combined secondary. -/
def overlap (h r : ℕ) (s p q : ℝ) : ℝ :=
  3*h + r*min s (p*q) + min s ((r:ℝ)*((1-p)*(1-q)))

theorem ternary_rounded_error {M h r K J : ℕ} (hM : 0 < M) (hm : M = 3*h+r)
    (hr : r = 1 ∨ r = 2) (hK : 0 < K) (hJ : 0 < J) :
    let s : ℝ := (r:ℝ)/3
    let t := Real.sqrt s
    let p := rate K t
    let q := rate J (s/p)
    1 - overlap h r s p q / M =
        (r:ℝ)/M * (2*(t-s) + loss t p q) ∧
      0 ≤ loss t p q ∧ loss t p q ≤ 1/(t*(K:ℝ)^2) + 1/(J:ℝ) := by
  dsimp only
  let s := (r:ℝ)/3
  let t := Real.sqrt s
  let p := rate K t
  let q := rate J (s/p)
  change 1 - overlap h r s p q / M = (r:ℝ)/M * (2*(t-s) + loss t p q) ∧ _
  have hs0 : 0 < s := by rcases hr with rfl | rfl <;> norm_num [s]
  have ts : t^2 = s := Real.sq_sqrt hs0.le
  have ht : 0 < t := Real.sqrt_pos.mpr hs0
  have ht1 : t ≤ 1 := by
    apply Real.sqrt_le_iff.mpr
    rcases hr with rfl | rfl <;> norm_num [s]
  have htHalf : 1/2 ≤ t := by
    apply (Real.le_sqrt (by norm_num) hs0.le).2
    rcases hr with rfl | rfl <;> norm_num [s]
  obtain ⟨hpq,hl,hn,hu⟩ := correction hK hJ ht ht1
  rw [ts] at hpq hl hn hu
  change s ≤ p*q at hpq
  change (1-t)^2 - (1-p)*(1-q) = loss t p q at hl
  change 0 ≤ loss t p q at hn
  have small : (1-t)^2 ≤ 1/4 := by
    nlinarith [mul_nonneg (sub_nonneg.mpr htHalf) (show 0 ≤ 3/2-t by linarith)]
  have cap : (r:ℝ)*((1-p)*(1-q)) ≤ s := by
    have hb : (1-p)*(1-q) ≤ 1/4 := by linarith
    have := mul_le_mul_of_nonneg_left hb (show (0:ℝ) ≤ r by positivity)
    dsimp [s]; linarith
  refine ⟨?_,hn,hu⟩
  unfold overlap
  rw [min_eq_left hpq, min_eq_right cap]
  have hm' : (M:ℝ) = 3*h+r := by exact_mod_cast hm
  have hM' : (M:ℝ) ≠ 0 := by exact_mod_cast hM.ne'
  field_simp
  nlinarith only [congrArg (fun z : ℝ => (r:ℝ)*z) hl,
    congrArg (fun z : ℝ => (r:ℝ)*z) ts,hm']

/-- With k=floor(n/3) left bits, both rounding costs are of order 1/4^k. -/
theorem bit_split_correction (n : ℕ) {t : ℝ} (ht : 1/2 ≤ t) (ht1 : t ≤ 1) :
    let K : ℕ := 2^(n/3)
    let J : ℕ := 2^(n-n/3)
    let p := rate K t
    let q := rate J (t^2/p)
    loss t p q ≤ 3/((K:ℝ)^2) := by
  dsimp only
  have bound := (correction (K := 2^(n/3)) (J := 2^(n-n/3))
      (by positivity) (by positivity) (show 0 < t by linarith) ht1).2.2.2
  push_cast at bound ⊢
  have sqpos : 0 < ((2:ℝ)^(n/3))^2 := by positivity
  have htpos : 0 < t := by linarith
  have first : 1/(t*((2:ℝ)^(n/3))^2) ≤ 2/((2:ℝ)^(n/3))^2 := by
    apply (div_le_div_iff₀ (mul_pos htpos sqpos) sqpos).mpr
    nlinarith only [mul_nonneg (show 0 ≤ 2*t-1 by linarith) sqpos.le]
  have powers : ((2:ℝ)^(n/3))^2 ≤ (2:ℝ)^(n-n/3) := by
    rw [← pow_mul]
    exact pow_le_pow_right₀ (by norm_num) (by omega)
  have second := one_div_le_one_div_of_le sqpos powers
  refine bound.trans ((add_le_add first second).trans_eq ?_)
  rw [← add_div]
  norm_num

end DegreeSix.SwitchedParallelDeterministic
