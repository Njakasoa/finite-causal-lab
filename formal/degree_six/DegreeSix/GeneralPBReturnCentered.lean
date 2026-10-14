import DegreeSix.GeneralPBReturnAssembly
import DegreeSix.GeneralPBProfileEncoding
import DegreeSix.GeneralPBCanonicalProfile
import Mathlib.Logic.Equiv.Sum

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralPopulation.PBReturn
open scoped BigOperators
open Labeled

def igSideCount (l r : ℕ) (c : Fin 2) : ℕ := if c=1 then r else l

/-- The same two side blocks may be indexed by a dependent pair or by a sum. -/
def sigmaSideEquivSum (l r : ℕ) :
    (Σ c : Fin 2, Fin (igSideCount l r c)) ≃ Fin l ⊕ Fin r :=
  ((Equiv.sigmaCongrLeft' finTwoEquiv).trans
    (Equiv.sigmaCongrRight (fun b : Bool =>
      match b with
      | false => Equiv.refl (Fin l)
      | true => Equiv.refl (Fin r)))).trans
        (Equiv.sumEquivSigmaBool (Fin l) (Fin r)).symm

theorem sigmaSideEquivSum_symm_inl (l r : ℕ) (i : Fin l) :
    (sigmaSideEquivSum l r).symm (Sum.inl i)=⟨0,i⟩ := by
  rfl

theorem sigmaSideEquivSum_symm_inr (l r : ℕ) (i : Fin r) :
    (sigmaSideEquivSum l r).symm (Sum.inr i)=⟨1,i⟩ := by
  rfl

def sumSideFinEquiv {m r : ℕ} (hr : r≤m) :
    Fin (IG.lowSize m r) ⊕ Fin r ≃ Fin m :=
  finSumFinEquiv.trans (finCongr (by dsimp [IG.lowSize]; omega))

def igSideFinEquiv {m r : ℕ} (hr : r≤m) :
    (Σ c : Fin 2, Fin (igSideCount (IG.lowSize m r) r c)) ≃ Fin m :=
  (sigmaSideEquivSum (IG.lowSize m r) r).trans (sumSideFinEquiv hr)

theorem quotient_side_of_sum {Mode : Type*} {m r : ℕ} (hr : r≤m)
    (t : Mode) (i : Fin (IG.lowSize m r) ⊕ Fin r) :
    quotientSide (igSideCount (IG.lowSize m r) r) (igSideFinEquiv hr)
      t ((sumSideFinEquiv hr) i) = PBCanonical.labelSide i := by
  cases i with
  | inl i =>
      simp [quotientSide,igSideFinEquiv,sumSideFinEquiv,
        sigmaSideEquivSum_symm_inl,PBCanonical.labelSide]
  | inr i =>
      simp [quotientSide,igSideFinEquiv,sumSideFinEquiv,
        sigmaSideEquivSum_symm_inr,PBCanonical.labelSide]

theorem quotient_profile_of_sum {Mode : Type*} {m r a : ℕ} (hr : r≤m)
    (H : Mode → ℕ) (t : Mode) (i : Fin (IG.lowSize m r) ⊕ Fin r) :
    quotientProfile (igSideCount (IG.lowSize m r) r) (quotientBlockTotals a H)
      (igSideFinEquiv hr) (t, (sumSideFinEquiv hr) i) =
        PBCanonical.quotientProfileDegree (IG.lowSize m r) r a (H t) i := by
  cases i with
  | inl i =>
      have he : (igSideFinEquiv hr).symm ((sumSideFinEquiv hr) (Sum.inl i)) =
          ⟨0,i⟩ := by
        simp only [igSideFinEquiv,Equiv.symm_trans_apply,Equiv.symm_apply_apply]
        exact sigmaSideEquivSum_symm_inl _ _ i
      simp only [quotientProfile]
      rw [he]
      rfl
  | inr i =>
      have he : (igSideFinEquiv hr).symm ((sumSideFinEquiv hr) (Sum.inr i)) =
          ⟨1,i⟩ := by
        simp only [igSideFinEquiv,Equiv.symm_trans_apply,Equiv.symm_apply_apply]
        exact sigmaSideEquivSum_symm_inr _ _ i
      simp only [quotientProfile]
      rw [he]
      rfl

theorem ig_side_card {T m r : ℕ} (side : Fin T → Fin m → Fin 2)
    (hside : ∀ t, (∑ i, (side t i).val)=r) (t : Fin T) (c : Fin 2) :
    (block side t c).card=igSideCount (IG.lowSize m r) r c := by
  classical
  have hhigh : (block side t 1).card=r := by
    have hs : (∑ i : Fin m, if side t i=1 then (1 : ℕ) else 0)=r := by
      rw [← hside t]
      apply Finset.sum_congr rfl
      intro i _
      generalize side t i = z
      fin_cases z <;> simp
    simpa [block,Finset.sum_ite] using hs
  have hlowSet : block side t 0 =
      (Finset.univ : Finset (Fin m)).filter (fun i => ¬side t i=1) := by
    ext i
    simp only [block,Finset.mem_filter,Finset.mem_univ,true_and]
    generalize side t i = z
    fin_cases z <;> simp
  have htotal : (block side t 0).card+(block side t 1).card=m := by
    have h := Finset.card_filter_add_card_filter_not
      (s := (Finset.univ : Finset (Fin m))) (fun i => side t i=1)
    rw [← hlowSet] at h
    simpa [block,add_comm] using h
  fin_cases c
  · dsimp [igSideCount,IG.lowSize]
    omega
  · simpa [igSideCount] using hhigh

variable {Mode Category Layer : Type*}
variable [Fintype Mode] [Fintype Category] [Fintype Layer]
variable [DecidableEq Mode] [DecidableEq Category] [DecidableEq Layer]

/-- The full return starts at one actual labeled profile, balances the high
    integer mode sums through rational population moves, realizes one clone,
    balances integer degrees by side, and returns to `Fin m`. All comparisons
    concern true extended infima and include infinite values. -/
theorem original_to_quotient {m a : ℕ}
    (g : Mode → Fin m → Category) (side : Category → Fin 2)
    (degree : Category → ℕ) (offset : Fin 2 → ℝ)
    (charge : Category → ℝ)
    (hcharge : ∀ c, charge c=(degree c : ℝ)-offset (side c))
    (r : Fin 2 → ℕ) (e : (Σ c : Fin 2, Fin (r c)) ≃ Fin m)
    (H : Mode → ℕ)
    (hside : ∀ t c, (block (fun t i => side (g t i)) t c).card=r c)
    (htotal : ∀ t, (∑ i, degree (g t i))=a)
    (hhigh : ∀ t,
      (∑ i ∈ block (fun t i => side (g t i)) t 1, degree (g t i))=H t)
    (L U : Fin 2 → ℕ)
    (hdegreeBounds : ∀ c, L (side c)≤degree c ∧ degree c≤U (side c))
    (u : Layer → Fin 2 → ℝ) (allowed : Layer × (Mode → Fin 2) → Prop)
    (ha : ∀ (π : Mode ≃ Mode) z, allowed (cellPermutation π z) ↔ allowed z)
    (hu : ∀ c, ∑ l, u l c=1) {horizon : ℝ} (hh : 1≤horizon) :
    ∃ K : Mode → ℕ,
      (∀ t, K t≤a) ∧ (∀ t v, K t≤K v+1) ∧
      (∑ t, K t)=(∑ t, H t) ∧
      (∀ (t : Mode) c, (block (quotientSide r e) t c).card=r c) ∧
      (∀ t c, (∑ i ∈ block (quotientSide r e) t c,
        quotientProfile r (quotientBlockTotals a K) e (t,i))=
        quotientBlockTotals a K t c) ∧
      (∀ t i, L (quotientSide r e t i)≤
        quotientProfile r (quotientBlockTotals a K) e (t,i) ∧
        quotientProfile r (quotientBlockTotals a K) e (t,i)≤
          U (quotientSide r e t i)) ∧
      labeledPartialEnergy (quotientSide r e) u allowed horizon
        (BlockBalancing.degreeCharge offset (quotientSide r e)
          (quotientProfile r (quotientBlockTotals a K) e)) ≤
        labeledPartialEnergy (fun t i => side (g t i)) u allowed horizon
          (fun t i => charge (g t i)) := by
  classical
  let n : Population Mode Category := counts g
  have hn : Dilation.Nonnegative n := counts_nonnegative g
  have hr : Dilation.Rational n := counts_rational g
  have hrow : ∀ t, (∑ c, n t c)=(m : ℝ) := by
    intro t
    simpa only [n,Fintype.card_fin] using category_total_count g t
  have hsideN : ∀ t c,
      (∑ d, n t d*(if side d=c then (1 : ℝ) else 0))=(r c : ℝ) := by
    intro t c
    have h := category_side_count g side t c
    rw [hside t c] at h
    exact h
  have htotalN : ∀ t, (∑ c, n t c*(degree c : ℝ))=(a : ℝ) := by
    intro t
    rw [category_total_degree g degree t]
    exact_mod_cast htotal t
  have hhighN : ∀ t, (∑ c, n t c*
      (if side c=1 then (degree c : ℝ) else 0))=(H t : ℝ) := by
    intro t
    rw [category_side_degree g side degree t 1]
    exact_mod_cast hhigh t
  obtain ⟨K,p,s,k,hs,hKa,hbal,hKsum,hk,hcat,hkrow,hkside,hkQ,henergyK⟩ :=
    balanced_integral_data n side degree r H hn hr hrow hsideN htotalN hhighN
      u allowed ha horizon charge
  obtain ⟨gc,E,hgc,hEbal,hEmoves,hEcard,hEsum,hreturn,henergyE⟩ :=
    integral_population_return hs k hkrow side degree offset charge hcharge r
      (quotientBlockTotals a K) e hkside hkQ u allowed hu hh
  let gs : Mode → Fin (s*m) → Fin 2 := fun t i => side (gc t i)
  have hDbounds : ∀ z : Mode × Fin (s*m),
      L ((BlockBalancing.blockKey gs z).2)≤degree (gc z.1 z.2) ∧
      degree (gc z.1 z.2)≤U ((BlockBalancing.blockKey gs z).2) := by
    intro z
    exact hdegreeBounds (gc z.1 z.2)
  have hEbounds := Blocks.moves_bounds hEmoves
    (fun z : Mode × Fin 2 => L z.2) (fun z : Mode × Fin 2 => U z.2) hDbounds
  have hEbounds' : ∀ t i, L (gs t i)≤E (t,i) ∧ E (t,i)≤U (gs t i) := by
    intro t i
    exact hEbounds (t,i)
  have hQbounds : ∀ t i, L (quotientSide r e t i)≤
      quotientProfile r (quotientBlockTotals a K) e (t,i) ∧
      quotientProfile r (quotientBlockTotals a K) e (t,i)≤
        U (quotientSide r e t i) :=
    quotient_profile_bounds hs gs E r (quotientBlockTotals a K) e
      hEbal hEcard hEsum L U hEbounds'
  have hzero : ∀ t c, r c=0 → quotientBlockTotals a K t c=0 := by
    intro t c hc
    have hb := hEcard t c
    rw [hc,Nat.mul_zero] at hb
    have he : block gs t c=∅ := Finset.card_eq_zero.mp hb
    have hd := hEsum t c
    rw [he,Finset.sum_empty] at hd
    rcases mul_eq_zero.mp hd.symm with hs0 | hq
    · exact False.elim ((Nat.ne_of_gt hs) hs0)
    · exact hq
  have hQsum : ∀ t c, (∑ i ∈ block (quotientSide r e) t c,
      quotientProfile r (quotientBlockTotals a K) e (t,i))=
      quotientBlockTotals a K t c :=
    fun t c => quotient_block_sum r (quotientBlockTotals a K) e t c (hzero t c)
  have hQcard : ∀ (t : Mode) c, (block (quotientSide r e) t c).card=r c :=
    fun t c => quotient_side_card r e t c
  let uC : Layer → Category → ℝ := fun l c => u l (side c)
  let allowedC : Layer × (Mode → Category) → Prop :=
    fun z => allowed (z.1,fun t => side (z.2 t))
  have hsource : partialEnergy Prod.snd Prod.fst uC allowedC horizon charge n =
      labeledPartialEnergy (fun t i => side (g t i)) u allowed horizon
        (fun t i => charge (g t i)) := by
    rw [Labeled.population_labeled_partial_energy_eq g uC allowedC
      (fun c => hu (side c)) hh charge]
    exact labeled_partial_energy_refine g side u allowed horizon _
  have hscale : (s : EReal)*labeledPartialEnergy (quotientSide r e) u allowed horizon
      (BlockBalancing.degreeCharge offset (quotientSide r e)
        (quotientProfile r (quotientBlockTotals a K) e)) ≤
      (s : EReal)*labeledPartialEnergy (fun t i => side (g t i)) u allowed horizon
        (fun t i => charge (g t i)) := by
    rw [hreturn,← hsource]
    exact henergyE.trans henergyK
  refine ⟨K,hKa,hbal,hKsum,hQcard,hQsum,hQbounds,?_⟩
  exact cancel_positive_replication hs hscale

/-- An arbitrary actually realizable IG seed returns to one balanced
    lower-layer quotient. Its source categories encode the seed's own natural
    degrees; their range is derived from the actual tensor total margins. -/
theorem ig_profile_return {m T r q : ℕ} (hT : 0<T) (hr : 0<r) (hrm : r<m)
    (side : Fin T → Fin m → Fin 2) (δ : Fin T → Fin m → ℝ)
    (hside : ∀ t, (∑ i, (side t i).val)=r)
    (hseed : GeneralCP.IGProfileFeasible m T r q side δ)
    (allowed : Fin 2 × (Fin T → Fin 2) → Prop)
    (ha : ∀ (π : Equiv.Perm (Fin T)) z,
      allowed (cellPermutation π z) ↔ allowed z)
    {horizon : ℝ} (hh : 1≤horizon) :
    ∃ a : ℕ, ∃ K : Fin T → ℕ,
      (a : ℝ)=IG.finiteLowerMass m T r q ∧
      (∀ t, K t≤a) ∧ (∀ t v, K t≤K v+1) ∧
      (∑ t, K t)=IG.layerIndex m T r*a ∧
      (∀ t i, quotientProfile (igSideCount (IG.lowSize m r) r)
        (quotientBlockTotals a K) (igSideFinEquiv (Nat.le_of_lt hrm)) (t,i) ≤
          q+(quotientSide (igSideCount (IG.lowSize m r) r)
            (igSideFinEquiv (Nat.le_of_lt hrm)) t i).val) ∧
      labeledPartialEnergy
        (quotientSide (igSideCount (IG.lowSize m r) r)
          (igSideFinEquiv (Nat.le_of_lt hrm)))
        (IG.sideSlope m T r) allowed horizon
        (BlockBalancing.degreeCharge (PBEncoding.igOffset m T r q)
          (quotientSide (igSideCount (IG.lowSize m r) r)
            (igSideFinEquiv (Nat.le_of_lt hrm)))
          (quotientProfile (igSideCount (IG.lowSize m r) r)
            (quotientBlockTotals a K) (igSideFinEquiv (Nat.le_of_lt hrm)))) ≤
      labeledPartialEnergy side (IG.sideSlope m T r) allowed horizon δ := by
  classical
  obtain ⟨a,D,g,ha0,hgside,hgdegree,hgcharge,hDbound,hrow,hglobal⟩ :=
    PBEncoding.exists_ig_profile_encoding side δ hseed
  let H : Fin T → ℕ := fun t =>
    ∑ i ∈ block side t 1, D t i
  have hsumH : (∑ t, H t)=IG.layerIndex m T r*a := by
    simpa [H,block,Finset.sum_ite] using hglobal
  have hcard : ∀ t c,
      (block (fun t i => PBEncoding.categorySide q (g t i)) t c).card=
        igSideCount (IG.lowSize m r) r c := by
    intro t c
    simpa only [hgside] using ig_side_card side hside t c
  have hrowg : ∀ t, (∑ i, PBEncoding.categoryDegree q (g t i))=a := by
    intro t
    simpa only [hgdegree] using hrow t
  have hhighg : ∀ t,
      (∑ i ∈ block (fun t i => PBEncoding.categorySide q (g t i)) t 1,
        PBEncoding.categoryDegree q (g t i))=H t := by
    intro t
    simp only [hgside,hgdegree,H]
  have hb : ∀ c : PBEncoding.DegreeCategory q,
      0≤PBEncoding.categoryDegree q c ∧
        PBEncoding.categoryDegree q c≤q+(PBEncoding.categorySide q c).val :=
    fun c => ⟨Nat.zero_le _,PBEncoding.category_degree_bound q c⟩
  have hu : ∀ c, ∑ b, IG.sideSlope m T r b c=1 := by
    intro c
    simpa only [Fin.sum_univ_two] using IG.side_slopes_sum hT hr hrm c
  obtain ⟨K,hKa,hbal,hKsum,_,_,hQbound,henergy⟩ :=
    original_to_quotient g (PBEncoding.categorySide q)
      (PBEncoding.categoryDegree q) (PBEncoding.igOffset m T r q)
      (PBEncoding.categoryCharge q (PBEncoding.igOffset m T r q))
      (fun _ => rfl) (igSideCount (IG.lowSize m r) r)
      (igSideFinEquiv (Nat.le_of_lt hrm)) H hcard hrowg hhighg
      (fun _ => 0) (fun c => q+c.val) hb
      (IG.sideSlope m T r) allowed ha hu hh
  refine ⟨a,K,ha0,hKa,hbal,hKsum.trans hsumH,?_,?_⟩
  · intro t i
    exact (hQbound t i).2
  · simpa only [hgside,hgcharge] using henergy

/-- The CP-ready form uses the canonical two-block label set. The physical
    energy comparison survives its exact label bijection. -/
theorem ig_profile_return_sum {m T r q : ℕ} (hT : 0<T) (hr : 0<r) (hrm : r<m)
    (side : Fin T → Fin m → Fin 2) (δ : Fin T → Fin m → ℝ)
    (hside : ∀ t, (∑ i, (side t i).val)=r)
    (hseed : GeneralCP.IGProfileFeasible m T r q side δ)
    (allowed : Fin 2 × (Fin T → Fin 2) → Prop)
    (ha : ∀ (π : Equiv.Perm (Fin T)) z,
      allowed (cellPermutation π z) ↔ allowed z)
    {horizon : ℝ} (hh : 1≤horizon) :
    ∃ a : ℕ, ∃ K : Fin T → ℕ,
      (a : ℝ)=IG.finiteLowerMass m T r q ∧
      (∀ t, K t≤a) ∧ (∀ t v, K t≤K v+1) ∧
      (∑ t, K t)=IG.layerIndex m T r*a ∧
      (∀ t (i : Fin (IG.lowSize m r) ⊕ Fin r),
        PBCanonical.quotientProfileDegree (IG.lowSize m r) r a (K t) i ≤
          q+(PBCanonical.labelSide i).val) ∧
      labeledPartialEnergy
        (fun (_ : Fin T) (i : Fin (IG.lowSize m r) ⊕ Fin r) =>
          PBCanonical.labelSide i)
        (IG.sideSlope m T r) allowed horizon
        (fun t i => (PBCanonical.quotientProfileDegree (IG.lowSize m r) r a
          (K t) i : ℝ)-PBEncoding.igOffset m T r q (PBCanonical.labelSide i)) ≤
      labeledPartialEnergy side (IG.sideSlope m T r) allowed horizon δ := by
  classical
  obtain ⟨a,K,ha0,hKa,hbal,hKsum,hbound,henergy⟩ :=
    ig_profile_return hT hr hrm side δ hside hseed allowed ha hh
  have hu : ∀ c, ∑ b, IG.sideSlope m T r b c=1 := by
    intro c
    simpa only [Fin.sum_univ_two] using IG.side_slopes_sum hT hr hrm c
  have hre := labeled_partial_energy_reindex
    (quotientSide (igSideCount (IG.lowSize m r) r)
      (igSideFinEquiv (Nat.le_of_lt hrm)))
    (BlockBalancing.degreeCharge (PBEncoding.igOffset m T r q)
      (quotientSide (igSideCount (IG.lowSize m r) r)
        (igSideFinEquiv (Nat.le_of_lt hrm)))
      (quotientProfile (igSideCount (IG.lowSize m r) r)
        (quotientBlockTotals a K) (igSideFinEquiv (Nat.le_of_lt hrm))))
    (fun _ => sumSideFinEquiv (Nat.le_of_lt hrm))
    (IG.sideSlope m T r) allowed hu hh
  refine ⟨a,K,ha0,hKa,hbal,hKsum,?_,?_⟩
  · intro t i
    have hb := hbound t ((sumSideFinEquiv (Nat.le_of_lt hrm)) i)
    rw [quotient_side_of_sum,quotient_profile_of_sum] at hb
    exact hb
  · have heq : labeledPartialEnergy
          (fun (_ : Fin T) (i : Fin (IG.lowSize m r) ⊕ Fin r) =>
            PBCanonical.labelSide i)
          (IG.sideSlope m T r) allowed horizon
          (fun t i => (PBCanonical.quotientProfileDegree (IG.lowSize m r) r a
            (K t) i : ℝ)-PBEncoding.igOffset m T r q (PBCanonical.labelSide i)) =
        labeledPartialEnergy
          (quotientSide (igSideCount (IG.lowSize m r) r)
            (igSideFinEquiv (Nat.le_of_lt hrm)))
          (IG.sideSlope m T r) allowed horizon
          (BlockBalancing.degreeCharge (PBEncoding.igOffset m T r q)
            (quotientSide (igSideCount (IG.lowSize m r) r)
              (igSideFinEquiv (Nat.le_of_lt hrm)))
            (quotientProfile (igSideCount (IG.lowSize m r) r)
              (quotientBlockTotals a K) (igSideFinEquiv (Nat.le_of_lt hrm)))) := by
        simpa only [quotient_side_of_sum,quotient_profile_of_sum,
          BlockBalancing.degreeCharge] using hre
    exact heq.le.trans henergy

end DegreeSix.GeneralPopulation.PBReturn
