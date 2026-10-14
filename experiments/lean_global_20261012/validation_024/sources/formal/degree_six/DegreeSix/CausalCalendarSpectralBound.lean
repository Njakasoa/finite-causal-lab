import DegreeSix.CausalCalendarTensor

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Causal
open scoped BigOperators Classical
open DegreeSix.Coupling
variable {L : Type*} [Fintype L]

theorem cubic_amgm_nonnegative {a b c : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c) :
    27*(a*b*c) ≤ (a+b+c)^3 := by
  have h0 := mul_nonneg (show 0 ≤ a+b+c by positivity)
    (show 0 ≤ (a-b)^2+(b-c)^2+(c-a)^2 by positivity)
  have h1 := mul_nonneg ha (sq_nonneg (b-c))
  have h2 := mul_nonneg hb (sq_nonneg (c-a))
  have h3 := mul_nonneg hc (sq_nonneg (a-b))
  nlinarith only [h0,h1,h2,h3]

/-- A root-free incidence bound. Every weight and profile coordinate may
    vanish; no division or stationarity hypothesis is used. -/
theorem calendar_incidence_amgm (u v w x y z r : ℝ)
    (hu : 0 ≤ u) (hv : 0 ≤ v) (hw : 0 ≤ w)
    (hx : 0 ≤ x) (hy : 0 ≤ y) (hz : 0 ≤ z) (hr : 0 ≤ r)
    (hprod : r^3 ≤ u*v*w) :
    3*r*(x*y*z) ≤ u*x^3+v*y^3+w*z^3 := by
  have h := cubic_amgm_nonnegative (mul_nonneg hu (pow_nonneg hx 3))
    (mul_nonneg hv (pow_nonneg hy 3)) (mul_nonneg hw (pow_nonneg hz 3))
  have hm := mul_le_mul_of_nonneg_right hprod
    (show 0 ≤ 27*x^3*y^3*z^3 by positivity)
  have he : (3*r*(x*y*z))^3=27*r^3*x^3*y^3*z^3 := by ring
  have he' : 27*((u*x^3)*(v*y^3)*(w*z^3))=27*(u*v*w)*x^3*y^3*z^3 := by ring
  rw [he'] at h
  have hh : (3*r*(x*y*z))^3 ≤ (u*x^3+v*y^3+w*z^3)^3 := by
    rw [he]
    nlinarith only [hm,h]
  exact (pow_le_pow_iff_left₀ (by positivity) (by positivity)
    (by decide : (3 : ℕ) ≠ 0)).mp hh

theorem calendar_mode_weighted_sum_le_one (f : Calendar L D6State)
    (b : CalendarEmissions L D6State) (p : Potential) (hp : p∈Tensor.unitDomain)
    (t : Fin 3) :
    (∑ i, b t (f t i) i*(p t (f t i))^3) ≤ 1 := by
  calc
    _ ≤ ∑ i, ∑ s, b t s i*(p t s)^3 := by
      apply Finset.sum_le_sum
      intro i _
      exact Finset.single_le_sum
        (fun s _ => mul_nonneg ((b t s).nonnegative i) (pow_nonneg (hp.1 t s) _))
        (Finset.mem_univ (f t i))
    _ = ∑ s, (p t s)^3 := by
      rw [Finset.sum_comm]
      apply Finset.sum_congr rfl
      intro s _
      rw [← Finset.sum_mul,(b t s).normalized,one_mul]
    _ = 1 := hp.2 t

theorem calendar_evaluate (f : Calendar L D6State) (p : Potential) :
    Tensor.evaluate (Tensor.castTensor (calendarTensor f)) p=
      ∑ i, p 0 (f 0 i)*p 1 (f 1 i)*p 2 (f 2 i) := by
  exact calendar_tensor_sum f _

/-- Necessary bound for every calendar, even without block support. The
    norm is the actual maximum over three independent nonnegative profiles. -/
theorem calendar_spectral_bound (f : Calendar L D6State)
    (b : CalendarEmissions L D6State) (r : ℝ) (hr : 0 ≤ r)
    (hs : ∀ i, r^3 ≤ b 0 (f 0 i) i*(b 1 (f 1 i) i*b 2 (f 2 i) i)) :
    r*Tensor.norm (Tensor.castTensor (calendarTensor f)) ≤ 1 := by
  obtain ⟨p,hp,_,he⟩ := Tensor.norm_maximizer (Tensor.castTensor (calendarTensor f))
  have h : 3*r*(Tensor.evaluate (Tensor.castTensor (calendarTensor f)) p) ≤
      (∑ i, b 0 (f 0 i) i*(p 0 (f 0 i))^3)+
      (∑ i, b 1 (f 1 i) i*(p 1 (f 1 i))^3)+
      (∑ i, b 2 (f 2 i) i*(p 2 (f 2 i))^3) := by
    rw [calendar_evaluate,Finset.mul_sum,← Finset.sum_add_distrib,← Finset.sum_add_distrib]
    apply Finset.sum_le_sum
    intro i _
    apply calendar_incidence_amgm _ _ _ _ _ _ r
      ((b 0 (f 0 i)).nonnegative i) ((b 1 (f 1 i)).nonnegative i)
      ((b 2 (f 2 i)).nonnegative i) (hp.1 0 _) (hp.1 1 _) (hp.1 2 _) hr
    simpa only [mul_assoc] using hs i
  rw [← he] at h
  have h0 := calendar_mode_weighted_sum_le_one f b p hp 0
  have h1 := calendar_mode_weighted_sum_le_one f b p hp 1
  have h2 := calendar_mode_weighted_sum_le_one f b p hp 2
  linarith

end DegreeSix.Causal
