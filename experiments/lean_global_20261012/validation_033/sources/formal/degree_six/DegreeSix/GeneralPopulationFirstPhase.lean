import DegreeSix.GeneralPopulationExchange
import DegreeSix.GeneralPopulationInvariants
import DegreeSix.GeneralPopulationCertificateOrder

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralPopulation.Balancing
open scoped BigOperators
open DegreeSix.GeneralPopulation.Dilation

variable {M C L : Type*} [Fintype M] [DecidableEq M] [Fintype C] [Fintype L]

theorem moves_certificate {u : L → C → ℝ} {allowed : L × (M → C) → Prop}
    {horizon : ℝ} {δ : C → ℝ} {R : ℝ}
    (ha : ∀ (π : M ≃ M) e, allowed (cellPermutation π e) ↔ allowed e)
    {H K : M → ℕ} {n p : Population M C} (h : Moves H n K p)
    (hc : Certificate Prod.snd Prod.fst u allowed horizon δ n R) :
    Certificate Prod.snd Prod.fst u allowed horizon δ p R := by
  induction h with
  | refl => exact hc
  | step prior s t hd ih =>
    rename_i K' n' p'
    have hprev := ih hc
    have hex := certificate_permutation (Equiv.swap s t) hprev (ha (Equiv.swap s t).symm)
    have hw := transfer_weight_bounds hd
    have hmix := certificate_mix hprev hex hw.1 hw.2
    have he : (1-transferWeight K' s t)*R+transferWeight K' s t*R=R := by ring
    change Certificate Prod.snd Prod.fst u allowed horizon δ
      (mixPopulation (transferWeight K' s t) p' (permPopulation (Equiv.swap s t) p')) R
    simpa only [he] using hmix

/-- The first PB phase for every finite collection of modes and categories.
    This constructs the terminating population chain and a real coupling witness;
    labeled disaggregation and canonical identification remain separate results. -/
theorem balanced_population_certificate {u : L → C → ℝ}
    {allowed : L × (M → C) → Prop} {horizon : ℝ} {δ : C → ℝ} {R : ℝ}
    (ha : ∀ (π : M ≃ M) e, allowed (cellPermutation π e) ↔ allowed e)
    (w : C → ℝ) (H : M → ℕ) (n : Population M C)
    (hc : Certificate Prod.snd Prod.fst u allowed horizon δ n R)
    (hm : ∀ r, moment w n r=(H r : ℝ)) (hr : Rational n) :
    ∃ K p, Certificate Prod.snd Prod.fst u allowed horizon δ p R ∧
      (∀ r, moment w p r=(K r : ℝ)) ∧ (∑ r, K r)=(∑ r, H r) ∧
      (∀ s t, K s≤K t+1) ∧ Rational p ∧ Nonnegative p ∧
      (∀ c, (∑ r, p r c)=∑ r, n r c) ∧
      (∀ v z, (∀ r, moment v n r=z) → ∀ r, moment v p r=z) ∧ Moves H n K p := by
  have hn : Nonnegative n := by
    obtain ⟨β,hβ,_⟩ := hc
    exact hβ.1
  obtain ⟨K,p,h,hb,hm',hs,hr',hp',hcat,hcom⟩ := exists_balanced_invariants w H n hm hr hn
  exact ⟨K,p,moves_certificate ha h hc,hm',hs,hb,hr',hp',hcat,hcom,h⟩

theorem clear_population_certificate {u : L → C → ℝ}
    {allowed : L × (M → C) → Prop} {horizon : ℝ} {δ : C → ℝ}
    {n : Population M C} {R : ℝ}
    (hc : Certificate Prod.snd Prod.fst u allowed horizon δ n R) (hr : Rational n) :
    ∃ s : ℕ, ∃ k : M → C → ℕ, 0<s ∧
      (∀ t c, (k t c : ℝ)=(s : ℝ)*n t c) ∧
      Certificate Prod.snd Prod.fst u allowed horizon δ (fun t c => (k t c : ℝ)) ((s : ℝ)*R) := by
  have hn : Nonnegative n := by
    obtain ⟨β,hβ,_⟩ := hc
    exact hβ.1
  obtain ⟨s,k,hs,hk⟩ := clear_denominators n hr hn
  have he : (fun t c => (k t c : ℝ))=(s : ℝ)•n := by
    funext t c; exact hk t c
  refine ⟨s,k,hs,hk,?_⟩
  rw [he]
  exact certificate_smul hc (by positivity)

/-- A real certificate is preserved through balancing and actual positive
    denominator clearing, without calling the fractional population integral. -/
theorem balanced_integral_population_certificate {u : L → C → ℝ}
    {allowed : L × (M → C) → Prop} {horizon : ℝ} {δ : C → ℝ} {R : ℝ}
    (ha : ∀ (π : M ≃ M) e, allowed (cellPermutation π e) ↔ allowed e)
    (w : C → ℝ) (H : M → ℕ) (n : Population M C)
    (hc : Certificate Prod.snd Prod.fst u allowed horizon δ n R)
    (hm : ∀ r, moment w n r=(H r : ℝ)) (hr : Rational n) :
    ∃ K p, ∃ s : ℕ, ∃ k : M → C → ℕ, 0<s ∧ Moves H n K p ∧
      (∀ a b, K a≤K b+1) ∧ (∑ r, K r)=(∑ r, H r) ∧
      (∀ t c, (k t c : ℝ)=(s : ℝ)*p t c) ∧
      (∀ r, (∑ c, (k r c : ℝ)*w c)=(s : ℝ)*(K r : ℝ)) ∧
      Certificate Prod.snd Prod.fst u allowed horizon δ (fun t c => (k t c : ℝ)) ((s : ℝ)*R) := by
  obtain ⟨K,p,hc',hm',hsum,hbal,hr',_,_,_,hmove⟩ := balanced_population_certificate ha w H n hc hm hr
  obtain ⟨s,k,hs,hk,hcert⟩ := clear_population_certificate hc' hr'
  refine ⟨K,p,s,k,hs,hmove,hbal,hsum,hk,?_,hcert⟩
  intro r
  rw [scaled_row_moment (fun _ c => w c) hk r]
  exact congrArg (fun a => (s : ℝ)*a) (hm' r)

/-- The true partial infimum decreases along the constructed population moves,
    including infeasible source models and infinite source energies. -/
theorem moves_partial_energy {u : L → C → ℝ} {allowed : L × (M → C) → Prop}
    {horizon : ℝ} {δ : C → ℝ}
    (ha : ∀ (π : M ≃ M) e, allowed (cellPermutation π e) ↔ allowed e)
    {H K : M → ℕ} {n p : Population M C} (h : Moves H n K p) :
    partialEnergy Prod.snd Prod.fst u allowed horizon δ p≤
      partialEnergy Prod.snd Prod.fst u allowed horizon δ n := by
  exact partial_energy_le_of_certificate_transport (fun R hc => moves_certificate ha h hc)

theorem balanced_population_extended_value {u : L → C → ℝ}
    {allowed : L × (M → C) → Prop} {horizon : ℝ} {δ : C → ℝ}
    (ha : ∀ (π : M ≃ M) e, allowed (cellPermutation π e) ↔ allowed e)
    (w : C → ℝ) (H : M → ℕ) (n : Population M C)
    (hm : ∀ r, moment w n r=(H r : ℝ)) (hr : Rational n) (hp : Nonnegative n) :
    ∃ K p, Moves H n K p ∧ (∀ s t, K s≤K t+1) ∧
      (∀ r, moment w p r=(K r : ℝ)) ∧ (∑ r, K r)=(∑ r, H r) ∧
      Rational p ∧ Nonnegative p ∧
      (∀ c, (∑ r, p r c)=∑ r, n r c) ∧
      (∀ v z, (∀ r, moment v n r=z) → ∀ r, moment v p r=z) ∧
      partialEnergy Prod.snd Prod.fst u allowed horizon δ p≤
        partialEnergy Prod.snd Prod.fst u allowed horizon δ n := by
  obtain ⟨K,p,h,hb,hm',hs,hr',hp',hcat,hcom⟩ := exists_balanced_invariants w H n hm hr hp
  exact ⟨K,p,h,hb,hm',hs,hr',hp',hcat,hcom,moves_partial_energy ha h⟩

end DegreeSix.GeneralPopulation.Balancing
