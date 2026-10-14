import DegreeSix.TensorAmplitudePolynomial

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators Topology
open DegreeSix.Coupling Filter

def weightedCenteredAmplitude (y x : Potential) : Potential :=
  fun r i => x r i-(∑ j, (y r j)^3*x r j)

theorem weighted_centered_amplitude_mean (y x : Potential) (hy : y ∈ unitDomain) (r : Fin 3) :
    (∑ i, (y r i)^3*weightedCenteredAmplitude y x r i)=0 := by
  simp only [weightedCenteredAmplitude,mul_sub,Finset.sum_sub_distrib,← Finset.sum_mul,hy.2 r,one_mul,sub_self]

theorem weighted_centered_amplitude_limit {ι : Type*} {l : Filter ι}
    (y : ι → Potential) (x : Potential) (hx : centered x)
    (hy : ∀ r i, Tendsto (fun n => (y n r i)^3) l (𝓝 (1/16 : ℝ)))
    (r : Fin 3) (i : Labels) :
    Tendsto (fun n => weightedCenteredAmplitude (y n) x r i) l (𝓝 (x r i)) := by
  have hm : Tendsto (fun n => ∑ j, (y n r j)^3*x r j) l (𝓝 (0 : ℝ)) := by
    have h := tendsto_finsetSum Finset.univ (fun j _ => (hy r j).mul_const (x r j))
    simpa only [← Finset.mul_sum,hx r,mul_zero] using h
  simpa only [weightedCenteredAmplitude,sub_zero] using
    (tendsto_const_nhds.sub hm : Tendsto (fun n => x r i-(∑ j, (y n r j)^3*x r j)) l (𝓝 (x r i-0)))

theorem weighted_square_limit {ι : Type*} {l : Filter ι}
    (β w : ι → Labels → ℝ) (b x : Labels → ℝ)
    (hβ : ∀ i, Tendsto (fun n => β n i) l (𝓝 (b i)))
    (hw : ∀ i, Tendsto (fun n => w n i) l (𝓝 (x i))) :
    Tendsto (fun n => weightedSquare (β n) (w n)) l (𝓝 (weightedSquare b x)) := by
  exact tendsto_finsetSum Finset.univ (fun i _ => (hβ i).mul ((hw i).pow 2))

theorem weighted_third_limit {ι : Type*} {l : Filter ι}
    (β w : ι → Labels → ℝ) (b x : Labels → ℝ)
    (hβ : ∀ i, Tendsto (fun n => β n i) l (𝓝 (b i)))
    (hw : ∀ i, Tendsto (fun n => w n i) l (𝓝 (x i))) :
    Tendsto (fun n => weightedThird (β n) (w n)) l (𝓝 (weightedThird b x)) := by
  exact tendsto_finsetSum Finset.univ (fun i _ => (hβ i).mul ((hw i).pow 3))

theorem amplitude_pair_limit {ι : Type*} {l : Filter ι}
    (C : ι → RealTensor) (w : ι → Potential) (D : RealTensor) (x : Potential)
    (hC : ∀ e, Tendsto (fun n => C n e) l (𝓝 (D e)))
    (hw : ∀ r i, Tendsto (fun n => w n r i) l (𝓝 (x r i))) :
    Tendsto (fun n => amplitudePair (C n) (w n)) l (𝓝 (amplitudePair D x)) := by
  exact tendsto_finsetSum Finset.univ (fun e _ => (hC e).mul
    ((((hw 0 e.1).mul (hw 1 e.2.1)).add ((hw 0 e.1).mul (hw 2 e.2.2))).add
      ((hw 1 e.2.1).mul (hw 2 e.2.2))))

theorem amplitude_cubic_evaluation_limit {ι : Type*} {l : Filter ι}
    (C : ι → RealTensor) (w : ι → Potential) (D : RealTensor) (x : Potential)
    (hC : ∀ e, Tendsto (fun n => C n e) l (𝓝 (D e)))
    (hw : ∀ r i, Tendsto (fun n => w n r i) l (𝓝 (x r i))) :
    Tendsto (fun n => evaluate (C n) (w n)) l (𝓝 (evaluate D x)) := by
  exact tendsto_finsetSum Finset.univ (fun e _ => (hC e).mul
    (((hw 0 e.1).mul (hw 1 e.2.1)).mul (hw 2 e.2.2)))

theorem potential_dot_limit {ι : Type*} {l : Filter ι}
    (g w : ι → Potential) (a x : Potential)
    (hg : ∀ r i, Tendsto (fun n => g n r i) l (𝓝 (a r i)))
    (hw : ∀ r i, Tendsto (fun n => w n r i) l (𝓝 (x r i))) :
    Tendsto (fun n => dot (g n) (w n)) l (𝓝 (dot a x)) := by
  exact tendsto_finsetSum Finset.univ (fun r _ =>
    tendsto_finsetSum Finset.univ (fun i _ => (hg r i).mul (hw r i)))

end DegreeSix.Tensor
