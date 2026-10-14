import DegreeSix.GeneralTensorGHAmplitudeLocalization
import DegreeSix.GeneralTensorMaximizerAmplitudeBounds

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators Topology
open Filter

/-- A power-coordinate localization bound gives bounded exact inverse
amplitude coordinates; no convergence of maximizing vectors is supplied. -/
theorem inverse_amplitude_bound_of_q4_displacement {m T : ℕ}
    (hT : 0 < T) (q : ℕ) (hq : 0 < q) (x y : Potential m T)
    (hx : x ∈ unitDomain m T) (hyunit : y ∈ unitDomain m T)
    (hy : ∀ t i, 0 < y t i) (b K : ℝ) (hb : 0 < b) (hK : 0 ≤ K)
    (hfloor : ∀ t i, b ≤ (y t i)^T)
    (hloc : (q : ℝ)^4 * squaredDisplacement x y ≤ K)
    (hsmall : 2*((K+1)/b) ≤ (q : ℝ)^2) :
    ∀ t i, |inverseAmplitudePotential q x y t i| ≤ 4*((K+1)/b) := by
  have hcoord (t : Fin T) (i : Fin m) :
      (q : ℝ)^2 * |(x t i)^T-(y t i)^T| ≤ K+1 := by
    have hterm : ((x t i)^T-(y t i)^T)^2 ≤ squaredDisplacement x y := by
      unfold squaredDisplacement powerDisplacement
      calc
        _ ≤ ∑ j, ((x t j)^T-(y t j)^T)^2 :=
          Finset.single_le_sum (fun j _ => sq_nonneg _) (Finset.mem_univ i)
        _ ≤ ∑ s, ∑ j, ((x s j)^T-(y s j)^T)^2 :=
          Finset.single_le_sum (s := Finset.univ)
            (f := fun s : Fin T => ∑ j : Fin m, ((x s j)^T-(y s j)^T)^2)
            (fun s _ => Finset.sum_nonneg
            (fun j _ => sq_nonneg _)) (Finset.mem_univ t)
    have hmul := mul_le_mul_of_nonneg_left hterm
      (pow_nonneg (Nat.cast_nonneg q : (0 : ℝ) ≤ (q : ℝ)) 4)
    have hsq : ((q : ℝ)^2 * |(x t i)^T-(y t i)^T|)^2 ≤ K := by
      rw [mul_pow, sq_abs]
      nlinarith [hmul, hloc]
    nlinarith [sq_nonneg ((q : ℝ)^2 * |(x t i)^T-(y t i)^T|-1)]
  have hratio : ∀ t i, (q : ℝ)^2 * |x t i/y t i-1| ≤ (K+1)/b := by
    intro t i
    exact amplitude_ratio_scaled_bound hT (x t i) (y t i) (q : ℝ) b (K+1)
      (hx.1 t i) (hy t i) hb (hfloor t i) (hcoord t i)
  exact (inverse_amplitude_bound_of_scaled_ratio q hq x y hyunit
    ((K+1)/b) (by positivity) hsmall hratio).2

/-- A fixed positive limiting dominant support and a bounded recovery
offset produce a uniform bound for the inverse coordinates of EVERY true
maximizer. All row orientations are independent. -/
theorem gh_inverse_amplitude_eventually_bounded {m T r : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (hregular : T = 2 →
      0 < DegreeSix.GeneralPopulation.IG.layerRemainder m T r)
    (high : Fin T → Fin m → Bool) (hh : ∀ t, highSize (high t) = r)
    (q : ℕ → ℕ) (hq : Tendsto q atTop atTop)
    (A : ℕ → IntegerTensor m T) (B : RealTensor m T)
    (D b K : ℝ) (hD : 0 ≤ D) (hb : 0 < b) (hK : 0 ≤ K)
    (hB : ∀ e ∈ rowDominantLayerCells high r, b ≤ B e)
    (hdata : ∀ᶠ n in atTop,
      A n ∈ integerDomain m T (q n) r ∧
      (∀ t i, naturalMargin (A n) t i = if high t i = true then q n+1 else q n) ∧
      (∀ e, rowHighCount high e ≠ finiteGHK m T r (q n) →
        rowHighCount high e ≠ finiteGHK m T r (q n)+1 → A n e=0) ∧
      (∀ t i, |centeredLayerDeviation r (q n) (A n) high t i| ≤ D) ∧
      (∀ e, |integerToReal (A n) e-(q n : ℝ)*B e| ≤ K)) :
    ∃ W : ℝ, 0 ≤ W ∧ ∀ᶠ n in atTop,
      ∀ x : Potential m T, x ∈ unitDomain m T →
        evaluate (integerToReal (A n)) x = norm (integerToReal (A n)) →
        ∀ t i, |inverseAmplitudePotential (q n) x
          (ghAmplitudePotential hm hT hr hrm high (q n)) t i| ≤ W := by
  let L : ℝ := ((T*m : ℕ) : ℝ) * ((2 : ℝ)^T*D)^2 /
    (layerGraphGamma m T (b/2))^2
  let f : ℝ := 1/(2*(m : ℝ))
  let C : ℝ := (L+1)/f
  have hL : 0 ≤ L := by dsimp [L]; positivity
  have hf : 0 < f := by dsimp [f]; positivity
  have hC : 0 ≤ C := by dsimp [C]; positivity
  have hfloor : ∀ᶠ n in atTop, ∀ t i,
      f ≤ (ghAmplitudePotential hm hT hr hrm high (q n) t i)^T := by
    apply eventually_all.mpr
    intro t
    apply eventually_all.mpr
    intro i
    have hm0 : (0 : ℝ) < (m : ℝ) := by exact_mod_cast (show 0 < m by omega)
    have hfsmall : f < 1/(m : ℝ) := by
      dsimp [f]
      apply (div_lt_div_iff₀ (by positivity : 0 < 2*(m : ℝ)) hm0).2
      linarith
    exact (gh_amplitude_coordinate_power_limit hm hT hr hrm high hh q hq t i).eventually
      (le_mem_nhds hfsmall)
  have hlarge : ∀ᶠ n in atTop, 1 ≤ q n ∧
      2*K ≤ (q n : ℝ)*b ∧ 2*C ≤ (q n : ℝ)^2 := by
    let N : ℕ := max (⌈2*K/b⌉₊+1) (⌈2*C⌉₊+1)
    filter_upwards [hq.eventually (eventually_ge_atTop N)] with n hn
    have hnat : 1 ≤ q n := by dsimp [N] at hn; omega
    have hqn : (1 : ℝ) ≤ (q n : ℝ) := by exact_mod_cast hnat
    have h1 : ⌈2*K/b⌉₊ ≤ q n := by dsimp [N] at hn; omega
    have h2 : ⌈2*C⌉₊ ≤ q n := by dsimp [N] at hn; omega
    have h1r : (⌈2*K/b⌉₊ : ℝ) ≤ (q n : ℝ) := by exact_mod_cast h1
    have h2r : (⌈2*C⌉₊ : ℝ) ≤ (q n : ℝ) := by exact_mod_cast h2
    have hqb : 2*K/b ≤ (q n : ℝ) := (Nat.le_ceil _).trans h1r
    have hqc : 2*C ≤ (q n : ℝ) := (Nat.le_ceil _).trans h2r
    refine ⟨hnat, (div_le_iff₀ hb).mp hqb, ?_⟩
    nlinarith
  refine ⟨4*C, by positivity, ?_⟩
  filter_upwards [hdata, hfloor, hlarge] with n hn hfn hln
  intro x hx hmax
  let y := ghAmplitudePotential hm hT hr hrm high (q n)
  have hz : 0 < ghAmplitudeRoot hm hT hr hrm (q n) := by
    have hs := (finite_gh_positive_root_spec hm hT hr hrm hln.1).1
    change 1 < ghAmplitudeRoot hm hT hr hrm (q n) at hs
    linarith
  have hy : ∀ t i, 0 < y t i := row_scalar_potential_pos
    (by omega : 0 < m) high hz
  have hyunit : y ∈ unitDomain m T := row_scalar_mem
    (by omega : 0 < m) (by omega : 0 < T) high hz
  have hloc : (q n : ℝ)^4*squaredDisplacement x y ≤ L :=
    gh_row_maximizer_q4_of_positive_limit hm hT hr hrm hregular hln.1
      (A n) hn.1 high hh hn.2.1 hn.2.2.1 D hD hn.2.2.2.1
      B b K hb hK hB hn.2.2.2.2 hln.2.1 x hx hmax
  exact inverse_amplitude_bound_of_q4_displacement
    (by omega : 0 < T) (q n) (by omega) x y hx hyunit hy
    f L hf hL hfn hloc hln.2.2

end DegreeSix.GeneralTensor
