import DegreeSix.BlockMoments

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Balancing
open scoped BigOperators

variable {C : Type*} [Fintype C] [DecidableEq C]

/-- Global PB for every rational population profile satisfying the explicit
    D6 side counts and integer degree moments. No accessibility or bounded
    population catalogue is assumed. The final certificate is canonical. -/
theorem global_population_certificate (k : ℕ) (side : C → Fin 2) (d : C → ℕ)
    (n : Populations.Population C) (H : Fin 3 → ℕ) (R : ℝ)
    (hr : Populations.RationalPopulation n) (hp : Populations.NonnegativePopulation n)
    (hn : ∀ t, (∑ c, n t c)=16)
    (hside0 : ∀ t, Populations.moment (fun c => if side c=0 then (1 : ℝ) else 0) n t=6)
    (hside1 : ∀ t, Populations.moment (fun c => if side c=1 then (1 : ℝ) else 0) n t=10)
    (hrow : ∀ t, Populations.moment (fun c => (d c : ℝ)) n t=(90*k+4 : ℕ))
    (hhigh : ∀ t, Populations.moment (fun c => if side c=1 then (d c : ℝ) else 0) n t=(H t : ℝ))
    (hHsum : (∑ t, H t)=90*k+4)
    (hdeg : ∀ c, d c≤45*k+7+(side c).val)
    (hc : Populations.Certificate (fun l c => sideTarget l (side c))
      (fun l i j h => sideAllowed l (side i) (side j) (side h))
      (fun c => (d c : ℝ)-referenceDegree k (side c)) n R) :
    Populations.Certificate Coupling.categoryTarget Coupling.categoryAllowed
      Coupling.categoryCharge (fun t c => (Coupling.population t c : ℝ)) R := by
  obtain ⟨K,m,s,hs,g,E,hmove,hKbal,hKsum,hg,hcE,hEbal,hEbnd,hM,hcom⟩ :=
    Partitions.balanced_clone_certificate side (referenceDegree k) d sideTarget sideAllowed
      (fun c => (d c : ℝ)-referenceDegree k (side c)) R
      (fun c => if side c=1 then (d c : ℝ) else 0) H n 16
      (fun _ => 0) (fun b => 45*k+7+b.val)
      side_allowed_swap01 side_allowed_swap12 side_targets_normalized
      (fun _ => rfl) (fun c => ⟨Nat.zero_le _,hdeg c⟩) hc hhigh hr hp
      (by simpa only [Nat.cast_ofNat] using hn)
  let G : Fin 3 → Fin (s*16) → Fin 2 := fun t i => side (g t i)
  have hKtotal : (∑ t, K t)=90*k+4 := hKsum.trans hHsum
  have hKh : ∀ t, Populations.moment (fun c => if side c=1 then (d c : ℝ) else 0) m t=(K t : ℝ) :=
    Populations.population_moves_moments _ hmove hhigh
  have hKr : ∀ t, Populations.moment (fun c => (d c : ℝ)) m t=(90*k+4 : ℕ) :=
    hcom _ _ hrow
  have hKl : ∀ t, Populations.moment (fun c => if side c=0 then (d c : ℝ) else 0) m t=
      (90*k+4 : ℕ)-(K t : ℝ) := by
    intro t
    have h := degree_moment_split side d m t
    rw [hKr,hKh] at h
    linarith
  have hK : ∀ t, K t=30*k+highMarks k K t := by
    intro t
    have h := balanced_high_totals k K hKtotal hKbal t
    unfold highMarks
    omega
  have hLC : ∀ t, (Partitions.fiber (G t) 0).card=s*6 := by
    intro t
    have h := cloned_side_count g side m s hg t 0
    rw [hcom _ _ hside0] at h
    change ((Partitions.fiber (G t) 0).card : ℝ)=(s : ℝ)*6 at h
    exact_mod_cast h
  have hHC : ∀ t, (Partitions.fiber (G t) 1).card=s*10 := by
    intro t
    have h := cloned_side_count g side m s hg t 1
    rw [hcom _ _ hside1] at h
    change ((Partitions.fiber (G t) 1).card : ℝ)=(s : ℝ)*10 at h
    exact_mod_cast h
  have hHS : ∀ t, (∑ i ∈ Partitions.fiber (G t) 1, E (t,i))=
      s*(30*k+highMarks k K t) := by
    intro t
    have h := hM (fun r => if r=(t,1) then (1 : ℝ) else 0)
    change (∑ r, (E r : ℝ)*(if (r.1,G r.1 r.2)=(t,1) then (1 : ℝ) else 0))=
      (s : ℝ)*∑ r, ∑ c, m r c*(d c : ℝ)*(if (r,side c)=(t,1) then (1 : ℝ) else 0) at h
    rw [block_moment_indicator G (fun r => (E r : ℝ)) t 1,
      population_side_moment side d m t 1,hKh,hK] at h
    exact_mod_cast h
  have hLS : ∀ t, (∑ i ∈ Partitions.fiber (G t) 0, E (t,i))=
      s*(60*k+(4-highMarks k K t)) := by
    intro t
    have h := hM (fun r => if r=(t,0) then (1 : ℝ) else 0)
    change (∑ r, (E r : ℝ)*(if (r.1,G r.1 r.2)=(t,0) then (1 : ℝ) else 0))=
      (s : ℝ)*∑ r, ∑ c, m r c*(d c : ℝ)*(if (r,side c)=(t,0) then (1 : ℝ) else 0) at h
    rw [block_moment_indicator G (fun r => (E r : ℝ)) t 0,
      population_side_moment side d m t 0,hKl] at h
    have hj4 : highMarks k K t≤4 := by
      have h := high_marks_bounds k K hKtotal hKbal t
      omega
    have he : (s : ℝ)*((90*k+4 : ℕ)-(K t : ℝ))=
        ((s*(60*k+(4-highMarks k K t)) : ℕ) : ℝ) := by
      rw [hK]
      simp only [Nat.cast_mul,Nat.cast_add,Nat.cast_sub hj4,Nat.cast_ofNat]
      ring
    rw [he] at h
    exact_mod_cast h
  exact canonical_quotient_certificate k s G E K R hs hKtotal hKbal hLC hHC hLS hHS hEbal hcE

theorem global_population_lower_bound {θ : ℝ} (hθ : θ ∈ Set.Ioo lower upper)
    (hf : thetaPoly.aeval θ=0) (k : ℕ) (side : C → Fin 2) (d : C → ℕ)
    (n : Populations.Population C) (H : Fin 3 → ℕ) (R : ℝ)
    (hr : Populations.RationalPopulation n) (hp : Populations.NonnegativePopulation n)
    (hn : ∀ t, (∑ c, n t c)=16)
    (hside0 : ∀ t, Populations.moment (fun c => if side c=0 then (1 : ℝ) else 0) n t=6)
    (hside1 : ∀ t, Populations.moment (fun c => if side c=1 then (1 : ℝ) else 0) n t=10)
    (hrow : ∀ t, Populations.moment (fun c => (d c : ℝ)) n t=(90*k+4 : ℕ))
    (hhigh : ∀ t, Populations.moment (fun c => if side c=1 then (d c : ℝ) else 0) n t=(H t : ℝ))
    (hHsum : (∑ t, H t)=90*k+4) (hdeg : ∀ c, d c≤45*k+7+(side c).val)
    (hc : Populations.Certificate (fun l c => sideTarget l (side c))
      (fun l i j h => sideAllowed l (side i) (side j) (side h))
      (fun c => (d c : ℝ)-referenceDegree k (side c)) n R) : pencilEnergy θ≤R := by
  exact canonical_certificate_lower_bound hθ hf
    (global_population_certificate k side d n H R hr hp hn hside0 hside1 hrow hhigh hHsum hdeg hc)

end DegreeSix.Balancing
