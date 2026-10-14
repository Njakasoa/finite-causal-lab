import DegreeSix.IntegerBlockBalancing
import DegreeSix.GeneralLabeledMixing
import DegreeSix.GeneralPopulationEnergyEquivalence

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralPopulation.Labeled.BlockBalancing
open scoped BigOperators

variable {Mode Label Category Layer : Type*}
variable [Fintype Mode] [Fintype Label] [Fintype Category] [Fintype Layer]
variable [DecidableEq Mode] [DecidableEq Label] [DecidableEq Category] [DecidableEq Layer]

def blockKey (g : Mode → Label → Category) (r : Mode × Label) : Mode × Category :=
  (r.1,g r.1 r.2)

def degreeCharge (a : Category → ℝ) (g : Mode → Label → Category)
    (D : Mode × Label → ℕ) : Population Mode Label :=
  fun t i => (D (t,i) : ℝ)-a (g t i)

/-- A real feasible cell tensor bounds every unrestricted labeled potential.
    It is an actual witness certificate, rather than a formal objective name. -/
def ProfileCertificate (g : Mode → Label → Category) (u : Layer → Category → ℝ)
    (allowed : Layer × (Mode → Category) → Prop) (horizon : ℝ)
    (δ : Population Mode Label) (R : ℝ) : Prop :=
  ∃ B, LabeledFeasible u allowed g B ∧ ∀ p, labeledObjective horizon δ B p≤R

omit [Fintype Mode] [Fintype Label] [Fintype Category] [Fintype Layer]
  [DecidableEq Category] [DecidableEq Layer] in
/-- Each actual integer unit transfer is the mixture of identity and a
    within-category exchange, with its common real offset retained exactly. -/
theorem charge_transfer_mix (a : Category → ℝ) (g : Mode → Label → Category)
    (D : Mode × Label → ℕ) (t : Mode) (i j : Label)
    (hg : g t i=g t j) (hd : D (t,j)+2≤D (t,i)) :
    degreeCharge a g (Blocks.transfer D (t,i) (t,j))=
      Mixing.mixedPopulation (1/((D (t,i) : ℝ)-(D (t,j) : ℝ))) t i j (degreeCharge a g D) := by
  have hne : i≠j := by intro he; subst j; omega
  have hr : (D (t,j) : ℝ)+2≤(D (t,i) : ℝ) := by exact_mod_cast hd
  have hw := Coupling.balancing_weight hr
  funext r k
  by_cases ht : r=t
  · subst r
    by_cases hi : k=i
    · subst k
      simp only [degreeCharge,Blocks.transfer,ite_true,Mixing.mixedPopulation,mixPopulation,
        Mixing.swapPopulation,Mixing.coordinateSwap,Equiv.swap_apply_left]
      rw [Nat.cast_sub (by omega : 1≤D (t,i)),Nat.cast_one,← hg]
      nlinarith [hw.2.2.1]
    by_cases hj : k=j
    · subst k
      simp only [degreeCharge,Blocks.transfer,Prod.mk.injEq,true_and,Ne.symm hne,
        ite_false,ite_true,Mixing.mixedPopulation,mixPopulation,Mixing.swapPopulation,
        Mixing.coordinateSwap,Equiv.swap_apply_right,Nat.cast_add,Nat.cast_one,hg]
      nlinarith [hw.2.2.2]
    · simp only [degreeCharge,Blocks.transfer,Prod.mk.injEq,true_and,hi,hj,
        ite_false,Mixing.mixedPopulation,mixPopulation,Mixing.swapPopulation,
        Mixing.coordinateSwap,ite_true,Equiv.swap_apply_of_ne_of_ne hi hj]
      ring
  · have hri : (r,k)≠(t,i) := by intro he; exact ht (congrArg Prod.fst he)
    have hrj : (r,k)≠(t,j) := by intro he; exact ht (congrArg Prod.fst he)
    simp only [degreeCharge,Blocks.transfer,hri,hrj,ite_false,Mixing.mixedPopulation,
      mixPopulation,Mixing.swapPopulation,Mixing.coordinateSwap,ht,Equiv.refl_apply]
    ring

omit [Fintype Category] [DecidableEq Category] [DecidableEq Layer] in
theorem block_moves_profile_certificate {u : Layer → Category → ℝ}
    {allowed : Layer × (Mode → Category) → Prop} {g : Mode → Label → Category}
    {horizon : ℝ} (a : Category → ℝ) (hu : ∀ c, ∑ l, u l c=1) (hh : 1≤horizon)
    {D E : Mode × Label → ℕ} {R : ℝ} (h : Blocks.Moves (blockKey g) D E)
    (hc : ProfileCertificate g u allowed horizon (degreeCharge a g D) R) :
    ProfileCertificate g u allowed horizon (degreeCharge a g E) R := by
  induction h with
  | refl => exact hc
  | step prior x y hγ hd ih =>
    obtain ⟨t,i⟩ := x
    obtain ⟨r,j⟩ := y
    have ht : t=r := congrArg Prod.fst hγ
    subst r
    have hg : g t i=g t j := congrArg Prod.snd hγ
    rw [charge_transfer_mix a g _ t i j hg hd]
    exact Mixing.mixed_certificate ih hu hh
      (Coupling.balancing_weight (by exact_mod_cast hd)).1
      (Coupling.balancing_weight (by exact_mod_cast hd)).2.1 t i j hg

omit [Fintype Category] [DecidableEq Category] [DecidableEq Layer] in
/-- The same terminating chain transports actual feasible cell tensors and
    decreases their extended energies, even when the initial energy is infinite. -/
theorem block_moves_coupling_energy {u : Layer → Category → ℝ}
    {allowed : Layer × (Mode → Category) → Prop} {g : Mode → Label → Category}
    {horizon : ℝ} (a : Category → ℝ) (hu : ∀ c, ∑ l, u l c=1) (hh : 1≤horizon)
    {D E : Mode × Label → ℕ} (h : Blocks.Moves (blockKey g) D E)
    {B : Layer × (Mode → Label) → ℝ} (hB : LabeledFeasible u allowed g B) :
    ∃ C, LabeledFeasible u allowed g C ∧
      labeledEnergy horizon (degreeCharge a g E) C≤labeledEnergy horizon (degreeCharge a g D) B := by
  induction h with
  | refl => exact ⟨B,hB,le_rfl⟩
  | step prior x y hγ hd ih =>
    rename_i E'
    obtain ⟨t,i⟩ := x
    obtain ⟨r,j⟩ := y
    have ht : t=r := congrArg Prod.fst hγ
    subst r
    have hg : g t i=g t j := congrArg Prod.snd hγ
    obtain ⟨C,hC,hCE⟩ := ih
    have hw := Coupling.balancing_weight (show (E' (t,j) : ℝ)+2≤(E' (t,i) : ℝ) by exact_mod_cast hd)
    refine ⟨Mixing.mixedWeights (1/((E' (t,i) : ℝ)-(E' (t,j) : ℝ))) t i j C,
      Mixing.mixed_feasible hC hw.1 hw.2.1 t i j hg,?_⟩
    rw [charge_transfer_mix a g _ t i j hg hd]
    apply le_trans (Mixing.mixed_energy_le hh hw.1 hw.2.1 t i j C (degreeCharge a g E') ?_) hCE
    intro k
    simp only [hC.2.2,hu]

omit [Fintype Category] [DecidableEq Category] [DecidableEq Layer] in
/-- Ordering of the actual infima follows from the transported couplings.
    Neither energy finiteness nor nonempty feasible sets nor attainment is assumed. -/
theorem block_moves_partial_energy_le {u : Layer → Category → ℝ}
    {allowed : Layer × (Mode → Category) → Prop} {g : Mode → Label → Category}
    {horizon : ℝ} (a : Category → ℝ) (hu : ∀ c, ∑ l, u l c=1) (hh : 1≤horizon)
    {D E : Mode × Label → ℕ} (h : Blocks.Moves (blockKey g) D E) :
    labeledPartialEnergy g u allowed horizon (degreeCharge a g E)≤
      labeledPartialEnergy g u allowed horizon (degreeCharge a g D) := by
  apply le_iInf
  intro B
  obtain ⟨C,hC,hCE⟩ := block_moves_coupling_energy a hu hh h B.property
  exact (labeled_partial_energy_le_of_feasible hC).trans hCE

omit [Fintype Category] [DecidableEq Category] [DecidableEq Layer] in
/-- A genuine finite integer descent balances every mode/category block.
    All weighted block degree moments are conserved along the actual moves. -/
theorem exists_balanced_profile_certificate {u : Layer → Category → ℝ}
    {allowed : Layer × (Mode → Category) → Prop} (g : Mode → Label → Category)
    (a : Category → ℝ) (hu : ∀ c, ∑ l, u l c=1) {horizon : ℝ} (hh : 1≤horizon)
    (D : Mode × Label → ℕ) (R : ℝ)
    (hc : ProfileCertificate g u allowed horizon (degreeCharge a g D) R) :
    ∃ E, ProfileCertificate g u allowed horizon (degreeCharge a g E) R ∧
      (∀ t i j, g t i=g t j → E (t,i)≤E (t,j)+1) ∧
      (∀ w : Mode × Category → ℝ,
        (∑ r, (E r : ℝ)*w (blockKey g r))=∑ r, (D r : ℝ)*w (blockKey g r)) ∧
      Blocks.Moves (blockKey g) D E := by
  obtain ⟨E,h,hb⟩ := Blocks.exists_balanced_moves (blockKey g) D
  refine ⟨E,block_moves_profile_certificate a hu hh h hc,?_,Blocks.moves_block_moment h,h⟩
  intro t i j hg
  exact hb (t,i) (t,j) (Prod.ext rfl hg)

omit [Fintype Category] [DecidableEq Category] [DecidableEq Layer] in
theorem exists_balanced_bounded_profile_certificate {u : Layer → Category → ℝ}
    {allowed : Layer × (Mode → Category) → Prop} (g : Mode → Label → Category)
    (a : Category → ℝ) (hu : ∀ c, ∑ l, u l c=1) {horizon : ℝ} (hh : 1≤horizon)
    (D : Mode × Label → ℕ) (R : ℝ) (L U : Mode × Category → ℕ)
    (hc : ProfileCertificate g u allowed horizon (degreeCharge a g D) R)
    (hD : ∀ r, L (blockKey g r)≤D r ∧ D r≤U (blockKey g r)) :
    ∃ E, ProfileCertificate g u allowed horizon (degreeCharge a g E) R ∧
      (∀ t i j, g t i=g t j → E (t,i)≤E (t,j)+1) ∧
      (∀ r, L (blockKey g r)≤E r ∧ E r≤U (blockKey g r)) ∧
      (∀ w : Mode × Category → ℝ,
        (∑ r, (E r : ℝ)*w (blockKey g r))=∑ r, (D r : ℝ)*w (blockKey g r)) ∧
      Blocks.Moves (blockKey g) D E := by
  obtain ⟨E,hc',hb,hm,h⟩ := exists_balanced_profile_certificate g a hu hh D R hc
  exact ⟨E,hc',hb,Blocks.moves_bounds h L U hD,hm,h⟩

omit [Fintype Category] [DecidableEq Category] [DecidableEq Layer] in
/-- Balancing compares the true extended optimization values even when there
    is no finite certificate for the original profile. -/
theorem exists_balanced_profile_energy {u : Layer → Category → ℝ}
    {allowed : Layer × (Mode → Category) → Prop} (g : Mode → Label → Category)
    (a : Category → ℝ) (hu : ∀ c, ∑ l, u l c=1) {horizon : ℝ} (hh : 1≤horizon)
    (D : Mode × Label → ℕ) :
    ∃ E, (∀ t i j, g t i=g t j → E (t,i)≤E (t,j)+1) ∧
      (∀ w : Mode × Category → ℝ,
        (∑ r, (E r : ℝ)*w (blockKey g r))=∑ r, (D r : ℝ)*w (blockKey g r)) ∧
      Blocks.Moves (blockKey g) D E ∧
      labeledPartialEnergy g u allowed horizon (degreeCharge a g E)≤
        labeledPartialEnergy g u allowed horizon (degreeCharge a g D) := by
  obtain ⟨E,h,hb⟩ := Blocks.exists_balanced_moves (blockKey g) D
  refine ⟨E,?_,Blocks.moves_block_moment h,h,block_moves_partial_energy_le a hu hh h⟩
  intro t i j hg
  exact hb (t,i) (t,j) (Prod.ext rfl hg)

end DegreeSix.GeneralPopulation.Labeled.BlockBalancing
