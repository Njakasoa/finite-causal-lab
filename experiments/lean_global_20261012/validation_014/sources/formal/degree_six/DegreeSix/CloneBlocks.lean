import DegreeSix.LabelBlockBalancing

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Partitions
open scoped BigOperators

variable {C S : Type*} [Fintype C] [DecidableEq C]

/-- Both PB balancing phases are constructed: balance mode moments, clear
    denominators, realize finite labels, then balance all degree blocks.
    Category charges are assumed to come from explicitly specified integer
    degrees. Final canonical identification and quotienting remain separate. -/
theorem balanced_clone_certificate (side : C → S) (a : S → ℝ) (d : C → ℕ)
    (u : Fin 2 → S → ℝ) (allowed : Fin 2 → S → S → S → Prop)
    (δ : C → ℝ) (R : ℝ) (w : C → ℝ) (H : Fin 3 → ℕ)
    (n : Populations.Population C) (N : ℕ) (L U : S → ℕ)
    (ha01 : ∀ l i j k, allowed l i j k ↔ allowed l j i k)
    (ha12 : ∀ l i j k, allowed l i j k ↔ allowed l i k j)
    (hu : ∀ c, u 0 c+u 1 c=1)
    (hdeg : ∀ c, (d c : ℝ)-a (side c)=δ c)
    (hbounds : ∀ c, L (side c)≤d c ∧ d c≤U (side c))
    (hc : Populations.Certificate (fun l c => u l (side c))
      (fun l i j k => allowed l (side i) (side j) (side k)) δ n R)
    (hm : ∀ r, Populations.moment w n r=(H r : ℝ))
    (hr : Populations.RationalPopulation n) (hp : Populations.NonnegativePopulation n)
    (hn : ∀ t, (∑ c, n t c)=(N : ℝ)) :
    ∃ K m, ∃ s : ℕ, 0<s ∧ ∃ g : Fin 3 → Fin (s*N) → C,
      ∃ E : (Fin 3 × Fin (s*N)) → ℕ,
        Populations.PopulationMoves H n K m ∧
        (∀ r t, K r≤K t+1) ∧ (∑ r, K r)=(∑ r, H r) ∧
        (∀ t c, count (g t) c=(s : ℝ)*m t c) ∧
        ProfileCertificate u allowed (fun t i => side (g t i))
          (degreeCharge a (fun t i => side (g t i)) E) ((s : ℝ)*R) ∧
        (∀ t i j, side (g t i)=side (g t j) → E (t,i)≤E (t,j)+1) ∧
        (∀ r, L (side (g r.1 r.2))≤E r ∧ E r≤U (side (g r.1 r.2))) ∧
        (∀ v : (Fin 3 × S) → ℝ,
          (∑ r, (E r : ℝ)*v (r.1,side (g r.1 r.2)))=
            (s : ℝ)*∑ t, ∑ c, m t c*(d c : ℝ)*v (t,side c)) ∧
        (∀ v z, (∀ r, Populations.moment v n r=z) → ∀ r, Populations.moment v m r=z) := by
  obtain ⟨K,m,hc',hm',hK,hb,hr',hp',hcat,hcom,hmove⟩ :=
    Populations.balanced_population_invariants
      (fun l i j k => ha01 l (side i) (side j) (side k))
      (fun l i j k => ha12 l (side i) (side j) (side k)) w H n hc hm hr hp
  have hn' : ∀ t, (∑ c, m t c)=(N : ℝ) := by
    simpa only [Populations.moment,mul_one] using
      hcom (fun _ => 1) (N : ℝ) (by simpa only [Populations.moment,mul_one] using hn)
  obtain ⟨s,hs,g,hg,B,hB,hR⟩ := rational_population_labeled_certificate N
    (fun c => hu (side c)) hc' hr' hp' hn'
  let G : Fin 3 → Fin (s*N) → S := fun t i => side (g t i)
  let D : (Fin 3 × Fin (s*N)) → ℕ := fun r => d (g r.1 r.2)
  have hcharge : degreeCharge a G D=(fun t i => δ (g t i)) := by
    funext t i
    exact hdeg (g t i)
  have hcD : ProfileCertificate u allowed G (degreeCharge a G D) ((s : ℝ)*R) := by
    refine ⟨B,hB,?_⟩
    rw [hcharge]
    exact hR
  obtain ⟨E,hcE,hbE,hbnd,hM,hE⟩ := exists_balanced_bounded_profile_certificate
    G a D ((s : ℝ)*R) (fun r => L r.2) (fun r => U r.2) hcD
    (fun r => hbounds (g r.1 r.2))
  refine ⟨K,m,s,hs,g,E,hmove,hb,hK,hg,hcE,hbE,hbnd,?_,hcom⟩
  intro v
  change (∑ r, (E r : ℝ)*v (blockKey G r))=_
  rw [hM v]
  rw [Fintype.sum_prod_type]
  change (∑ t, ∑ i, (d (g t i) : ℝ)*v (t,side (g t i)))=_
  calc
    _ = ∑ t, ∑ c, count (g t) c*((d c : ℝ)*v (t,side c)) :=
      Finset.sum_congr rfl (fun t _ => (sum_counts (g t)
        (fun c => (d c : ℝ)*v (t,side c))).symm)
    _ = _ := by simp only [hg,mul_assoc,← Finset.mul_sum]

end DegreeSix.Partitions
