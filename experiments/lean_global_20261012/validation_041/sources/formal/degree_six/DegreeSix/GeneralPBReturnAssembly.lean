import DegreeSix.GeneralPBReturnBlocks
import DegreeSix.GeneralPopulationFirstPhase

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralPopulation.PBReturn
open scoped BigOperators
open Labeled

variable {Mode Label Category Side Layer : Type*}
variable [Fintype Mode] [Fintype Label] [Fintype Category] [Fintype Side] [Fintype Layer]
variable [DecidableEq Mode] [DecidableEq Label] [DecidableEq Category]
variable [DecidableEq Side] [DecidableEq Layer]

omit [Fintype Mode] [Fintype Side] [Fintype Layer] [DecidableEq Mode]
  [DecidableEq Label] [DecidableEq Layer] in
/-- Aggregating category counts by side gives the cardinality of the actual
    side block, including empty categories. -/
theorem category_side_count (g : Mode → Label → Category)
    (side : Category → Side) (t : Mode) (c : Side) :
    (∑ d, counts g t d * (if side d=c then (1 : ℝ) else 0)) =
      ((block (fun t i => side (g t i)) t c).card : ℝ) := by
  simp only [counts]
  rw [Partitions.sum_counts (g t) (fun d => if side d=c then (1 : ℝ) else 0)]
  simp [block]

omit [Fintype Mode] [Fintype Side] [Fintype Layer] [DecidableEq Mode]
  [DecidableEq Label] [DecidableEq Layer] in
/-- The analogous weighted aggregation is the exact integer degree sum of
    one side block. -/
theorem category_side_degree (g : Mode → Label → Category)
    (side : Category → Side) (degree : Category → ℕ) (t : Mode) (c : Side) :
    (∑ d, counts g t d * (if side d=c then (degree d : ℝ) else 0)) =
      ∑ i ∈ block (fun t i => side (g t i)) t c, (degree (g t i) : ℝ) := by
  simp only [counts]
  rw [Partitions.sum_counts (g t)
    (fun d => if side d=c then (degree d : ℝ) else 0)]
  simp [block, Finset.sum_ite]

omit [Fintype Mode] [Fintype Side] [Fintype Layer] [DecidableEq Mode]
  [DecidableEq Label] [DecidableEq Layer] in
theorem category_total_count (g : Mode → Label → Category) (t : Mode) :
    (∑ c, counts g t c) = (Fintype.card Label : ℝ) := by
  have h := Partitions.sum_counts (g t) (fun _ => (1 : ℝ))
  simpa only [counts, mul_one, Finset.sum_const, Finset.card_univ, nsmul_eq_mul,
    mul_one] using h

omit [Fintype Mode] [Fintype Side] [Fintype Layer] [DecidableEq Mode]
  [DecidableEq Label] [DecidableEq Layer] in
theorem category_total_degree (g : Mode → Label → Category)
    (degree : Category → ℕ) (t : Mode) :
    (∑ c, counts g t c * (degree c : ℝ)) =
      ∑ i, (degree (g t i) : ℝ) :=
  Partitions.sum_counts (g t) (fun c => (degree c : ℝ))

omit [Fintype Mode] [Fintype Category] [Fintype Side] [Fintype Layer] [DecidableEq Mode]
  [DecidableEq Label] [DecidableEq Layer] in
theorem counts_rational (g : Mode → Label → Category) :
    Dilation.Rational (counts g) := by
  intro t c
  refine ⟨((Partitions.fiber (g t) c).card : ℚ),?_⟩
  simp [counts,Partitions.count]

omit [Fintype Mode] [Fintype Category] [Fintype Side] [Fintype Layer] [DecidableEq Mode]
  [DecidableEq Label] [DecidableEq Layer] in
theorem counts_nonnegative (g : Mode → Label → Category) :
    Dilation.Nonnegative (counts g) := by
  intro t c
  exact Partitions.count_nonneg (g t) c

omit [Fintype Category] [Fintype Side] [Fintype Layer] [DecidableEq Category]
  [DecidableEq Label] [DecidableEq Layer] in
theorem block_degree_sum_eq_weighted (g : Mode → Label → Side)
    (D : Mode × Label → ℕ) (t : Mode) (c : Side) :
    (∑ i ∈ block g t c, (D (t,i) : ℝ)) =
      ∑ z : Mode × Label, (D z : ℝ) *
        (if BlockBalancing.blockKey g z=(t,c) then (1 : ℝ) else 0) := by
  classical
  calc
    _ = ∑ i : Label, if g t i=c then (D (t,i) : ℝ) else 0 := by
      simp only [block]
      rw [Finset.sum_ite]
      simp
    _ = ∑ z : Mode × Label, if z.1=t ∧ g z.1 z.2=c then (D z : ℝ) else 0 := by
      symm
      rw [Fintype.sum_prod_type]
      calc
        _ = ∑ x : Mode, if x=t then
              (∑ i : Label, if g x i=c then (D (x,i) : ℝ) else 0) else 0 := by
          apply Finset.sum_congr rfl
          intro x _
          by_cases hx : x=t
          · subst x; simp
          · simp [hx]
        _ = _ := by simp
    _ = _ := by simp [BlockBalancing.blockKey]

omit [Fintype Side] in
/-- Every integer balancing step preserves the degree sum separately in
    each mode/side block. -/
theorem block_degree_sum_moves (g : Mode → Label → Side)
    {D E : Mode × Label → ℕ}
    (h : Blocks.Moves (BlockBalancing.blockKey g) D E) (t : Mode) (c : Side) :
    (∑ i ∈ block g t c, D (t,i))=(∑ i ∈ block g t c, E (t,i)) := by
  classical
  have hm := Blocks.moves_block_moment h
    (fun z : Mode × Side => if z=(t,c) then (1 : ℝ) else 0)
  have hD := block_degree_sum_eq_weighted g D t c
  have hE := block_degree_sum_eq_weighted g E t c
  have hcast : (∑ i ∈ block g t c, (D (t,i) : ℝ)) =
      ∑ i ∈ block g t c, (E (t,i) : ℝ) := hD.trans (hm.symm.trans hE.symm)
  exact_mod_cast hcast

omit [Fintype Label] [DecidableEq Label] [Fintype Side] in
/-- An integral population table is realized on one common clone label set.
    The same realization is balanced by side, quotient-ed, and used for the
    actual extended-energy comparison. No finiteness of the energy is assumed. -/
theorem integral_population_return {m s : ℕ} (hs : 0<s)
    (k : Mode → Category → ℕ) (hkrow : ∀ t, (∑ c, k t c)=s*m)
    (side : Category → Side) (degree : Category → ℕ)
    (offset : Side → ℝ) (charge : Category → ℝ)
    (hcharge : ∀ c, charge c=(degree c : ℝ)-offset (side c))
    (r : Side → ℕ) (Q : Mode → Side → ℕ)
    (e : (Σ c : Side, Fin (r c)) ≃ Fin m)
    (hcard : ∀ t c, (∑ d, (k t d : ℝ)*
      (if side d=c then (1 : ℝ) else 0))=(s*r c : ℕ))
    (hsum : ∀ t c, (∑ d, (k t d : ℝ)*
      (if side d=c then (degree d : ℝ) else 0))=(s*Q t c : ℕ))
    (u : Layer → Side → ℝ) (allowed : Layer × (Mode → Side) → Prop)
    (hu : ∀ c, ∑ l, u l c=1) {horizon : ℝ} (hh : 1≤horizon) :
    ∃ g : Mode → Fin (s*m) → Category,
    ∃ E : Mode × Fin (s*m) → ℕ,
      (∀ t c, counts g t c=(k t c : ℝ)) ∧
      (∀ t i j, side (g t i)=side (g t j) → E (t,i)≤E (t,j)+1) ∧
      Blocks.Moves (BlockBalancing.blockKey (fun t i => side (g t i)))
        (fun z => degree (g z.1 z.2)) E ∧
      (∀ t c, (block (fun t i => side (g t i)) t c).card=s*r c) ∧
      (∀ t c, (∑ i ∈ block (fun t i => side (g t i)) t c,
        E (t,i))=s*Q t c) ∧
      (s : EReal)*labeledPartialEnergy (quotientSide r e) u allowed horizon
        (BlockBalancing.degreeCharge offset (quotientSide r e) (quotientProfile r Q e))=
        labeledPartialEnergy (fun t i => side (g t i)) u allowed horizon
          (BlockBalancing.degreeCharge offset (fun t i => side (g t i)) E) ∧
      labeledPartialEnergy (fun t i => side (g t i)) u allowed horizon
          (BlockBalancing.degreeCharge offset (fun t i => side (g t i)) E) ≤
        partialEnergy Prod.snd Prod.fst (fun l c => u l (side c))
          (fun z => allowed (z.1,fun t => side (z.2 t))) horizon charge
          (fun t c => (k t c : ℝ)) := by
  classical
  obtain ⟨g,hg⟩ := Labeled.exists_population_partition k (s*m) hkrow
  let gs : Mode → Fin (s*m) → Side := fun t i => side (g t i)
  let D : Mode × Fin (s*m) → ℕ := fun z => degree (g z.1 z.2)
  have hDcharge : BlockBalancing.degreeCharge offset gs D =
      (fun t i => charge (g t i)) := by
    funext t i
    exact (hcharge (g t i)).symm
  have hsource : labeledPartialEnergy gs u allowed horizon
      (BlockBalancing.degreeCharge offset gs D) =
      partialEnergy Prod.snd Prod.fst (fun l c => u l (side c))
        (fun z => allowed (z.1,fun t => side (z.2 t))) horizon charge
        (fun t c => (k t c : ℝ)) := by
    rw [hDcharge]
    rw [← Labeled.population_partial_energy_eq_of_counts k g hg
      (fun l c => u l (side c))
      (fun z => allowed (z.1,fun t => side (z.2 t)))
      (fun c => hu (side c)) hh charge]
    exact labeled_partial_energy_refine g side u allowed horizon _
  obtain ⟨E,hbal,_,hmoves,henergy⟩ :=
    BlockBalancing.exists_balanced_profile_energy gs offset hu hh D
  have hcardg : ∀ t c, (block gs t c).card=s*r c := by
    intro t c
    have h := category_side_count g side t c
    simp only [hg] at h
    rw [hcard t c] at h
    exact_mod_cast h.symm
  have hsumD : ∀ t c, (∑ i ∈ block gs t c, D (t,i))=s*Q t c := by
    intro t c
    have h := category_side_degree g side degree t c
    simp only [hg] at h
    rw [hsum t c] at h
    exact_mod_cast h.symm
  have hsumE : ∀ t c, (∑ i ∈ block gs t c, E (t,i))=s*Q t c := by
    intro t c
    rw [← block_degree_sum_moves gs hmoves t c]
    exact hsumD t c
  have hreturn := balanced_blocks_return hs gs E r Q e hbal hcardg hsumE
    offset u allowed hu hh
  refine ⟨g,E,hg,hbal,hmoves,hcardg,hsumE,hreturn,?_⟩
  exact henergy.trans hsource.le

/-- Positive replication can be cancelled even when either true infimum is
    infinite. -/
theorem cancel_positive_replication {s : ℕ} (hs : 0<s) {x y : EReal}
    (h : (s : EReal)*x≤(s : EReal)*y) : x≤y := by
  have hsreal : (0 : ℝ)<(s : ℝ) := Nat.cast_pos.mpr hs
  have hinv : (0 : EReal)≤((s : ℝ)⁻¹ : EReal) :=
    EReal.coe_le_coe_iff.mpr (inv_nonneg.mpr hsreal.le)
  have h' := mul_le_mul_of_nonneg_left h hinv
  have hunit : ((s : ℝ)⁻¹ : EReal)*(s : EReal)=1 := by
    calc
      _ = (((s : ℝ)⁻¹*(s : ℝ) : ℝ) : EReal) := (EReal.coe_mul _ _).symm
      _ = 1 := by rw [inv_mul_cancel₀ hsreal.ne']; rfl
  simpa only [← mul_assoc,hunit,one_mul] using h'

def quotientBlockTotals (a : ℕ) (K : Mode → ℕ) : Mode → Fin 2 → ℕ :=
  fun t c => if c=1 then K t else a-K t

omit [Fintype Mode] [Fintype Label] [Fintype Side] [Fintype Layer]
  [DecidableEq Mode] [DecidableEq Label] [DecidableEq Category]
  [DecidableEq Side] [DecidableEq Layer] in
theorem two_side_degree_split (side : Category → Fin 2)
    (degree : Category → ℕ) (p : Category → ℝ) :
    (∑ c, p c*(degree c : ℝ)) =
      (∑ c, p c*(if side c=0 then (degree c : ℝ) else 0))+
      (∑ c, p c*(if side c=1 then (degree c : ℝ) else 0)) := by
  rw [← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro c _
  have h : ∀ z : Fin 2,
      p c*(degree c : ℝ) =
        p c*(if z=0 then (degree c : ℝ) else 0)+
          p c*(if z=1 then (degree c : ℝ) else 0) := by
    intro z
    fin_cases z <;> simp
  exact h (side c)

omit [Fintype Label] [Fintype Side] [DecidableEq Label] [DecidableEq Side]
  [DecidableEq Category] [DecidableEq Layer] in
/-- The terminating rational mode mixtures, positive denominator clearing,
    and both integral side moments are extracted from the same population. -/
theorem balanced_integral_data {m a : ℕ}
    (n : Population Mode Category) (side : Category → Fin 2)
    (degree : Category → ℕ) (r : Fin 2 → ℕ) (H : Mode → ℕ)
    (hn : Dilation.Nonnegative n) (hr : Dilation.Rational n)
    (hrow : ∀ t, (∑ c, n t c)=(m : ℝ))
    (hside : ∀ t c, (∑ d, n t d*(if side d=c then (1 : ℝ) else 0))=(r c : ℝ))
    (htotal : ∀ t, (∑ c, n t c*(degree c : ℝ))=(a : ℝ))
    (hhigh : ∀ t, (∑ c, n t c*(if side c=1 then (degree c : ℝ) else 0))=(H t : ℝ))
    (u : Layer → Fin 2 → ℝ) (allowed : Layer × (Mode → Fin 2) → Prop)
    (ha : ∀ (π : Mode ≃ Mode) z, allowed (cellPermutation π z) ↔ allowed z)
    (horizon : ℝ) (charge : Category → ℝ) :
    ∃ K : Mode → ℕ, ∃ p : Population Mode Category,
    ∃ s : ℕ, ∃ k : Mode → Category → ℕ,
      0<s ∧ (∀ t, K t≤a) ∧ (∀ t v, K t≤K v+1) ∧
      (∑ t, K t)=(∑ t, H t) ∧
      (∀ t c, (k t c : ℝ)=(s : ℝ)*p t c) ∧
      (∀ c, (∑ t, p t c)=∑ t, n t c) ∧
      (∀ t, (∑ c, k t c)=s*m) ∧
      (∀ t c, (∑ d, (k t d : ℝ)*(if side d=c then (1 : ℝ) else 0))=
        (s*r c : ℕ)) ∧
      (∀ t c, (∑ d, (k t d : ℝ)*
        (if side d=c then (degree d : ℝ) else 0))=
        (s*quotientBlockTotals a K t c : ℕ)) ∧
      partialEnergy Prod.snd Prod.fst (fun l c => u l (side c))
        (fun z => allowed (z.1,fun t => side (z.2 t))) horizon charge
        (fun t c => (k t c : ℝ)) ≤
        (s : EReal)*partialEnergy Prod.snd Prod.fst (fun l c => u l (side c))
          (fun z => allowed (z.1,fun t => side (z.2 t))) horizon charge n := by
  let uC : Layer → Category → ℝ := fun l c => u l (side c)
  let allowedC : Layer × (Mode → Category) → Prop :=
    fun z => allowed (z.1,fun t => side (z.2 t))
  have haC : ∀ (π : Mode ≃ Mode) z, allowedC (cellPermutation π z) ↔ allowedC z := by
    intro π z
    simpa only [allowedC,cellPermutation,Equiv.coe_fn_mk] using
      ha π (z.1,fun t => side (z.2 t))
  have hmhigh : ∀ t, Balancing.moment
      (fun c => if side c=1 then (degree c : ℝ) else 0) n t=(H t : ℝ) := hhigh
  obtain ⟨K,p,hmove,hbal,hmK,hsumK,hrp,hnp,hcat,hcommon,henergy⟩ :=
    Balancing.balanced_population_extended_value
      (u := uC) (allowed := allowedC) (horizon := horizon) (δ := charge)
      haC (fun c => if side c=1 then (degree c : ℝ) else 0) H n hmhigh hr hn
  have hrowp : ∀ t, (∑ c, p t c)=(m : ℝ) := by
    have h := hcommon (fun _ => (1 : ℝ)) m (by simpa only [Balancing.moment,mul_one] using hrow)
    simpa only [Balancing.moment,mul_one] using h
  have hsidep : ∀ t c,
      (∑ d, p t d*(if side d=c then (1 : ℝ) else 0))=(r c : ℝ) := by
    intro t c
    exact hcommon (fun d => if side d=c then 1 else 0) (r c) (hside · c) t
  have htotalp : ∀ t, (∑ c, p t c*(degree c : ℝ))=(a : ℝ) := by
    exact hcommon (fun c => (degree c : ℝ)) a htotal
  have hlow0 : ∀ t, 0≤(∑ c, p t c*(if side c=0 then (degree c : ℝ) else 0)) := by
    intro t
    apply Finset.sum_nonneg
    intro c _
    exact mul_nonneg (hnp t c) (by split_ifs <;> positivity)
  have hKa : ∀ t, K t≤a := by
    intro t
    have hs := two_side_degree_split side degree (p t)
    have hreal : (K t : ℝ)≤(a : ℝ) := by
      have hh := hmK t
      dsimp only [Balancing.moment] at hh
      linarith [htotalp t,hlow0 t]
    exact_mod_cast hreal
  have hQp : ∀ t c, (∑ d, p t d*
      (if side d=c then (degree d : ℝ) else 0))=
      (quotientBlockTotals a K t c : ℝ) := by
    intro t c
    fin_cases c
    · have hs := two_side_degree_split side degree (p t)
      have hh := hmK t
      dsimp only [Balancing.moment] at hh
      change (∑ d, p t d*(if side d=0 then (degree d : ℝ) else 0))=
        ((a-K t : ℕ) : ℝ)
      rw [Nat.cast_sub (hKa t)]
      linarith [htotalp t]
    · change (∑ d, p t d*(if side d=1 then (degree d : ℝ) else 0))=(K t : ℝ)
      exact hmK t
  obtain ⟨s,k,hs,hk⟩ := Dilation.clear_denominators p hrp hnp
  have hkrow : ∀ t, (∑ c, k t c)=s*m :=
    Dilation.scaled_row_total (fun _ => m) hk hrowp
  have hkside : ∀ t c, (∑ d, (k t d : ℝ)*
      (if side d=c then (1 : ℝ) else 0))=(s*r c : ℕ) := by
    intro t c
    rw [Dilation.scaled_row_moment (fun _ d => if side d=c then (1 : ℝ) else 0) hk t,
      hsidep t c]
    simp only [Nat.cast_mul]
  have hkQ : ∀ t c, (∑ d, (k t d : ℝ)*
      (if side d=c then (degree d : ℝ) else 0))=
      (s*quotientBlockTotals a K t c : ℕ) := by
    intro t c
    rw [Dilation.scaled_row_moment
      (fun _ d => if side d=c then (degree d : ℝ) else 0) hk t,hQp t c]
    simp only [Nat.cast_mul]
  have hkeq : (fun t c => (k t c : ℝ))=(s : ℝ) • p := by
    funext t c
    exact hk t c
  have hsE : (0 : EReal)≤(s : EReal) := by exact_mod_cast (Nat.zero_le s)
  have henergys : partialEnergy Prod.snd Prod.fst uC allowedC horizon charge
      (fun t c => (k t c : ℝ)) ≤
      (s : EReal)*partialEnergy Prod.snd Prod.fst uC allowedC horizon charge n := by
    rw [hkeq,partial_energy_smul p (Nat.cast_nonneg s)]
    exact mul_le_mul_of_nonneg_left henergy hsE
  exact ⟨K,p,s,k,hs,hKa,hbal,hsumK,hk,hcat,hkrow,hkside,hkQ,henergys⟩

end DegreeSix.GeneralPopulation.PBReturn
