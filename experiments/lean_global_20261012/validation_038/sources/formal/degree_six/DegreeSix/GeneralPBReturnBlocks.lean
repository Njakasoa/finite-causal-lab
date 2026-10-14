import DegreeSix.GeneralLabeledReplication
import DegreeSix.GeneralPopulationRealization
import DegreeSix.GeneralLabeledBlockBalancing
import DegreeSix.GeneralBlockQuotient
import Mathlib.Logic.Equiv.Prod

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralPopulation.PBReturn
open scoped BigOperators
open Labeled

variable {Mode A B Side Layer : Type*}
variable [Fintype Mode] [Fintype A] [Fintype B] [Fintype Side] [Fintype Layer]
variable [DecidableEq Mode] [DecidableEq A] [DecidableEq B]
variable [DecidableEq Side] [DecidableEq Layer]

omit [Fintype Side] [DecidableEq Side] [DecidableEq A] [DecidableEq Layer] in
/-- Refining a category by its degree changes neither the feasible labeled
    arrays nor their actual extended partial infimum. -/
theorem labeled_partial_energy_refine {Category : Type*} [Fintype Category]
    [DecidableEq Category] (g : Mode → A → Category) (side : Category → Side)
    (u : Layer → Side → ℝ) (allowed : Layer × (Mode → Side) → Prop)
    (H : ℝ) (δ : Population Mode A) :
    labeledPartialEnergy g (fun l c => u l (side c))
      (fun z => allowed (z.1,fun t => side (z.2 t))) H δ =
      labeledPartialEnergy (fun t i => side (g t i)) u allowed H δ := by
  rfl

omit [Fintype Side] [DecidableEq Side] in
/-- Independent label equivalences in all modes preserve the true infimum.
    The proof uses actual category counts and uniform disaggregation, so it
    includes empty fibers, empty feasible sets and infinite energies. -/
theorem labeled_partial_energy_reindex (g : Mode → A → Side)
    (δ : Population Mode A) (e : Mode → B ≃ A)
    (u : Layer → Side → ℝ) (allowed : Layer × (Mode → Side) → Prop)
    (hu : ∀ c, ∑ l, u l c=1) {H : ℝ} (hH : 1≤H) :
    labeledPartialEnergy (fun t j => g t (e t j)) u allowed H
      (fun t j => δ t (e t j)) = labeledPartialEnergy g u allowed H δ := by
  let gA : Mode → A → Mode × A := fun t i => (t,i)
  let gB : Mode → B → Mode × A := fun t j => (t,e t j)
  let U : Layer → Mode × A → ℝ := fun l z => u l (g z.1 z.2)
  let allowed' : Layer × (Mode → Mode × A) → Prop :=
    fun z => allowed (z.1,fun t => g (z.2 t).1 (z.2 t).2)
  let δ' : Mode × A → ℝ := fun z => δ z.1 z.2
  have hU : ∀ c, ∑ l, U l c=1 := fun c => hu (g c.1 c.2)
  have hc : counts gB=counts gA := by
    funext t c
    exact Partitions.count_equiv (e t) (fun i => (t,i)) c
  have hA := population_labeled_partial_energy_eq gA U allowed' hU hH δ'
  have hB := population_labeled_partial_energy_eq gB U allowed' hU hH δ'
  change labeledPartialEnergy gB U allowed' H (fun t j => δ' (gB t j)) =
    labeledPartialEnergy gA U allowed' H (fun t i => δ' (gA t i))
  rw [← hB,← hA,hc]

omit [Fintype B] [DecidableEq B] [Fintype Side] [DecidableEq Side] in
/-- Replication also scales an arbitrary mode-dependent labeled charge.
    This is a mathematical optimization identity; it defines no machine. -/
theorem labeled_partial_energy_replication (g : Mode → A → Side)
    (δ : Population Mode A) (s : ℕ) (u : Layer → Side → ℝ)
    (allowed : Layer × (Mode → Side) → Prop)
    (hu : ∀ c, ∑ l, u l c=1) {H : ℝ} (hH : 1≤H) :
    labeledPartialEnergy (cloneMap g s) u allowed H (fun t z => δ t z.1)=
      (s : EReal)*labeledPartialEnergy g u allowed H δ := by
  let gA : Mode → A → Mode × A := fun t i => (t,i)
  let U : Layer → Mode × A → ℝ := fun l z => u l (g z.1 z.2)
  let allowed' : Layer × (Mode → Mode × A) → Prop :=
    fun z => allowed (z.1,fun t => g (z.2 t).1 (z.2 t).2)
  let δ' : Mode × A → ℝ := fun z => δ z.1 z.2
  exact labeled_partial_energy_clone gA s U allowed'
    (fun c => hu (g c.1 c.2)) hH δ'

def block (g : Mode → A → Side) (t : Mode) (c : Side) : Finset A :=
  Finset.univ.filter (fun i => g t i=c)

def quotientSide {m : ℕ} (r : Side → ℕ)
    (e : (Σ c : Side, Fin (r c)) ≃ Fin m) : Mode → Fin m → Side :=
  fun _ i => (e.symm i).1

def quotientProfile {m : ℕ} (r : Side → ℕ) (Q : Mode → Side → ℕ)
    (e : (Σ c : Side, Fin (r c)) ≃ Fin m) : Mode × Fin m → ℕ :=
  fun z => BlockQuotient.quotientDegree (r (e.symm z.2).1)
    (Q z.1 (e.symm z.2).1) (e.symm z.2).2

omit [Fintype B] [Fintype Layer] [DecidableEq B] [DecidableEq Layer]
  [Fintype Mode] [Fintype Side] [DecidableEq Mode] [DecidableEq A] in
/-- The separately constructed block bijections assemble into a genuine
    bijection from clone labels to copies of one profile on `Fin m`. -/
theorem balanced_blocks_equiv {m s : ℕ} (hs : 0<s)
    (g : Mode → A → Side) (D : Mode × A → ℕ)
    (r : Side → ℕ) (Q : Mode → Side → ℕ)
    (e : (Σ c : Side, Fin (r c)) ≃ Fin m)
    (hb : ∀ t i j, g t i=g t j → D (t,i)≤D (t,j)+1)
    (hcard : ∀ t c, (block g t c).card=s*r c)
    (hsum : ∀ t c, (∑ i ∈ block g t c, D (t,i))=s*Q t c) :
    ∃ f : Mode → A ≃ (Fin m × Fin s),
      (∀ t i, quotientSide r e t (f t i).1=g t i) ∧
      (∀ t i, quotientProfile r Q e (t,(f t i).1)=D (t,i)) := by
  classical
  have hblock : ∀ t c, ∃ b : (block g t c) ≃ (Fin (r c) × Fin s),
      ∀ i : block g t c, BlockQuotient.quotientDegree (r c) (Q t c) (b i).1=D (t,i) := by
    intro t c
    apply BlockQuotient.balanced_clone_equiv (block g t c) (fun i => D (t,i)) s
      (r c) (Q t c) hs ?_ (hcard t c) (hsum t c)
    intro i hi j hj
    exact hb t i j ((Finset.mem_filter.mp hi).2.trans (Finset.mem_filter.mp hj).2.symm)
  choose b hbD using hblock
  let partition (t : Mode) : (Σ c : Side, block g t c) ≃ A :=
    { toFun := fun z => z.2.1
      invFun := fun i => ⟨g t i,⟨i,by simp [block]⟩⟩
      left_inv := by
        rintro ⟨c,⟨i,hi⟩⟩
        have he : g t i=c := (Finset.mem_filter.mp hi).2
        subst c
        rfl
      right_inv := fun _ => rfl }
  let f (t : Mode) : A ≃ (Fin m × Fin s) := (partition t).symm.trans
    ((Equiv.sigmaCongrRight (b t)).trans
      ((Equiv.sigmaProdDistrib (fun c : Side => Fin (r c)) (Fin s)).symm.trans
        (Equiv.prodCongr e (Equiv.refl (Fin s)))))
  refine ⟨f,?_,?_⟩
  · intro t i
    change (e.symm (e ⟨g t i,(b t (g t i) ⟨i,by simp [block]⟩).1⟩)).1=g t i
    rw [e.symm_apply_apply]
  · intro t i
    change (fun z : Σ c : Side, Fin (r c) =>
      BlockQuotient.quotientDegree (r z.1) (Q t z.1) z.2)
      (e.symm (e ⟨g t i,(b t (g t i) ⟨i,by simp [block]⟩).1⟩))=D (t,i)
    rw [e.symm_apply_apply]
    exact hbD t (g t i) ⟨i,by simp [block]⟩

omit [Fintype B] [DecidableEq B] [Fintype Side] in
/-- The exact quotient return compares the actual extended infima, with the
    very same balanced clone and quotient witnesses. -/
theorem balanced_blocks_return {m s : ℕ} (hs : 0<s)
    (g : Mode → A → Side) (D : Mode × A → ℕ)
    (r : Side → ℕ) (Q : Mode → Side → ℕ)
    (e : (Σ c : Side, Fin (r c)) ≃ Fin m)
    (hb : ∀ t i j, g t i=g t j → D (t,i)≤D (t,j)+1)
    (hcard : ∀ t c, (block g t c).card=s*r c)
    (hsum : ∀ t c, (∑ i ∈ block g t c, D (t,i))=s*Q t c)
    (offset : Side → ℝ) (u : Layer → Side → ℝ)
    (allowed : Layer × (Mode → Side) → Prop)
    (hu : ∀ c, ∑ l, u l c=1) {H : ℝ} (hH : 1≤H) :
    (s : EReal)*labeledPartialEnergy (quotientSide r e) u allowed H
      (BlockBalancing.degreeCharge offset (quotientSide r e) (quotientProfile r Q e))=
      labeledPartialEnergy g u allowed H (BlockBalancing.degreeCharge offset g D) := by
  obtain ⟨f,hside,hdegree⟩ := balanced_blocks_equiv hs g D r Q e hb hcard hsum
  have hside' : (fun t z => g t ((f t).symm z))=cloneMap (quotientSide r e) s := by
    funext t z
    have h := hside t ((f t).symm z)
    simpa only [Equiv.apply_symm_apply,cloneMap] using h.symm
  have hdegree' : (fun t z => BlockBalancing.degreeCharge offset g D t ((f t).symm z))=
      (fun t z => BlockBalancing.degreeCharge offset (quotientSide r e)
        (quotientProfile r Q e) t z.1) := by
    funext t z
    have hd := hdegree t ((f t).symm z)
    have hg := hside t ((f t).symm z)
    simp only [Equiv.apply_symm_apply] at hd hg
    simp only [BlockBalancing.degreeCharge,← hd,← hg]
  have hre := labeled_partial_energy_reindex g (BlockBalancing.degreeCharge offset g D)
    (fun t => (f t).symm) u allowed hu hH
  rw [hside',hdegree'] at hre
  exact (labeled_partial_energy_replication (quotientSide r e)
    (BlockBalancing.degreeCharge offset (quotientSide r e) (quotientProfile r Q e))
      s u allowed hu hH).symm.trans hre

omit [Fintype B] [Fintype Layer] [DecidableEq B] [DecidableEq Layer]
  [Fintype Mode] [Fintype Side] [DecidableEq Mode] [DecidableEq A] in
/-- Every persistent side-dependent degree bound survives the exact return. -/
theorem quotient_profile_bounds {m s : ℕ} (hs : 0<s)
    (g : Mode → A → Side) (D : Mode × A → ℕ)
    (r : Side → ℕ) (Q : Mode → Side → ℕ)
    (e : (Σ c : Side, Fin (r c)) ≃ Fin m)
    (hb : ∀ t i j, g t i=g t j → D (t,i)≤D (t,j)+1)
    (hcard : ∀ t c, (block g t c).card=s*r c)
    (hsum : ∀ t c, (∑ i ∈ block g t c, D (t,i))=s*Q t c)
    (L U : Side → ℕ) (hD : ∀ t i, L (g t i)≤D (t,i) ∧ D (t,i)≤U (g t i)) :
    ∀ t i, L (quotientSide r e t i)≤quotientProfile r Q e (t,i) ∧
      quotientProfile r Q e (t,i)≤U (quotientSide r e t i) := by
  obtain ⟨f,hside,hdegree⟩ := balanced_blocks_equiv hs g D r Q e hb hcard hsum
  intro t i
  let z : Fin m × Fin s := (i,⟨0,hs⟩)
  have hd := hdegree t ((f t).symm z)
  have hg := hside t ((f t).symm z)
  simp only [Equiv.apply_symm_apply] at hd hg
  rw [hd,hg]
  exact hD t ((f t).symm z)

omit [Fintype B] [Fintype Layer] [DecidableEq B] [DecidableEq Layer]
  [Fintype Mode] [DecidableEq Mode] [DecidableEq A] in
theorem quotient_side_card {m : ℕ} (r : Side → ℕ)
    (e : (Σ c : Side, Fin (r c)) ≃ Fin m) (t : Mode) (c : Side) :
    (block (quotientSide r e) t c).card=r c := by
  have hc : ((block (quotientSide r e) t c).card : ℝ)=(r c : ℝ) :=
    (Partitions.count_equiv e.symm (fun z : Σ d : Side, Fin (r d) => z.1) c).trans
      (Partitions.count_sigma_fin r c)
  exact_mod_cast hc

omit [Fintype B] [Fintype Layer] [DecidableEq B] [DecidableEq Layer]
  [Fintype Mode] [DecidableEq Mode] [DecidableEq A] in
theorem quotient_block_sum {m : ℕ} (r : Side → ℕ) (Q : Mode → Side → ℕ)
    (e : (Σ c : Side, Fin (r c)) ≃ Fin m) (t : Mode) (c : Side)
    (hz : r c=0 → Q t c=0) :
    (∑ i ∈ block (quotientSide r e) t c, quotientProfile r Q e (t,i))=Q t c := by
  classical
  calc
    _ = ∑ i : Fin m, if (e.symm i).1=c then
        BlockQuotient.quotientDegree (r (e.symm i).1) (Q t (e.symm i).1) (e.symm i).2
        else 0 := by
          simp [block,quotientSide,quotientProfile,Finset.sum_ite]
          rfl
    _ = ∑ z : Σ d : Side, Fin (r d), if z.1=c then
        BlockQuotient.quotientDegree (r z.1) (Q t z.1) z.2 else 0 :=
      by simpa using (Equiv.sum_comp e.symm
        (fun z : Σ d : Side, Fin (r d) => if z.1=c then
          BlockQuotient.quotientDegree (r z.1) (Q t z.1) z.2 else 0))
    _ = ∑ j : Fin (r c), BlockQuotient.quotientDegree (r c) (Q t c) j := by
      rw [Fintype.sum_sigma]
      simp only [Finset.sum_ite_irrel,Finset.sum_const_zero,Finset.sum_ite_eq',
        Finset.mem_univ,ite_true]
    _ = Q t c := BlockQuotient.quotient_degree_sum (r c) (Q t c) hz

end DegreeSix.GeneralPopulation.PBReturn
