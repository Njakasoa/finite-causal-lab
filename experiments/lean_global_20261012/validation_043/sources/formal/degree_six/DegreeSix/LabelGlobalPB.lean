import DegreeSix.PopulationGlobalPB

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Balancing
open scoped BigOperators
open DegreeSix.Partitions

variable {I : Type*} [Fintype I] [DecidableEq I]

def taggedLabels (t : Fin 3) (i : I) : Fin 3 × I := (t,i)

theorem tagged_population_moment (w : (Fin 3 × I) → ℝ) (t : Fin 3) :
    Populations.moment w (fun r => count (taggedLabels r)) t=∑ i, w (t,i) := by
  exact sum_counts (taggedLabels t) w

theorem tagged_population_rational :
    Populations.RationalPopulation (fun t => count (taggedLabels (I := I) t)) := by
  intro t c
  refine ⟨((fiber (taggedLabels t) c).card : ℚ),?_⟩
  simp [count]

/-- Every labeled integer profile satisfying the explicit D6 degree
    conditions is compared to the canonical population. Labels need not
    already have a two-level degree pattern or any mode symmetry. -/
theorem labeled_global_certificate (k : ℕ) (side : Fin 3 → I → Fin 2)
    (D : (Fin 3 × I) → ℕ) (R : ℝ) (hcard : Fintype.card I=16)
    (hside0 : ∀ t, count (side t) 0=6) (hside1 : ∀ t, count (side t) 1=10)
    (hdeg : ∀ r, D r≤45*k+7+(side r.1 r.2).val)
    (hrow : ∀ t, (∑ i, D (t,i))=90*k+4)
    (hhigh : (∑ t, ∑ i, if side t i=1 then D (t,i) else 0)=90*k+4)
    (hc : ProfileCertificate sideTarget sideAllowed side
      (degreeCharge (referenceDegree k) side D) R) :
    Populations.Certificate Coupling.categoryTarget Coupling.categoryAllowed
      Coupling.categoryCharge (fun t c => (Coupling.population t c : ℝ)) R := by
  let n : Populations.Population (Fin 3 × I) := fun t => count (taggedLabels t)
  let b : (Fin 3 × I) → Fin 2 := fun r => side r.1 r.2
  let H : Fin 3 → ℕ := fun t => ∑ i, if side t i=1 then D (t,i) else 0
  have hr : Populations.RationalPopulation n := tagged_population_rational
  have hp : Populations.NonnegativePopulation n := fun t c => count_nonneg _ _
  have hn : ∀ t, (∑ c, n t c)=16 := by
    intro t
    have h := tagged_population_moment (I := I) (fun _ => (1 : ℝ)) t
    simpa only [Populations.moment,mul_one,Finset.sum_const,Finset.card_univ,
      nsmul_eq_mul,mul_one,hcard,Nat.cast_ofNat] using h
  have h0 : ∀ t, Populations.moment (fun c => if b c=0 then (1 : ℝ) else 0) n t=6 := by
    intro t
    rw [tagged_population_moment]
    exact (count_eq_indicator (side t) 0).symm.trans (hside0 t)
  have h1 : ∀ t, Populations.moment (fun c => if b c=1 then (1 : ℝ) else 0) n t=10 := by
    intro t
    rw [tagged_population_moment]
    exact (count_eq_indicator (side t) 1).symm.trans (hside1 t)
  have hm : ∀ t, Populations.moment (fun c => (D c : ℝ)) n t=(90*k+4 : ℕ) := by
    intro t
    rw [tagged_population_moment]
    exact_mod_cast hrow t
  have hH : ∀ t, Populations.moment (fun c => if b c=1 then (D c : ℝ) else 0) n t=(H t : ℝ) := by
    intro t
    rw [tagged_population_moment]
    simp only [b,H,Nat.cast_sum,Nat.cast_ite,Nat.cast_zero]
  have hcert : Populations.Certificate (fun l c => sideTarget l (b c))
      (fun l i j h => sideAllowed l (b i) (b j) (b h))
      (fun c => (D c : ℝ)-referenceDegree k (b c)) n R := by
    obtain ⟨B,hB,hR⟩ := hc
    apply (population_certificate_iff _ _ (taggedLabels (I := I))
      (fun c => side_targets_normalized (b c)) _ R).mp
    exact ⟨B,hB,hR⟩
  exact global_population_certificate k b D n H R hr hp hn h0 h1 hm hH hhigh hdeg hcert

/-- Global PB includes infinite energies and singular competitors. The
    conclusion is proved from arbitrary finite upper certificates using
    the order density of the embedded reals in EReal. -/
theorem labeled_global_energy_lower_bound {θ : ℝ} (hθ : θ ∈ Set.Ioo lower upper)
    (hf : thetaPoly.aeval θ=0) (k : ℕ) (side : Fin 3 → I → Fin 2)
    (D : (Fin 3 × I) → ℕ) (hcard : Fintype.card I=16)
    (hside0 : ∀ t, count (side t) 0=6) (hside1 : ∀ t, count (side t) 1=10)
    (hdeg : ∀ r, D r≤45*k+7+(side r.1 r.2).val)
    (hrow : ∀ t, (∑ i, D (t,i))=90*k+4)
    (hhigh : (∑ t, ∑ i, if side t i=1 then D (t,i) else 0)=90*k+4)
    {B : Populations.CategoryWeights I}
    (hB : LabeledFeasible sideTarget sideAllowed side B) :
    (pencilEnergy θ : EReal)≤labeledEnergy B (degreeCharge (referenceDegree k) side D) := by
  by_contra h
  obtain ⟨R,hR,hRE⟩ := EReal.exists_between_coe_real (lt_of_not_ge h)
  have hc : ProfileCertificate sideTarget sideAllowed side
      (degreeCharge (referenceDegree k) side D) R := by
    refine ⟨B,hB,fun p => ?_⟩
    apply EReal.coe_le_coe_iff.mp
    exact le_trans (le_iSup_of_le p le_rfl) hR.le
  have he := canonical_certificate_lower_bound hθ hf
    (labeled_global_certificate k side D R hcard hside0 hside1 hdeg hrow hhigh hc)
  exact (not_le_of_gt (EReal.coe_lt_coe_iff.mp hRE)) he

end DegreeSix.Balancing
