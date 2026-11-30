import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! A finite-population rounding bound on the diagonal overlap. For each public
mode, independent endpoints give a diagonal contribution at label i bounded by
the square of the mean of their two marginal probabilities at i. -/

set_option autoImplicit false
noncomputable section
namespace DegreeSix.SwitchedParallelLower
open scoped BigOperators

private theorem row_certificate {q : ℕ} (d x : Fin q → ℝ)
    (hd : ∀ i, 0 ≤ d i) (hx : ∀ i, 0 ≤ x i) (hn : ∑ i, x i = 1)
    (hb : ∀ i, d i ≤ (x i)^2) (p θ δ : ℝ)
    (hθ' : θ ≤ 1)
    (hid : θ*(1+p) = 2*p) (hδ : δ = 2*p*(1-p)) :
    ∃ e : Fin q → ℕ, ∀ w : Fin q → ℝ, (∀ i, 0 ≤ w i) → (∀ i, w i ≤ θ) →
      (∑ i, (1-w i)*d i) + (∑ i, w i*(e i : ℝ)) ≤
        1-δ+δ*(∑ i, (e i : ℝ)) := by
  classical
  have xi1 (i : Fin q) : x i ≤ 1 := by
    rw [← hn]
    exact Finset.single_le_sum (fun j _ => hx j) (Finset.mem_univ i)
  have no_mark (weak : ∑ i, d i ≤ 1-δ) :
      ∀ w : Fin q → ℝ, (∀ i, 0 ≤ w i) → ∑ i, (1-w i)*d i ≤ 1-δ := by
    intro w hw
    refine le_trans (Finset.sum_le_sum (fun i _ => ?_)) weak
    nlinarith only [mul_nonneg (hw i) (hd i)]
  by_cases weak : ∑ i, d i ≤ 1-δ
  · refine ⟨fun _ => 0, fun w hw _ => ?_⟩
    simpa using no_mark weak w hw
  have large : ∃ i, 1/2 < x i := by
    by_contra! small
    have hsum : ∑ i, d i ≤ ∑ i, (1/2 : ℝ)*x i := by
      refine Finset.sum_le_sum fun i _ => ?_
      nlinarith only [hb i, mul_nonneg (hx i) (sub_nonneg.mpr (small i))]
    rw [← Finset.mul_sum, hn] at hsum
    exact weak (by nlinarith only [hsum,hδ,sq_nonneg (p-1/2)])
  obtain ⟨i, hi⟩ := large
  have sx := Finset.sum_erase_add (s := Finset.univ) (f := x) (Finset.mem_univ i)
  rw [hn] at sx
  have sd := Finset.sum_erase_add (s := Finset.univ) (f := d) (Finset.mem_univ i)
  have rest : ∑ j ∈ Finset.univ.erase i, d j ≤ (1-x i)^2 := by
    calc
      _ ≤ ∑ j ∈ Finset.univ.erase i, (1-x i)*x j := by
        refine Finset.sum_le_sum fun j hj => ?_
        have hjx := Finset.single_le_sum (s := Finset.univ.erase i) (f := x)
          (fun k _ => hx k) hj
        nlinarith only [hb j, mul_nonneg (hx j) (show 0 ≤ 1-x i-x j by linarith)]
      _ = _ := by rw [← Finset.mul_sum, show ∑ j ∈ Finset.univ.erase i, x j = 1-x i by linarith]; ring
  have hip : p < x i := by
    by_contra! h
    apply weak
    nlinarith only [hd i, hb i,sd,rest,hδ,
      mul_nonneg (sub_nonneg.mpr h) (show 0 ≤ p+x i-1 by linarith)]
  have aff : (1-x i)^2 ≤ (1-θ)*(1-(x i)^2) := by
    have hv : 0 ≤ 2*x i-θ*(1+x i) := by
      nlinarith only [hid, mul_nonneg (show 0 ≤ 2-θ by linarith) (sub_nonneg.mpr hip.le)]
    nlinarith only [mul_nonneg (sub_nonneg.mpr (xi1 i)) hv]
  have hdi : d i ≤ 1 := by
    nlinarith only [hb i,mul_nonneg (sub_nonneg.mpr (xi1 i)) (show 0 ≤ 1+x i by linarith [hx i])]
  refine ⟨fun j => if j = i then 1 else 0, fun w hw hwt => ?_⟩
  simp only [mul_ite, Nat.cast_ite, Nat.cast_one, Nat.cast_zero, mul_one,
    mul_zero, Finset.sum_ite_eq', Finset.mem_univ, ite_true]
  have hsum : ∑ j, (1-w j)*d j = (∑ j, d j) - ∑ j, w j * d j := by
    simp only [sub_mul,one_mul,Finset.sum_sub_distrib]
  have single := Finset.single_le_sum (s := Finset.univ) (f := fun j => w j*d j)
      (fun j _ => mul_nonneg (hw j) (hd j)) (Finset.mem_univ i)
  rw [hsum]
  have bound := mul_le_mul_of_nonneg_left (sub_le_sub_left (hb i) 1) (sub_nonneg.mpr hθ')
  nlinarith only [sd,rest,aff,bound,single,
    mul_nonneg (sub_nonneg.mpr (hwt i)) (sub_nonneg.mpr hdi)]

private theorem integer_cap (k h : ℕ) (s θ : ℝ) (hs : 0 ≤ s) (hs' : s ≤ 1) (ht : 0 ≤ θ) :
    let δ := θ*(1-s)
    (if h < k then θ else 0)*((k : ℝ)-(h+s)) ≥ δ*((k : ℝ)-h) := by
  dsimp
  split_ifs with hl
  · have hk : (h : ℝ)+1 ≤ k := by exact_mod_cast Nat.succ_le_of_lt hl
    nlinarith only [mul_nonneg (mul_nonneg ht hs) (show 0 ≤ (k:ℝ)-h-1 by linarith)]
  · have hk : (k : ℝ) ≤ h := by exact_mod_cast (Nat.le_of_not_gt hl)
    nlinarith only [mul_nonneg (mul_nonneg ht (sub_nonneg.mpr hs')) (sub_nonneg.mpr hk)]

/-- The cutoff h is integral; p is the square root of the fractional capacity.
The conclusion is in units of one public mode (divide by M for TV). -/
theorem square_envelope_lower {M q h : ℕ} (d x : Fin M → Fin q → ℝ)
    (hd : ∀ m i, 0 ≤ d m i) (hx : ∀ m i, 0 ≤ x m i)
    (hn : ∀ m, ∑ i, x m i = 1) (hb : ∀ m i, d m i ≤ (x m i)^2)
    (p : ℝ) (hp : p ∈ Set.Icc 0 1) :
    ((M : ℝ) - q*h) * (2*p*(1-p)) ≤
      M - ∑ i, min ((h : ℝ) + p^2) (∑ m, d m i) := by
  classical
  let θ : ℝ := 2*p/(1+p)
  let δ : ℝ := 2*p*(1-p)
  have den : 0 < 1+p := by linarith [hp.1]
  have ht0 : 0 ≤ θ := div_nonneg (by linarith [hp.1]) den.le
  have ht1 : θ ≤ 1 := (div_le_one den).mpr (by linarith [hp.2])
  have he : θ*(1+p) = 2*p := div_mul_cancel₀ _ den.ne'
  have de : δ = θ*(1-p^2) := by
    dsimp [δ]
    calc 2*p*(1-p) = (θ*(1+p))*(1-p) := by rw [he]
         _ = _ := by ring
  choose mark hs using fun m => row_certificate (d m) (x m) (hd m) (hx m)
    (hn m) (hb m) p θ δ ht1 he rfl
  let k (i : Fin q) : ℕ := ∑ m, mark m i
  let w (i : Fin q) : ℝ := if h < k i then θ else 0
  have w0 (i) : 0 ≤ w i := by dsimp [w]; split_ifs <;> positivity
  have wθ (i) : w i ≤ θ := by dsimp [w]; split_ifs <;> linarith
  have kcast (i) : ∑ m, (mark m i : ℝ) = (k i : ℝ) := by simp [k]
  have capped (i : Fin q) :
      min ((h : ℝ)+p^2) (∑ m, d m i) ≤ w i*(h+p^2)+(1-w i)*(∑ m, d m i) := by
    have hl := mul_le_mul_of_nonneg_left
      (min_le_left ((h : ℝ)+p^2) (∑ m, d m i)) (w0 i)
    have hr := mul_le_mul_of_nonneg_left
      (min_le_right ((h : ℝ)+p^2) (∑ m, d m i)) (show 0 ≤ 1-w i by linarith [wθ i])
    linarith
  have cap := Finset.sum_le_sum (s := Finset.univ) (fun i _ => capped i)
  have rows := Finset.sum_le_sum (s := Finset.univ) (fun m _ => hs m w w0 wθ)
  have psq : p^2 ≤ 1 := by nlinarith [mul_nonneg (sub_nonneg.mpr hp.2) den.le]
  have ints := Finset.sum_le_sum (s := Finset.univ) (fun i (_ : i ∈ Finset.univ) =>
    integer_cap (k i) h (p^2) θ (sq_nonneg _) psq ht0)
  change (∑ i, θ*(1-p^2)*((k i : ℝ)-h)) ≤ ∑ i, w i*((k i : ℝ)-(h+p^2)) at ints
  rw [← de] at ints
  have weighted (f : Fin M → Fin q → ℝ) (v : Fin q → ℝ) :
      ∑ m, ∑ i, v i*f m i = ∑ i, v i*(∑ m, f m i) := by
    rw [Finset.sum_comm]; simp only [Finset.mul_sum]
  rw [Finset.sum_add_distrib] at cap
  simp only [Finset.sum_add_distrib, Finset.sum_const, Finset.card_univ, Fintype.card_fin,
    nsmul_eq_mul] at rows
  rw [weighted d (fun i => 1-w i), weighted (fun m i => (mark m i : ℝ)) w] at rows
  simp only [kcast,← Finset.mul_sum] at rows
  have summarks : ∑ m, ∑ i, (mark m i : ℝ) = ∑ i, (k i : ℝ) := by
    rw [Finset.sum_comm]; simp only [kcast]
  rw [summarks] at rows
  simp only [mul_sub,Finset.sum_sub_distrib,← Finset.mul_sum,Finset.sum_const,
    Finset.card_univ,Fintype.card_fin,nsmul_eq_mul] at ints
  change (↑M - ↑q*↑h)*δ ≤ _
  linarith only [cap,rows,ints]

/-- For independent endpoints use the arithmetic mean of their marginal rows. -/
theorem endpoint_lower {M q h : ℕ} (d a c : Fin M → Fin q → ℝ)
    (hd : ∀ m i, 0 ≤ d m i) (ha : ∀ m i, 0 ≤ a m i) (hc : ∀ m i, 0 ≤ c m i)
    (hna : ∀ m, ∑ i, a m i = 1) (hnc : ∀ m, ∑ i, c m i = 1)
    (hdiag : ∀ m i, d m i ≤ a m i * c m i) (p : ℝ) (hp : p ∈ Set.Icc 0 1) :
    ((M : ℝ) - q*h) * (2*p*(1-p)) ≤
      M - ∑ i, min ((h : ℝ)+p^2) (∑ m, d m i) := by
  apply square_envelope_lower d (fun m i => (a m i+c m i)/2) hd
      (fun m i => div_nonneg (add_nonneg (ha m i) (hc m i)) (by norm_num)) _ _ p hp
  · intro m
    simp only [div_eq_mul_inv, ← Finset.sum_mul, Finset.sum_add_distrib, hna, hnc]
    norm_num
  · intro m i
    nlinarith only [hdiag m i, sq_nonneg (a m i-c m i)]

/-- Uniform target on q labels and M equally likely public modes, with remainder r. -/
theorem remainder_error_lower {M q h r : ℕ} (hM : 0 < M) (hq : 0 < q)
    (hr : r < q) (hmodes : M = q*h+r)
    (d a c : Fin M → Fin q → ℝ) (hd : ∀ m i, 0 ≤ d m i)
    (ha : ∀ m i, 0 ≤ a m i) (hc : ∀ m i, 0 ≤ c m i)
    (hna : ∀ m, ∑ i, a m i = 1) (hnc : ∀ m, ∑ i, c m i = 1)
    (hdiag : ∀ m i, d m i ≤ a m i*c m i) :
    r*(2*Real.sqrt ((r : ℝ)/q)-2*((r : ℝ)/q))/M ≤
      1 - (∑ i, min ((M : ℝ)/q) (∑ m, d m i))/M := by
  have hm : (M : ℝ) = (q : ℝ)*h+r := by exact_mod_cast hmodes
  have hq' : 0 < (q : ℝ) := by exact_mod_cast hq
  have hM' : 0 < (M : ℝ) := by exact_mod_cast hM
  let p := Real.sqrt ((r : ℝ)/q)
  have hpsq : p^2 = (r : ℝ)/q := Real.sq_sqrt (by positivity)
  have hle : (r : ℝ)/q ≤ 1 := (div_le_one hq').mpr (by exact_mod_cast hr.le)
  have hp : p ∈ Set.Icc 0 1 := ⟨Real.sqrt_nonneg _, by nlinarith only [hpsq,hle,sq_nonneg (p-1)]⟩
  have cap : (h : ℝ) + p^2 = M/q := by
    rw [hpsq]; field_simp; linarith
  have hb := endpoint_lower (h := h) d a c hd ha hc hna hnc hdiag p hp
  rw [cap, show (M : ℝ)-q*h = r by linarith,
    show 2*p*(1-p) = 2*p-2*((r : ℝ)/q) by nlinarith only [hpsq]] at hb
  simpa only [sub_div, div_self hM'.ne'] using div_le_div_of_nonneg_right hb hM'.le

end DegreeSix.SwitchedParallelLower
