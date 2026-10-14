import DegreeSix.GeneralPopulationConvex

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralPopulation
open scoped BigOperators

variable {Mode Category Cell Layer : Type*}
variable [Fintype Mode] [Fintype Category] [Fintype Cell]

/-- The actual partial infimum over feasible cell masses. An empty feasible set
    has value `+∞`. Feasible couplings of infinite energy are retained. -/
def partialEnergy (incidence : Cell → Mode → Category) (layer : Cell → Layer)
    (u : Layer → Category → ℝ) (allowed : Cell → Prop) (horizon : ℝ)
    (δ : Category → ℝ) (n : Population Mode Category) : EReal :=
  ⨅ β : {β : Weights Cell // Feasible incidence layer u allowed n β},
    energy incidence horizon δ n β.val

theorem partial_energy_nonneg (incidence : Cell → Mode → Category) (layer : Cell → Layer)
    (u : Layer → Category → ℝ) (allowed : Cell → Prop) (horizon : ℝ)
    (δ : Category → ℝ) (n : Population Mode Category) :
    0 ≤ partialEnergy incidence layer u allowed horizon δ n := by
  apply le_iInf
  intro β
  exact energy_nonneg incidence horizon δ n β.val

theorem partial_energy_ne_bot (incidence : Cell → Mode → Category) (layer : Cell → Layer)
    (u : Layer → Category → ℝ) (allowed : Cell → Prop) (horizon : ℝ)
    (δ : Category → ℝ) (n : Population Mode Category) :
    partialEnergy incidence layer u allowed horizon δ n ≠ ⊥ := by
  exact ne_of_gt (lt_of_lt_of_le (EReal.bot_lt_coe 0)
    (partial_energy_nonneg incidence layer u allowed horizon δ n))

theorem partial_energy_le_of_feasible {incidence : Cell → Mode → Category} {layer : Cell → Layer}
    {u : Layer → Category → ℝ} {allowed : Cell → Prop} {horizon : ℝ}
    {δ : Category → ℝ} {n : Population Mode Category} {β : Weights Cell}
    (hβ : Feasible incidence layer u allowed n β) :
    partialEnergy incidence layer u allowed horizon δ n ≤ energy incidence horizon δ n β := by
  unfold partialEnergy
  exact iInf_le (fun γ : {β : Weights Cell // Feasible incidence layer u allowed n β} =>
    energy incidence horizon δ n γ.val) ⟨β,hβ⟩

theorem partial_energy_le_of_certificate {incidence : Cell → Mode → Category} {layer : Cell → Layer}
    {u : Layer → Category → ℝ} {allowed : Cell → Prop} {horizon : ℝ}
    {δ : Category → ℝ} {n : Population Mode Category} {R : ℝ}
    (h : Certificate incidence layer u allowed horizon δ n R) :
    partialEnergy incidence layer u allowed horizon δ n ≤ (R : EReal) := by
  obtain ⟨β,hβ,hR⟩ := h
  exact (partial_energy_le_of_feasible hβ).trans
    ((bound_iff_energy_le incidence horizon δ n β R).mp hR)

theorem partial_energy_lt_iff (incidence : Cell → Mode → Category) (layer : Cell → Layer)
    (u : Layer → Category → ℝ) (allowed : Cell → Prop) (horizon : ℝ)
    (δ : Category → ℝ) (n : Population Mode Category) (R : EReal) :
    partialEnergy incidence layer u allowed horizon δ n < R ↔
      ∃ β, Feasible incidence layer u allowed n β ∧ energy incidence horizon δ n β < R := by
  simp only [partialEnergy,iInf_lt_iff,Subtype.exists,exists_prop]

/-- Approximate minimizers are obtained from the actual infimum. The strict
    upper threshold is essential: no attainment at the infimum is asserted. -/
theorem certificate_of_partial_energy_lt {incidence : Cell → Mode → Category} {layer : Cell → Layer}
    {u : Layer → Category → ℝ} {allowed : Cell → Prop} {horizon : ℝ}
    {δ : Category → ℝ} {n : Population Mode Category} {R : ℝ}
    (h : partialEnergy incidence layer u allowed horizon δ n < (R : EReal)) :
    Certificate incidence layer u allowed horizon δ n R := by
  obtain ⟨β,hβ,hR⟩ :=
    (partial_energy_lt_iff incidence layer u allowed horizon δ n R).mp h
  exact ⟨β,hβ,(bound_iff_energy_le incidence horizon δ n β R).mpr hR.le⟩

/-- Finiteness is equivalent to the existence of one genuine finite bound
    certificate. This equivalence also handles an empty feasible set correctly. -/
theorem partial_energy_ne_top_iff (incidence : Cell → Mode → Category) (layer : Cell → Layer)
    (u : Layer → Category → ℝ) (allowed : Cell → Prop) (horizon : ℝ)
    (δ : Category → ℝ) (n : Population Mode Category) :
    partialEnergy incidence layer u allowed horizon δ n ≠ ⊤ ↔
      ∃ R : ℝ, Certificate incidence layer u allowed horizon δ n R := by
  constructor
  · intro h
    obtain ⟨R,hR,_⟩ := EReal.exists_between_coe_real (lt_top_iff_ne_top.mpr h)
    exact ⟨R,certificate_of_partial_energy_lt hR⟩
  · rintro ⟨R,hR⟩
    exact ne_top_of_le_ne_top (EReal.coe_ne_top R) (partial_energy_le_of_certificate hR)

theorem partial_energy_eq_top_iff (incidence : Cell → Mode → Category) (layer : Cell → Layer)
    (u : Layer → Category → ℝ) (allowed : Cell → Prop) (horizon : ℝ)
    (δ : Category → ℝ) (n : Population Mode Category) :
    partialEnergy incidence layer u allowed horizon δ n = ⊤ ↔
      ¬∃ R : ℝ, Certificate incidence layer u allowed horizon δ n R := by
  simpa only [ne_eq,not_not] using
    not_congr (partial_energy_ne_top_iff incidence layer u allowed horizon δ n)

/-- A finite upper bound on the actual infimum is equivalent to arbitrarily
    close genuine certificates. Equality never claims an attained minimizer. -/
theorem partial_energy_le_iff_approx (incidence : Cell → Mode → Category) (layer : Cell → Layer)
    (u : Layer → Category → ℝ) (allowed : Cell → Prop) (horizon : ℝ)
    (δ : Category → ℝ) (n : Population Mode Category) (R : ℝ) :
    partialEnergy incidence layer u allowed horizon δ n ≤ (R : EReal) ↔
      ∀ ε : ℝ, 0 < ε → Certificate incidence layer u allowed horizon δ n (R+ε) := by
  constructor
  · intro h ε hε
    apply certificate_of_partial_energy_lt
    exact h.trans_lt (EReal.coe_lt_coe_iff.mpr (by linarith))
  · intro h
    by_contra hn
    obtain ⟨S,hRS,hS⟩ := EReal.exists_between_coe_real (lt_of_not_ge hn)
    have hε : 0 < S-R := by
      have hh := EReal.coe_lt_coe_iff.mp hRS
      linarith
    have hcert := h (S-R) hε
    have hh := partial_energy_le_of_certificate hcert
    have hsum : R+(S-R)=S := by ring
    rw [hsum] at hh
    exact (not_le_of_gt hS) hh

theorem partial_energy_mix_le_finite {incidence : Cell → Mode → Category} {layer : Cell → Layer}
    {u : Layer → Category → ℝ} {allowed : Cell → Prop} {horizon : ℝ}
    {δ : Category → ℝ} (n m : Population Mode Category) {a : ℝ}
    (ha : 0 ≤ a) (ha' : a ≤ 1)
    (hn : partialEnergy incidence layer u allowed horizon δ n ≠ ⊤)
    (hm : partialEnergy incidence layer u allowed horizon δ m ≠ ⊤) :
    partialEnergy incidence layer u allowed horizon δ (mixPopulation a n m) ≤
      ((1-a : ℝ) : EReal)*partialEnergy incidence layer u allowed horizon δ n+
      (a : EReal)*partialEnergy incidence layer u allowed horizon δ m := by
  have en := EReal.coe_toReal hn (partial_energy_ne_bot incidence layer u allowed horizon δ n)
  have em := EReal.coe_toReal hm (partial_energy_ne_bot incidence layer u allowed horizon δ m)
  rw [← en,← em,← EReal.coe_mul,← EReal.coe_mul,← EReal.coe_add]
  apply (partial_energy_le_iff_approx incidence layer u allowed horizon δ _ _).mpr
  intro ε hε
  have hnε := (partial_energy_le_iff_approx incidence layer u allowed horizon δ n _).mp
    (le_of_eq en.symm) ε hε
  have hmε := (partial_energy_le_iff_approx incidence layer u allowed horizon δ m _).mp
    (le_of_eq em.symm) ε hε
  have h := certificate_mix hnε hmε ha ha'
  convert h using 1 <;> ring

end DegreeSix.GeneralPopulation
