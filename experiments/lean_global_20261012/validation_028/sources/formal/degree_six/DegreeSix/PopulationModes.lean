import DegreeSix.PopulationCentering

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Populations
open scoped BigOperators

variable {C : Type*} [Fintype C]

def swap01Population (n : Population C) : Population C := ![n 1,n 0,n 2]
def swap12Population (n : Population C) : Population C := ![n 0,n 2,n 1]
def swap01Weights (β : CategoryWeights C) : CategoryWeights C := fun l a b c => β l b a c
def swap12Weights (β : CategoryWeights C) : CategoryWeights C := fun l a b c => β l a c b

theorem margin_swap01 (β : CategoryWeights C) (l : Fin 2) (t : Fin 3) (c : C) :
    categoryMargin (swap01Weights β) l t c=
      swap01Population (fun t => categoryMargin β l t) t c := by
  fin_cases t
  · rfl
  · rfl
  · change (∑ a, ∑ b, β l b a c)=∑ a, ∑ b, β l a b c
    exact Finset.sum_comm

theorem margin_swap12 (β : CategoryWeights C) (l : Fin 2) (t : Fin 3) (c : C) :
    categoryMargin (swap12Weights β) l t c=
      swap12Population (fun t => categoryMargin β l t) t c := by
  fin_cases t
  · change (∑ b, ∑ c', β l c c' b)=∑ b, ∑ c', β l c b c'
    exact Finset.sum_comm
  · rfl
  · rfl

theorem objective_swap01 (δ : C → ℝ) (n : Population C) (β : CategoryWeights C)
    (x : Population C) :
    objective δ (swap01Population n) (swap01Weights β) x=
      objective δ n β (swap01Population x) := by
  have hc (l : Fin 2) :
      (∑ a, ∑ b, ∑ c, swap01Weights β l a b c*(x 0 a+x 1 b+x 2 c)^2)=
      ∑ a, ∑ b, ∑ c, β l a b c*(x 1 a+x 0 b+x 2 c)^2 := by
    unfold swap01Weights
    rw [Finset.sum_comm]
    apply Finset.sum_congr rfl
    intro a _
    apply Finset.sum_congr rfl
    intro b _
    apply Finset.sum_congr rfl
    intro c _
    ring
  unfold objective
  rw [show (∑ l, ∑ a, ∑ b, ∑ c, swap01Weights β l a b c*(x 0 a+x 1 b+x 2 c)^2)=
    ∑ l, ∑ a, ∑ b, ∑ c, β l a b c*(x 1 a+x 0 b+x 2 c)^2 from
      Finset.sum_congr rfl (fun l _ => hc l)]
  let d (s t : Fin 3) : ℝ := ∑ c, n s c*(2*δ c*x t c-3*(x t c)^2)
  let e : ℝ := ∑ l, ∑ a, ∑ b, ∑ c, β l a b c*(x 1 a+x 0 b+x 2 c)^2
  simp only [Fin.sum_univ_three]
  change (d 1 0+d 0 1+d 2 2)+e=(d 0 1+d 1 0+d 2 2)+e
  ring

theorem objective_swap12 (δ : C → ℝ) (n : Population C) (β : CategoryWeights C)
    (x : Population C) :
    objective δ (swap12Population n) (swap12Weights β) x=
      objective δ n β (swap12Population x) := by
  have hc (l : Fin 2) :
      (∑ a, ∑ b, ∑ c, swap12Weights β l a b c*(x 0 a+x 1 b+x 2 c)^2)=
      ∑ a, ∑ b, ∑ c, β l a b c*(x 0 a+x 2 b+x 1 c)^2 := by
    unfold swap12Weights
    apply Finset.sum_congr rfl
    intro a _
    rw [Finset.sum_comm]
    apply Finset.sum_congr rfl
    intro b _
    apply Finset.sum_congr rfl
    intro c _
    ring
  unfold objective
  rw [show (∑ l, ∑ a, ∑ b, ∑ c, swap12Weights β l a b c*(x 0 a+x 1 b+x 2 c)^2)=
    ∑ l, ∑ a, ∑ b, ∑ c, β l a b c*(x 0 a+x 2 b+x 1 c)^2 from
      Finset.sum_congr rfl (fun l _ => hc l)]
  let d (s t : Fin 3) : ℝ := ∑ c, n s c*(2*δ c*x t c-3*(x t c)^2)
  let e : ℝ := ∑ l, ∑ a, ∑ b, ∑ c, β l a b c*(x 0 a+x 2 b+x 1 c)^2
  simp only [Fin.sum_univ_three]
  change (d 0 0+d 2 1+d 1 2)+e=(d 0 0+d 1 2+d 2 1)+e
  ring

theorem certificate_swap01 {u : Fin 2 → C → ℝ}
    {allowed : Fin 2 → C → C → C → Prop} {δ : C → ℝ} {n : Population C} {R : ℝ}
    (h : Certificate u allowed δ n R)
    (ha : ∀ l a b c, allowed l a b c ↔ allowed l b a c) :
    Certificate u allowed δ (swap01Population n) R := by
  obtain ⟨β,hβ,hR⟩ := h
  refine ⟨swap01Weights β,⟨fun l a b c => hβ.1 l b a c,?_,?_⟩,?_⟩
  · intro l a b c hn
    exact hβ.2.1 l b a c (fun hc => hn ((ha l a b c).mpr hc))
  · intro l t c
    rw [margin_swap01]
    fin_cases t
    · exact hβ.2.2 l 1 c
    · exact hβ.2.2 l 0 c
    · exact hβ.2.2 l 2 c
  · intro x
    rw [objective_swap01]
    exact hR (swap01Population x)

theorem certificate_swap12 {u : Fin 2 → C → ℝ}
    {allowed : Fin 2 → C → C → C → Prop} {δ : C → ℝ} {n : Population C} {R : ℝ}
    (h : Certificate u allowed δ n R)
    (ha : ∀ l a b c, allowed l a b c ↔ allowed l a c b) :
    Certificate u allowed δ (swap12Population n) R := by
  obtain ⟨β,hβ,hR⟩ := h
  refine ⟨swap12Weights β,⟨fun l a b c => hβ.1 l a c b,?_,?_⟩,?_⟩
  · intro l a b c hn
    exact hβ.2.1 l a c b (fun hc => hn ((ha l a b c).mpr hc))
  · intro l t c
    rw [margin_swap12]
    fin_cases t
    · exact hβ.2.2 l 0 c
    · exact hβ.2.2 l 2 c
    · exact hβ.2.2 l 1 c
  · intro x
    rw [objective_swap12]
    exact hR (swap12Population x)

def exchangePopulation (s t : Fin 3) (n : Population C) : Population C :=
  fun mode c => n (Equiv.swap s t mode) c

/-- Any pair of modes may be exchanged. Support invariance is explicit and
    layer slopes are fixed by category, as required by the population model. -/
theorem certificate_exchange {u : Fin 2 → C → ℝ}
    {allowed : Fin 2 → C → C → C → Prop} {δ : C → ℝ} {n : Population C} {R : ℝ}
    (h : Certificate u allowed δ n R)
    (ha01 : ∀ l a b c, allowed l a b c ↔ allowed l b a c)
    (ha12 : ∀ l a b c, allowed l a b c ↔ allowed l a c b) (s t : Fin 3) :
    Certificate u allowed δ (exchangePopulation s t n) R := by
  have h01 := certificate_swap01 h ha01
  have h12 := certificate_swap12 h ha12
  have h02 := certificate_swap01 (certificate_swap12 h01 ha12) ha01
  fin_cases s <;> fin_cases t
  all_goals first
    | convert h using 1; funext mode c; fin_cases mode <;> rfl
    | convert h01 using 1; funext mode c; fin_cases mode <;> rfl
    | convert h12 using 1; funext mode c; fin_cases mode <;> rfl
    | convert h02 using 1; funext mode c; fin_cases mode <;> rfl

/-- The genuine population comparison step used in global PB. It changes
    category populations and provides an actual feasible coupling witness. -/
theorem certificate_exchange_mix {u : Fin 2 → C → ℝ}
    {allowed : Fin 2 → C → C → C → Prop} {δ : C → ℝ} {n : Population C} {R a : ℝ}
    (h : Certificate u allowed δ n R)
    (ha01 : ∀ l i j k, allowed l i j k ↔ allowed l j i k)
    (ha12 : ∀ l i j k, allowed l i j k ↔ allowed l i k j)
    (s t : Fin 3) (ha : 0≤a) (ha' : a≤1) :
    Certificate u allowed δ (mixPopulation a n (exchangePopulation s t n)) R := by
  have h' := certificate_mix h (certificate_exchange h ha01 ha12 s t) ha ha'
  simpa only [show (1-a)*R+a*R=R by ring] using h'

end DegreeSix.Populations
