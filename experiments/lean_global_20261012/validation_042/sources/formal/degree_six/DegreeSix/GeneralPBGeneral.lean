import DegreeSix.GeneralPBReturnCentered
import DegreeSix.GeneralPBCanonicalCP
import DegreeSix.GeneralPBCanonicalPeriodicity
import DegreeSix.GeneralPBFeasible
import DegreeSix.GeneralPBMinimum

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralPopulation.PBGeneral
open scoped BigOperators
open Labeled

/-- The true labeled partial infimum of an actual canonical four-category
    profile at its own finite-q relaxed fractions. -/
def canonicalValue {m T r q : ℕ} (gcan : Fin T → Fin m → Fin 4)
    (allowed : Fin 2 × (Fin T → Fin 2) → Prop) (horizon : ℝ) : EReal :=
  labeledPartialEnergy (PBCanonical.canonicalSide gcan) (IG.sideSlope m T r)
    allowed horizon
    (PBCanonical.canonicalCharge
      (PBCanonical.degreeFraction (IG.relaxedLowDegree m T r q))
      (PBCanonical.degreeFraction (IG.relaxedHighDegree m T r q)) gcan)

/-- Eventual CP feasibility on one explicit residue class. The charges and
    original labels are fixed as q varies; the tensors may vary with q. -/
def EventuallyCP (m T r P s : ℕ) (side : Fin T → Fin m → Fin 2)
    (δ : Fin T → Fin m → ℝ) : Prop :=
  ∃ Q : ℕ, ∀ q : ℕ, Q≤q → q%P=s → GeneralCP.IGProfileFeasible m T r q side δ

/-- All actual labeled partial-infimum values from arbitrary profiles that
    are eventually CP feasible on the same residue class. -/
def eventualClassValues (m T r P s : ℕ)
    (allowed : Fin 2 × (Fin T → Fin 2) → Prop) (horizon : ℝ) : Set EReal :=
  {v | ∃ side : Fin T → Fin m → Fin 2, ∃ δ : Fin T → Fin m → ℝ,
    (∀ t, (∑ i, (side t i).val)=r) ∧ EventuallyCP m T r P s side δ ∧
      v=labeledPartialEnergy side (IG.sideSlope m T r) allowed horizon δ}

def eventualCenteredClassValues (m T r P s : ℕ)
    (allowed : Fin 2 × (Fin T → Fin 2) → Prop) (horizon : ℝ) : Set EReal :=
  {v | ∃ side : Fin T → Fin m → Fin 2, ∃ δ : Fin T → Fin m → ℝ,
    (∀ t, (∑ i, (side t i).val)=r) ∧ EventuallyCP m T r P s side δ ∧
      v=Labeled.Centering.centeredPartialEnergy side (IG.sideSlope m T r)
        allowed horizon δ}

theorem exists_large_residue {P s M : ℕ} (hP : 0<P) (hs : s<P) :
    ∃ q : ℕ, M≤q ∧ q%P=s := by
  refine ⟨s+M*P,?_,?_⟩
  · have hle : M*1≤M*P := Nat.mul_le_mul_left M hP
    omega
  · simp [Nat.add_mod, Nat.mod_eq_of_lt hs]

theorem vertex_period_of_side_period {m T r P : ℕ}
    (side : Fin T → Fin m → Fin 2)
    (hPL : CP.IntegerValued (IG.lowSlope0 m T r*(P : ℝ)))
    (hPH : CP.IntegerValued (IG.highSlope0 m T r*(P : ℝ))) :
    ∀ t i, CP.IntegerValued (GeneralCP.igVertexSlope m T r side t i*(P : ℝ)) := by
  intro t i
  by_cases hi : side t i=1
  · simpa only [GeneralCP.igVertexSlope,hi,ite_true] using hPH
  · simpa only [GeneralCP.igVertexSlope,hi,ite_false] using hPL

theorem eventually_cp_centered {m T r P s : ℕ}
    (hm : 2≤m) (hT : 2≤T) (hr : 0<r) (hrm : r<m)
    (hP : 0<P) (hs : s<P)
    (side : Fin T → Fin m → Fin 2)
    (hside : ∀ t, (∑ i, (side t i).val)=r)
    (δ : Fin T → Fin m → ℝ)
    (hCP : EventuallyCP m T r P s side δ) :
    Labeled.Centering.Centered δ := by
  obtain ⟨Q,hQ⟩ := hCP
  obtain ⟨q,hqge,hmod⟩ :=
    exists_large_residue (M := max (2*m*T) Q) hP hs
  have hq : 2*m*T≤q := (Nat.le_max_left _ _).trans hqge
  have hQt : Q≤q := (Nat.le_max_right _ _).trans hqge
  have hcenter := ((GeneralCP.ig_profile_feasible_iff_of_large hm hT hr hrm
    hq side hside δ).mp (hQ q hQt hmod)).2.1
  exact hcenter

theorem eventual_centered_values_eq {m T r P s : ℕ}
    (hm : 2≤m) (hT : 2≤T) (hr : 0<r) (hrm : r<m)
    (hP : 0<P) (hs : s<P)
    (allowed : Fin 2 × (Fin T → Fin 2) → Prop)
    {horizon : ℝ} (hh : (T : ℝ)≤horizon) :
    eventualCenteredClassValues m T r P s allowed horizon =
      eventualClassValues m T r P s allowed horizon := by
  classical
  have hT0 : 0<T := by omega
  have hm0 : 0<m := by omega
  have : Nonempty (Fin T) := ⟨⟨0,hT0⟩⟩
  have : Nonempty (Fin m) := ⟨⟨0,hm0⟩⟩
  have hu : ∀ c, ∑ b, IG.sideSlope m T r b c=1 := by
    intro c
    simpa only [Fin.sum_univ_two] using IG.side_slopes_sum hT0 hr hrm c
  ext v
  constructor
  · rintro ⟨side,δ,hside,hCP,hval⟩
    have hc := eventually_cp_centered hm hT hr hrm hP hs side hside δ hCP
    have heq := Labeled.Centering.centered_partial_energy_eq_labeled side
      (IG.sideSlope m T r) allowed hu δ hc (by simpa using hh)
    exact ⟨side,δ,hside,hCP,hval.trans heq⟩
  · rintro ⟨side,δ,hside,hCP,hval⟩
    have hc := eventually_cp_centered hm hT hr hrm hP hs side hside δ hCP
    have heq := Labeled.Centering.centered_partial_energy_eq_labeled side
      (IG.sideSlope m T r) allowed hu δ hc (by simpa using hh)
    exact ⟨side,δ,hside,hCP,hval.trans heq.symm⟩

/-- Every finite CP seed in the period class is included in the eventual
    comparison set, even when its seed index is below the large-q threshold. -/
theorem seed_value_mem_eventual_class {m T r P s q : ℕ}
    (hm : 2≤m) (hT : 2≤T) (hr : 0<r) (hrm : r<m)
    (hP : 0<P)
    (hPL : CP.IntegerValued (IG.lowSlope0 m T r*(P : ℝ)))
    (hPH : CP.IntegerValued (IG.highSlope0 m T r*(P : ℝ)))
    (hmod : q%P=s)
    (side : Fin T → Fin m → Fin 2)
    (hside : ∀ t, (∑ i, (side t i).val)=r)
    (δ : Fin T → Fin m → ℝ)
    (hseed : GeneralCP.IGProfileFeasible m T r q side δ)
    (allowed : Fin 2 × (Fin T → Fin 2) → Prop) (horizon : ℝ) :
    labeledPartialEnergy side (IG.sideSlope m T r) allowed horizon δ ∈
      eventualClassValues m T r P s allowed horizon := by
  obtain ⟨Q,hQ⟩ := GeneralCP.ig_profile_eventually_of_feasible_seed
    hm hT hr hrm hP side hside δ
    (vertex_period_of_side_period side hPL hPH) hmod hseed
  exact ⟨side,δ,hside,⟨Q,hQ⟩,rfl⟩

/-- Starting from any genuine CP seed on its original labels, the full PB
    return gives a canonical CP seed whose actual extended infimum is no
    greater. The four counts, charges and feasibility all belong to the
    same canonical witness. -/
theorem ig_profile_to_canonical {m T r q : ℕ}
    (hm : 2≤m) (hT : 2≤T) (hr : 0<r) (hrm : r<m) (hq : 2*m*T≤q)
    (side : Fin T → Fin m → Fin 2) (δ : Fin T → Fin m → ℝ)
    (hside : ∀ t, (∑ i, (side t i).val)=r)
    (hseed : GeneralCP.IGProfileFeasible m T r q side δ)
    (allowed : Fin 2 × (Fin T → Fin 2) → Prop)
    (hallowed : ∀ (π : Equiv.Perm (Fin T)) z,
      allowed (cellPermutation π z) ↔ allowed z)
    {horizon : ℝ} (hh : 1≤horizon) :
    ∃ a : ℕ, ∃ H : Fin T → ℕ, ∃ gcan : Fin T → Fin m → Fin 4,
      (a : ℝ)=IG.finiteLowerMass m T r q ∧
      (∀ t, H t≤a) ∧ (∀ t v, H t≤H v+1) ∧
      (∑ t, H t)=IG.layerIndex m T r*a ∧
      (∀ t c, Partitions.count (gcan t) c =
        (Canonical.categoryCount T (IG.lowSize m r) r
          (PBCanonical.igTotalMark m T r q a)
          (PBCanonical.igHighTotalMark m T r q a) t c : ℝ)) ∧
      (∀ t, (∑ i, (PBCanonical.canonicalSide gcan t i).val)=r) ∧
      GeneralCP.IGProfileFeasible m T r q (PBCanonical.canonicalSide gcan)
        (PBCanonical.canonicalCharge
          (PBCanonical.degreeFraction (IG.relaxedLowDegree m T r q))
          (PBCanonical.degreeFraction (IG.relaxedHighDegree m T r q)) gcan) ∧
      canonicalValue (r := r) (q := q) gcan allowed horizon ≤
        labeledPartialEnergy side (IG.sideSlope m T r) allowed horizon δ := by
  classical
  have hm0 : 0<m := by omega
  have hT0 : 0<T := by omega
  obtain ⟨a,H,ha,hHa,hbal,hsum,hbound,hreturn⟩ :=
    PBReturn.ig_profile_return_sum hT0 hr hrm side δ hside hseed
      allowed hallowed hh
  obtain ⟨gcan,π,e,hcount,hcat,_,hcharge,hCP⟩ :=
    PBCanonical.ig_balanced_quotient_cp_seed hm hT hr hrm hq ha H hbal hsum hbound
  have hoff (c : Fin 2) : PBEncoding.igOffset m T r q c =
      (if c=0 then IG.relaxedLowDegree m T r q
        else IG.relaxedHighDegree m T r q) := by
    fin_cases c <;> rfl
  have hcharge' : ∀ t (i : Fin (IG.lowSize m r) ⊕ Fin r),
      (PBCanonical.quotientProfileDegree (IG.lowSize m r) r a (H t) i : ℝ)-
        PBEncoding.igOffset m T r q (PBCanonical.labelSide i) =
      Canonical.categoryCharge
        (PBCanonical.degreeFraction (IG.relaxedLowDegree m T r q))
        (PBCanonical.degreeFraction (IG.relaxedHighDegree m T r q))
        (gcan (π t) (e t i)) := by
    intro t i
    rw [hoff]
    exact hcharge t i
  have hu : ∀ c, ∑ b, IG.sideSlope m T r b c=1 := by
    intro c
    simpa only [Fin.sum_univ_two] using IG.side_slopes_sum hT0 hr hrm c
  have hcat' : ∀ t (i : Fin (IG.lowSize m r) ⊕ Fin r),
      gcan (π t) (e t i) =
      PBCanonical.quotientCategory (IG.lowSize m r) r
        (PBCanonical.igTotalMark m T r q a)
        (PBCanonical.modeMark r
          (PBCanonical.degreeFloor (IG.relaxedHighDegree m T r q)) H t) i := by
    intro t i
    simpa only [PBCanonical.igTotalMark] using hcat t i
  have heq := PBCanonical.profile_identification_energy
    (fun t i => PBCanonical.quotientCategory (IG.lowSize m r) r
      (PBCanonical.igTotalMark m T r q a)
      (PBCanonical.modeMark r
        (PBCanonical.degreeFloor (IG.relaxedHighDegree m T r q)) H t) i)
    gcan π e hcat' PBCanonical.categorySide
    (Canonical.categoryCharge
      (PBCanonical.degreeFraction (IG.relaxedLowDegree m T r q))
      (PBCanonical.degreeFraction (IG.relaxedHighDegree m T r q)))
    (IG.sideSlope m T r) allowed hu hh hallowed
  have hqside :
      (fun t i => PBCanonical.categorySide
        (PBCanonical.quotientCategory (IG.lowSize m r) r
          (PBCanonical.igTotalMark m T r q a)
          (PBCanonical.modeMark r
            (PBCanonical.degreeFloor (IG.relaxedHighDegree m T r q)) H t) i)) =
      (fun (_ : Fin T) (i : Fin (IG.lowSize m r) ⊕ Fin r) =>
        PBCanonical.labelSide i) := by
    funext t i
    exact PBCanonical.category_side_quotient _ _ _ _ _
  have hqcharge :
      (fun t i => Canonical.categoryCharge
        (PBCanonical.degreeFraction (IG.relaxedLowDegree m T r q))
        (PBCanonical.degreeFraction (IG.relaxedHighDegree m T r q))
        (PBCanonical.quotientCategory (IG.lowSize m r) r
          (PBCanonical.igTotalMark m T r q a)
          (PBCanonical.modeMark r
            (PBCanonical.degreeFloor (IG.relaxedHighDegree m T r q)) H t) i)) =
      (fun t i => (PBCanonical.quotientProfileDegree (IG.lowSize m r) r a
        (H t) i : ℝ)-PBEncoding.igOffset m T r q (PBCanonical.labelSide i)) := by
    funext t i
    rw [← hcat' t i]
    exact (hcharge' t i).symm
  rw [hqside,hqcharge] at heq
  refine ⟨a,H,gcan,ha,hHa,hbal,hsum,?_,hCP.1,hCP.2,?_⟩
  · simpa only [PBCanonical.igTotalMark,PBCanonical.igHighTotalMark] using hcount
  · exact heq.le.trans hreturn

/-- The historical `N0` is the squared-charge sum itself. Its value follows
    from the derived K and J identities for the actual canonical counts. -/
theorem canonical_quadratic_sum_ig {m T r q a : ℕ}
    (hm : 0<m) (hT : 0<T) (hr : 0<r) (hrm : r<m) (hq : 2*m*T≤q)
    (ha : (a : ℝ)=IG.finiteLowerMass m T r q)
    (gcan : Fin T → Fin m → Fin 4)
    (hcount : ∀ t c, Partitions.count (gcan t) c =
      (Canonical.categoryCount T (IG.lowSize m r) r
        (PBCanonical.igTotalMark m T r q a)
        (PBCanonical.igHighTotalMark m T r q a) t c : ℝ)) :
    let fL := PBCanonical.degreeFraction (IG.relaxedLowDegree m T r q)
    let fH := PBCanonical.degreeFraction (IG.relaxedHighDegree m T r q)
    (∑ t : Fin T, ∑ i : Fin m,
      (PBCanonical.canonicalCharge fL fH gcan t i)^2) =
        (T : ℝ)*((IG.lowSize m r : ℝ)*fL*(1-fL)+(r : ℝ)*fH*(1-fH)) := by
  dsimp only
  obtain ⟨hfL,hfH,hK,hJ⟩ :=
    PBCanonical.ig_fractional_mark_data hm hT hr hrm hq ha
  have hK' : (PBCanonical.igTotalMark m T r q a : ℝ) =
      (IG.lowSize m r : ℝ)*
        PBCanonical.degreeFraction (IG.relaxedLowDegree m T r q)+
      (r : ℝ)*PBCanonical.degreeFraction (IG.relaxedHighDegree m T r q) := hK
  have hJ' : (PBCanonical.igHighTotalMark m T r q a : ℝ) =
      (T : ℝ)*(r : ℝ)*
        PBCanonical.degreeFraction (IG.relaxedHighDegree m T r q) := hJ
  calc
    _ = ∑ t : Fin T, ∑ c : Fin 4,
          Partitions.count (gcan t) c *
            (Canonical.categoryCharge
              (PBCanonical.degreeFraction (IG.relaxedLowDegree m T r q))
              (PBCanonical.degreeFraction (IG.relaxedHighDegree m T r q)) c)^2 := by
      apply Finset.sum_congr rfl
      intro t _
      exact (Partitions.sum_counts (gcan t)
        (fun c => (Canonical.categoryCharge
          (PBCanonical.degreeFraction (IG.relaxedLowDegree m T r q))
          (PBCanonical.degreeFraction (IG.relaxedHighDegree m T r q)) c)^2)).symm
    _ = _ := by
      simp only [hcount]
      exact Canonical.canonical_quadratic_sum hT hfL hfH hK' hJ'

theorem canonical_centered_ig {m T r q a : ℕ}
    (hm : 0<m) (hT : 0<T) (hr : 0<r) (hrm : r<m) (hq : 2*m*T≤q)
    (ha : (a : ℝ)=IG.finiteLowerMass m T r q)
    (gcan : Fin T → Fin m → Fin 4)
    (hcount : ∀ t c, Partitions.count (gcan t) c =
      (Canonical.categoryCount T (IG.lowSize m r) r
        (PBCanonical.igTotalMark m T r q a)
        (PBCanonical.igHighTotalMark m T r q a) t c : ℝ)) :
    Labeled.Centering.Centered
      (PBCanonical.canonicalCharge
        (PBCanonical.degreeFraction (IG.relaxedLowDegree m T r q))
        (PBCanonical.degreeFraction (IG.relaxedHighDegree m T r q)) gcan) := by
  obtain ⟨hfL,hfH,hK,hJ⟩ :=
    PBCanonical.ig_fractional_mark_data hm hT hr hrm hq ha
  intro t
  exact PBCanonical.canonical_charge_centered_of_counts hT hfL hfH hK hJ
    gcan hcount t

/-- One actual large seed supplies a canonical profile attaining the least
    true partial-infimum value among *all* profiles eventually CP-feasible on
    its period class. Each competitor is compared at its own sufficiently
    large feasible index; the common canonical value follows from the exact
    residue identification, including infinite extended values. -/
theorem canonical_isLeast_eventual_class {m T r P s q0 : ℕ}
    (hm : 2≤m) (hT : 2≤T) (hr : 0<r) (hrm : r<m)
    (hP : 0<P) (hs : s<P)
    (hPL : CP.IntegerValued (IG.lowSlope0 m T r*(P : ℝ)))
    (hPH : CP.IntegerValued (IG.highSlope0 m T r*(P : ℝ)))
    (hq0 : 2*m*T≤q0) (hmod0 : q0%P=s)
    (side0 : Fin T → Fin m → Fin 2) (δ0 : Fin T → Fin m → ℝ)
    (hside0 : ∀ t, (∑ i, (side0 t i).val)=r)
    (hseed0 : GeneralCP.IGProfileFeasible m T r q0 side0 δ0)
    (allowed : Fin 2 × (Fin T → Fin 2) → Prop)
    (hallowed : ∀ (π : Equiv.Perm (Fin T)) z,
      allowed (cellPermutation π z) ↔ allowed z)
    {horizon : ℝ} (hh : 1≤horizon) :
    ∃ a : ℕ, ∃ gcan : Fin T → Fin m → Fin 4,
      (a : ℝ)=IG.finiteLowerMass m T r q0 ∧
      (∀ t c, Partitions.count (gcan t) c =
        (Canonical.categoryCount T (IG.lowSize m r) r
          (PBCanonical.igTotalMark m T r q0 a)
          (PBCanonical.igHighTotalMark m T r q0 a) t c : ℝ)) ∧
      GeneralCP.IGProfileFeasible m T r q0 (PBCanonical.canonicalSide gcan)
        (PBCanonical.canonicalCharge
          (PBCanonical.degreeFraction (IG.relaxedLowDegree m T r q0))
          (PBCanonical.degreeFraction (IG.relaxedHighDegree m T r q0)) gcan) ∧
      (∀ t, (∑ i, (PBCanonical.canonicalSide gcan t i).val)=r) ∧
      Labeled.Centering.Centered
        (PBCanonical.canonicalCharge
          (PBCanonical.degreeFraction (IG.relaxedLowDegree m T r q0))
          (PBCanonical.degreeFraction (IG.relaxedHighDegree m T r q0)) gcan) ∧
      (∑ t : Fin T, ∑ i : Fin m,
        (PBCanonical.canonicalCharge
          (PBCanonical.degreeFraction (IG.relaxedLowDegree m T r q0))
          (PBCanonical.degreeFraction (IG.relaxedHighDegree m T r q0)) gcan t i)^2) =
        (T : ℝ)*((IG.lowSize m r : ℝ)*
          PBCanonical.degreeFraction (IG.relaxedLowDegree m T r q0)*
          (1-PBCanonical.degreeFraction (IG.relaxedLowDegree m T r q0))+
          (r : ℝ)*PBCanonical.degreeFraction (IG.relaxedHighDegree m T r q0)*
          (1-PBCanonical.degreeFraction (IG.relaxedHighDegree m T r q0))) ∧
      IsLeast (eventualClassValues m T r P s allowed horizon)
        (canonicalValue (r := r) (q := q0) gcan allowed horizon) := by
  classical
  have hm0 : 0<m := by omega
  have hT0 : 0<T := by omega
  have hu : ∀ c, ∑ b, IG.sideSlope m T r b c=1 := by
    intro c
    simpa only [Fin.sum_univ_two] using IG.side_slopes_sum hT0 hr hrm c
  obtain ⟨a,H,gcan,ha,_,_,_,hcount,hside,hCP,_⟩ :=
    ig_profile_to_canonical hm hT hr hrm hq0 side0 δ0 hside0 hseed0
      allowed hallowed hh
  have hperiod : ∀ t i,
      CP.IntegerValued (GeneralCP.igVertexSlope m T r
        (PBCanonical.canonicalSide gcan) t i*(P : ℝ)) :=
    vertex_period_of_side_period (PBCanonical.canonicalSide gcan) hPL hPH
  obtain ⟨Qref,hQref⟩ := GeneralCP.ig_profile_eventually_of_feasible_seed
    hm hT hr hrm hP (PBCanonical.canonicalSide gcan) hside
    (PBCanonical.canonicalCharge
      (PBCanonical.degreeFraction (IG.relaxedLowDegree m T r q0))
      (PBCanonical.degreeFraction (IG.relaxedHighDegree m T r q0)) gcan)
    hperiod hmod0 hCP
  refine ⟨a,gcan,ha,hcount,hCP,hside,
    canonical_centered_ig hm0 hT0 hr hrm hq0 ha gcan hcount,
    canonical_quadratic_sum_ig hm0 hT0 hr hrm hq0 ha gcan hcount,?_⟩
  constructor
  · exact ⟨PBCanonical.canonicalSide gcan,
      PBCanonical.canonicalCharge
        (PBCanonical.degreeFraction (IG.relaxedLowDegree m T r q0))
        (PBCanonical.degreeFraction (IG.relaxedHighDegree m T r q0)) gcan,
      hside,⟨Qref,hQref⟩,rfl⟩
  · intro v hv
    change v ∈ eventualClassValues m T r P s allowed horizon at hv
    obtain ⟨side,δ,hside',⟨Q,hQ⟩,rfl⟩ := hv
    obtain ⟨q',hqge,hmod⟩ :=
      exists_large_residue (M := max (2*m*T) Q) hP hs
    have hq' : 2*m*T≤q' := (Nat.le_max_left _ _).trans hqge
    have hQ' : Q≤q' := (Nat.le_max_right _ _).trans hqge
    obtain ⟨a',H',gcan',ha',_,_,_,hcount',_,_,henergy'⟩ :=
      ig_profile_to_canonical hm hT hr hrm hq' side δ hside' (hQ q' hQ' hmod)
        allowed hallowed hh
    have heq : canonicalValue (r := r) (q := q0) gcan allowed horizon =
        canonicalValue (r := r) (q := q') gcan' allowed horizon :=
      PBCanonical.canonical_energy_residue hm0 hT0 hr hrm hq0 hq'
        ha ha' hPL hPH (hmod0.trans hmod.symm) gcan gcan' hcount hcount'
        (IG.sideSlope m T r) allowed hu hh hallowed
    exact heq.le.trans henergy'

/-- Every eventual CP profile is centered at one sufficiently large feasible
    index, so the physical centered partial infima form exactly the same
    value set. This transfers the canonical least element with its value. -/
theorem centered_isLeast_of_labeled {m T r P s q : ℕ}
    (hm : 2≤m) (hT : 2≤T) (hr : 0<r) (hrm : r<m)
    (hP : 0<P) (hs : s<P)
    (gcan : Fin T → Fin m → Fin 4)
    (hcenter : Labeled.Centering.Centered
      (PBCanonical.canonicalCharge
        (PBCanonical.degreeFraction (IG.relaxedLowDegree m T r q))
        (PBCanonical.degreeFraction (IG.relaxedHighDegree m T r q)) gcan))
    (allowed : Fin 2 × (Fin T → Fin 2) → Prop)
    {horizon : ℝ} (hh : (T : ℝ)≤horizon)
    (hLeast : IsLeast (eventualClassValues m T r P s allowed horizon)
      (canonicalValue (r := r) (q := q) gcan allowed horizon)) :
    IsLeast (eventualCenteredClassValues m T r P s allowed horizon)
      (Labeled.Centering.centeredPartialEnergy
        (PBCanonical.canonicalSide gcan) (IG.sideSlope m T r) allowed horizon
        (PBCanonical.canonicalCharge
          (PBCanonical.degreeFraction (IG.relaxedLowDegree m T r q))
          (PBCanonical.degreeFraction (IG.relaxedHighDegree m T r q)) gcan)) := by
  classical
  have hT0 : 0<T := by omega
  have hm0 : 0<m := by omega
  have : Nonempty (Fin T) := ⟨⟨0,hT0⟩⟩
  have : Nonempty (Fin m) := ⟨⟨0,hm0⟩⟩
  have hu : ∀ c, ∑ b, IG.sideSlope m T r b c=1 := by
    intro c
    simpa only [Fin.sum_univ_two] using IG.side_slopes_sum hT0 hr hrm c
  have heq := Labeled.Centering.centered_partial_energy_eq_labeled
    (PBCanonical.canonicalSide gcan) (IG.sideSlope m T r) allowed hu
    (PBCanonical.canonicalCharge
      (PBCanonical.degreeFraction (IG.relaxedLowDegree m T r q))
      (PBCanonical.degreeFraction (IG.relaxedHighDegree m T r q)) gcan)
    hcenter (by simpa using hh)
  rw [heq,eventual_centered_values_eq hm hT hr hrm hP hs allowed hh]
  exact hLeast

/-- The same fixed table retains its four canonical counts and its actual
    fractional charges at every large index of the slope-period class. -/
theorem canonical_profile_persistent_parameters {m T r P s q0 a : ℕ}
    (hm : 2≤m) (hT : 2≤T) (hr : 0<r) (hrm : r<m)
    (hPL : CP.IntegerValued (IG.lowSlope0 m T r*(P : ℝ)))
    (hPH : CP.IntegerValued (IG.highSlope0 m T r*(P : ℝ)))
    (hq0 : 2*m*T≤q0) (hmod0 : q0%P=s)
    (ha : (a : ℝ)=IG.finiteLowerMass m T r q0)
    (gcan : Fin T → Fin m → Fin 4)
    (hcount : ∀ t c, Partitions.count (gcan t) c =
      (Canonical.categoryCount T (IG.lowSize m r) r
        (PBCanonical.igTotalMark m T r q0 a)
        (PBCanonical.igHighTotalMark m T r q0 a) t c : ℝ)) :
    ∀ q' : ℕ, 2*m*T≤q' → q'%P=s →
      ∃ a' : ℕ, (a' : ℝ)=IG.finiteLowerMass m T r q' ∧
        PBCanonical.degreeFraction (IG.relaxedLowDegree m T r q0)=
          PBCanonical.degreeFraction (IG.relaxedLowDegree m T r q') ∧
        PBCanonical.degreeFraction (IG.relaxedHighDegree m T r q0)=
          PBCanonical.degreeFraction (IG.relaxedHighDegree m T r q') ∧
        (∀ t c, Partitions.count (gcan t) c =
          (Canonical.categoryCount T (IG.lowSize m r) r
            (PBCanonical.igTotalMark m T r q' a')
            (PBCanonical.igHighTotalMark m T r q' a') t c : ℝ)) := by
  have hm0 : 0<m := by omega
  have hT0 : 0<T := by omega
  intro q' hq' hmod
  obtain ⟨a',_,ha',_⟩ := IG.finite_layer_masses_natural hm0 hT0 hr hrm hq'
  obtain ⟨hfL,hfH,hK,hJ⟩ := PBCanonical.ig_canonical_parameters_residue
    hm0 hT0 hr hrm hq0 hq' ha ha' hPL hPH (hmod0.trans hmod.symm)
  refine ⟨a',ha',hfL,hfH,?_⟩
  intro t c
  rw [hcount t c,hK,hJ]

/-- The complete centered version keeps the same actual canonical table,
    its finite CP seed, four exact counts, and historical squared norm N0. -/
theorem canonical_isLeast_eventual_centered_class {m T r P s q0 : ℕ}
    (hm : 2≤m) (hT : 2≤T) (hr : 0<r) (hrm : r<m)
    (hP : 0<P) (hs : s<P)
    (hPL : CP.IntegerValued (IG.lowSlope0 m T r*(P : ℝ)))
    (hPH : CP.IntegerValued (IG.highSlope0 m T r*(P : ℝ)))
    (hq0 : 2*m*T≤q0) (hmod0 : q0%P=s)
    (side0 : Fin T → Fin m → Fin 2) (δ0 : Fin T → Fin m → ℝ)
    (hside0 : ∀ t, (∑ i, (side0 t i).val)=r)
    (hseed0 : GeneralCP.IGProfileFeasible m T r q0 side0 δ0)
    (allowed : Fin 2 × (Fin T → Fin 2) → Prop)
    (hallowed : ∀ (π : Equiv.Perm (Fin T)) z,
      allowed (cellPermutation π z) ↔ allowed z)
    {horizon : ℝ} (hh : (T : ℝ)≤horizon) :
    let fL := PBCanonical.degreeFraction (IG.relaxedLowDegree m T r q0)
    let fH := PBCanonical.degreeFraction (IG.relaxedHighDegree m T r q0)
    ∃ a : ℕ, ∃ gcan : Fin T → Fin m → Fin 4,
      (a : ℝ)=IG.finiteLowerMass m T r q0 ∧
      (∀ t c, Partitions.count (gcan t) c =
        (Canonical.categoryCount T (IG.lowSize m r) r
          (PBCanonical.igTotalMark m T r q0 a)
          (PBCanonical.igHighTotalMark m T r q0 a) t c : ℝ)) ∧
      GeneralCP.IGProfileFeasible m T r q0 (PBCanonical.canonicalSide gcan)
        (PBCanonical.canonicalCharge fL fH gcan) ∧
      (∀ t, (∑ i, (PBCanonical.canonicalSide gcan t i).val)=r) ∧
      Labeled.Centering.Centered (PBCanonical.canonicalCharge fL fH gcan) ∧
      (∑ t : Fin T, ∑ i : Fin m,
        (PBCanonical.canonicalCharge fL fH gcan t i)^2) =
          (T : ℝ)*((IG.lowSize m r : ℝ)*fL*(1-fL)+
            (r : ℝ)*fH*(1-fH)) ∧
      (∀ q' : ℕ, 2*m*T≤q' → q'%P=s →
        ∃ a' : ℕ, (a' : ℝ)=IG.finiteLowerMass m T r q' ∧
          fL=PBCanonical.degreeFraction (IG.relaxedLowDegree m T r q') ∧
          fH=PBCanonical.degreeFraction (IG.relaxedHighDegree m T r q') ∧
          (∀ t c, Partitions.count (gcan t) c =
            (Canonical.categoryCount T (IG.lowSize m r) r
              (PBCanonical.igTotalMark m T r q' a')
              (PBCanonical.igHighTotalMark m T r q' a') t c : ℝ))) ∧
      (∃ Q : ℕ, ∀ q' : ℕ, Q≤q' → q'%P=s →
        GeneralCP.IGProfileFeasible m T r q' (PBCanonical.canonicalSide gcan)
          (PBCanonical.canonicalCharge fL fH gcan)) ∧
      IsLeast (eventualCenteredClassValues m T r P s allowed horizon)
        (Labeled.Centering.centeredPartialEnergy
          (PBCanonical.canonicalSide gcan) (IG.sideSlope m T r) allowed horizon
          (PBCanonical.canonicalCharge fL fH gcan)) := by
  dsimp only
  have hT0 : 0<T := by omega
  have hh1 : 1≤horizon := by
    have h : (1 : ℝ)≤(T : ℝ) := by exact_mod_cast hT0
    exact h.trans hh
  obtain ⟨a,gcan,ha,hcount,hCP,hside,hcenter,hN0,hLeast⟩ :=
    canonical_isLeast_eventual_class hm hT hr hrm hP hs hPL hPH hq0
      hmod0 side0 δ0 hside0 hseed0 allowed hallowed hh1
  have hpersist := canonical_profile_persistent_parameters hm hT hr hrm
    hPL hPH hq0 hmod0 ha gcan hcount
  have hperiod := vertex_period_of_side_period
    (P := P) (PBCanonical.canonicalSide gcan) hPL hPH
  obtain ⟨Q,hQ⟩ := GeneralCP.ig_profile_eventually_of_feasible_seed
    hm hT hr hrm hP (PBCanonical.canonicalSide gcan) hside
    (PBCanonical.canonicalCharge
      (PBCanonical.degreeFraction (IG.relaxedLowDegree m T r q0))
      (PBCanonical.degreeFraction (IG.relaxedHighDegree m T r q0)) gcan)
    hperiod hmod0 hCP
  exact ⟨a,gcan,ha,hcount,hCP,hside,hcenter,hN0,hpersist,⟨Q,hQ⟩,
    centered_isLeast_of_labeled hm hT hr hrm hP hs gcan hcenter allowed hh hLeast⟩

/-- A nonempty eventual class needs no preselected reference seed: a large
    exact CP seed is extracted from one member, then the canonical minimum is
    constructed by the preceding theorem. -/
theorem exists_canonical_minimum_of_nonempty_class {m T r P s : ℕ}
    (hm : 2≤m) (hT : 2≤T) (hr : 0<r) (hrm : r<m)
    (hP : 0<P) (hs : s<P)
    (hPL : CP.IntegerValued (IG.lowSlope0 m T r*(P : ℝ)))
    (hPH : CP.IntegerValued (IG.highSlope0 m T r*(P : ℝ)))
    (allowed : Fin 2 × (Fin T → Fin 2) → Prop)
    (hallowed : ∀ (π : Equiv.Perm (Fin T)) z,
      allowed (cellPermutation π z) ↔ allowed z)
    {horizon : ℝ} (hh : (T : ℝ)≤horizon)
    (hne : (eventualCenteredClassValues m T r P s allowed horizon).Nonempty) :
    ∃ q0 : ℕ, 2*m*T≤q0 ∧ q0%P=s ∧
      ∃ gcan : Fin T → Fin m → Fin 4,
        IsLeast (eventualCenteredClassValues m T r P s allowed horizon)
          (Labeled.Centering.centeredPartialEnergy
            (PBCanonical.canonicalSide gcan) (IG.sideSlope m T r) allowed horizon
            (PBCanonical.canonicalCharge
              (PBCanonical.degreeFraction (IG.relaxedLowDegree m T r q0))
              (PBCanonical.degreeFraction (IG.relaxedHighDegree m T r q0)) gcan)) := by
  have heq := eventual_centered_values_eq hm hT hr hrm hP hs allowed hh
  obtain ⟨v,hv⟩ := hne
  rw [heq] at hv
  obtain ⟨side,δ,hside,⟨Q,hQ⟩,_⟩ := hv
  obtain ⟨q0,hqge,hmod⟩ :=
    exists_large_residue (M := max (2*m*T) Q) hP hs
  have hq0 : 2*m*T≤q0 := (Nat.le_max_left _ _).trans hqge
  have hQt : Q≤q0 := (Nat.le_max_right _ _).trans hqge
  obtain ⟨a,gcan,_,_,_,_,_,_,_,_,hleast⟩ :=
    canonical_isLeast_eventual_centered_class hm hT hr hrm hP hs
      hPL hPH hq0 hmod side δ hside (hQ q0 hQt hmod)
      allowed hallowed hh
  exact ⟨q0,hq0,hmod,gcan,hleast⟩

/-- For the actual two IG layers at the physical horizon T, the canonical
    profile has an explicit feasible coupling attaining its centered and
    unrestricted EReal infima. It also minimizes over the full eventual CP
    class of the residue, with its exact historical squared norm N0. -/
theorem ig_physical_canonical_minimum {m T r P s q0 : ℕ}
    (hm : 2≤m) (hT : 2≤T) (hr : 0<r) (hrm : r<m)
    (hP : 0<P) (hs : s<P)
    (hPL : CP.IntegerValued (IG.lowSlope0 m T r*(P : ℝ)))
    (hPH : CP.IntegerValued (IG.highSlope0 m T r*(P : ℝ)))
    (hq0 : 2*m*T≤q0) (hmod0 : q0%P=s)
    (side0 : Fin T → Fin m → Fin 2) (δ0 : Fin T → Fin m → ℝ)
    (hside0 : ∀ t, (∑ i, (side0 t i).val)=r)
    (hseed0 : GeneralCP.IGProfileFeasible m T r q0 side0 δ0) :
    let fL := PBCanonical.degreeFraction (IG.relaxedLowDegree m T r q0)
    let fH := PBCanonical.degreeFraction (IG.relaxedHighDegree m T r q0)
    ∃ a : ℕ, ∃ gcan : Fin T → Fin m → Fin 4,
      ∃ B : Fin 2 × (Fin T → Fin m) → ℝ,
        (a : ℝ)=IG.finiteLowerMass m T r q0 ∧
        (∀ t c, Partitions.count (gcan t) c =
          (Canonical.categoryCount T (IG.lowSize m r) r
            (PBCanonical.igTotalMark m T r q0 a)
            (PBCanonical.igHighTotalMark m T r q0 a) t c : ℝ)) ∧
        GeneralCP.IGProfileFeasible m T r q0
          (PBCanonical.canonicalSide gcan)
          (PBCanonical.canonicalCharge fL fH gcan) ∧
        EventuallyCP m T r P s (PBCanonical.canonicalSide gcan)
          (PBCanonical.canonicalCharge fL fH gcan) ∧
        LabeledFeasible (IG.sideSlope m T r) (PBFeasible.igAllowed m T r)
          (PBCanonical.canonicalSide gcan) B ∧
        Labeled.Centering.centeredEnergy (T : ℝ)
          (PBCanonical.canonicalCharge fL fH gcan) B =
          Labeled.Centering.centeredPartialEnergy
            (PBCanonical.canonicalSide gcan) (IG.sideSlope m T r)
            (PBFeasible.igAllowed m T r) (T : ℝ)
            (PBCanonical.canonicalCharge fL fH gcan) ∧
        labeledEnergy (T : ℝ) (PBCanonical.canonicalCharge fL fH gcan) B =
          canonicalValue (r := r) (q := q0) gcan
            (PBFeasible.igAllowed m T r) (T : ℝ) ∧
        (∑ t : Fin T, ∑ i : Fin m,
          (PBCanonical.canonicalCharge fL fH gcan t i)^2) =
            (T : ℝ)*((IG.lowSize m r : ℝ)*fL*(1-fL)+
              (r : ℝ)*fH*(1-fH)) ∧
        IsLeast (eventualCenteredClassValues m T r P s
          (PBFeasible.igAllowed m T r) (T : ℝ))
          (Labeled.Centering.centeredPartialEnergy
            (PBCanonical.canonicalSide gcan) (IG.sideSlope m T r)
            (PBFeasible.igAllowed m T r) (T : ℝ)
            (PBCanonical.canonicalCharge fL fH gcan)) := by
  dsimp only
  classical
  have hm0 : 0<m := by omega
  have hT0 : 0<T := by omega
  have : Nonempty (Fin T) := ⟨⟨0,hT0⟩⟩
  have : Nonempty (Fin m) := ⟨⟨0,hm0⟩⟩
  have hu : ∀ c, ∑ b, IG.sideSlope m T r b c=1 := by
    intro c
    simpa only [Fin.sum_univ_two] using IG.side_slopes_sum hT0 hr hrm c
  obtain ⟨a,gcan,ha,hcount,hCP,hside,hcenter,hN0,_,hQ,hLeast⟩ :=
    canonical_isLeast_eventual_centered_class hm hT hr hrm hP hs hPL hPH
      hq0 hmod0 side0 δ0 hside0 hseed0 (PBFeasible.igAllowed m T r)
      PBFeasible.ig_allowed_mode_permutation le_rfl
  obtain ⟨B,hB,hBMin⟩ := Labeled.Centering.exists_centered_minimizing_coupling
    (PBCanonical.canonicalSide gcan) (IG.sideSlope m T r)
    (PBFeasible.igAllowed m T r) hu (H := (T : ℝ)) (by simp)
    (PBCanonical.canonicalCharge
      (PBCanonical.degreeFraction (IG.relaxedLowDegree m T r q0))
      (PBCanonical.degreeFraction (IG.relaxedHighDegree m T r q0)) gcan)
    hcenter (PBFeasible.ig_labeled_feasible hm0 hT0 hr hrm
      (PBCanonical.canonicalSide gcan) hside)
  have hBLabeled : labeledEnergy (T : ℝ)
      (PBCanonical.canonicalCharge
        (PBCanonical.degreeFraction (IG.relaxedLowDegree m T r q0))
        (PBCanonical.degreeFraction (IG.relaxedHighDegree m T r q0)) gcan) B =
      canonicalValue (r := r) (q := q0) gcan
        (PBFeasible.igAllowed m T r) (T : ℝ) := by
    have hE := Labeled.Centering.feasible_centered_energy_eq hB hu hcenter
      (show (Fintype.card (Fin T) : ℝ)≤(T : ℝ) by simp)
    have hI := Labeled.Centering.centered_partial_energy_eq_labeled
      (PBCanonical.canonicalSide gcan) (IG.sideSlope m T r)
      (PBFeasible.igAllowed m T r) hu
      (PBCanonical.canonicalCharge
        (PBCanonical.degreeFraction (IG.relaxedLowDegree m T r q0))
        (PBCanonical.degreeFraction (IG.relaxedHighDegree m T r q0)) gcan)
      hcenter (show (Fintype.card (Fin T) : ℝ)≤(T : ℝ) by simp)
    rw [hE,hI] at hBMin
    exact hBMin
  exact ⟨a,gcan,B,ha,hcount,hCP,hQ,hB,hBMin,hBLabeled,hN0,hLeast⟩

/-- A nonempty eventual CP class has a physical canonical minimizer, with
    one actual coupling attaining both EReal infima at horizon T. No finite
    seed or feasibility witness is assumed in this statement. -/
theorem ig_physical_minimum_of_nonempty_class {m T r P s : ℕ}
    (hm : 2≤m) (hT : 2≤T) (hr : 0<r) (hrm : r<m)
    (hP : 0<P) (hs : s<P)
    (hPL : CP.IntegerValued (IG.lowSlope0 m T r*(P : ℝ)))
    (hPH : CP.IntegerValued (IG.highSlope0 m T r*(P : ℝ)))
    (hne : (eventualCenteredClassValues m T r P s
      (PBFeasible.igAllowed m T r) (T : ℝ)).Nonempty) :
    ∃ q0 : ℕ, 2*m*T≤q0 ∧ q0%P=s ∧
      ∃ gcan : Fin T → Fin m → Fin 4,
      ∃ B : Fin 2 × (Fin T → Fin m) → ℝ,
        GeneralCP.IGProfileFeasible m T r q0
          (PBCanonical.canonicalSide gcan)
          (PBCanonical.canonicalCharge
            (PBCanonical.degreeFraction (IG.relaxedLowDegree m T r q0))
            (PBCanonical.degreeFraction (IG.relaxedHighDegree m T r q0)) gcan) ∧
        EventuallyCP m T r P s (PBCanonical.canonicalSide gcan)
          (PBCanonical.canonicalCharge
            (PBCanonical.degreeFraction (IG.relaxedLowDegree m T r q0))
            (PBCanonical.degreeFraction (IG.relaxedHighDegree m T r q0)) gcan) ∧
        LabeledFeasible (IG.sideSlope m T r) (PBFeasible.igAllowed m T r)
          (PBCanonical.canonicalSide gcan) B ∧
        Labeled.Centering.centeredEnergy (T : ℝ)
          (PBCanonical.canonicalCharge
            (PBCanonical.degreeFraction (IG.relaxedLowDegree m T r q0))
            (PBCanonical.degreeFraction (IG.relaxedHighDegree m T r q0)) gcan) B =
          Labeled.Centering.centeredPartialEnergy
            (PBCanonical.canonicalSide gcan) (IG.sideSlope m T r)
            (PBFeasible.igAllowed m T r) (T : ℝ)
            (PBCanonical.canonicalCharge
              (PBCanonical.degreeFraction (IG.relaxedLowDegree m T r q0))
              (PBCanonical.degreeFraction (IG.relaxedHighDegree m T r q0)) gcan) ∧
        IsLeast (eventualCenteredClassValues m T r P s
          (PBFeasible.igAllowed m T r) (T : ℝ))
          (Labeled.Centering.centeredPartialEnergy
            (PBCanonical.canonicalSide gcan) (IG.sideSlope m T r)
            (PBFeasible.igAllowed m T r) (T : ℝ)
            (PBCanonical.canonicalCharge
              (PBCanonical.degreeFraction (IG.relaxedLowDegree m T r q0))
              (PBCanonical.degreeFraction (IG.relaxedHighDegree m T r q0)) gcan)) := by
  have heq := eventual_centered_values_eq hm hT hr hrm hP hs
    (PBFeasible.igAllowed m T r) (by simp : (T : ℝ)≤(T : ℝ))
  obtain ⟨v,hv⟩ := hne
  rw [heq] at hv
  obtain ⟨side,δ,hside,⟨Q,hQ⟩,_⟩ := hv
  obtain ⟨q0,hqge,hmod⟩ :=
    exists_large_residue (M := max (2*m*T) Q) hP hs
  have hq0 : 2*m*T≤q0 := (Nat.le_max_left _ _).trans hqge
  have hQt : Q≤q0 := (Nat.le_max_right _ _).trans hqge
  obtain ⟨a,gcan,B,_,_,hCP,hEvent,hB,hMin,_,_,hLeast⟩ :=
    ig_physical_canonical_minimum hm hT hr hrm hP hs hPL hPH hq0 hmod
      side δ hside (hQ q0 hQt hmod)
  exact ⟨q0,hq0,hmod,gcan,B,hCP,hEvent,hB,hMin,hLeast⟩

end DegreeSix.GeneralPopulation.PBGeneral
