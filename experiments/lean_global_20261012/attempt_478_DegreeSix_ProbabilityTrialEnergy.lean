import DegreeSix.ProbabilityTrialLimit
import DegreeSix.AsymptoticBridge

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000
set_option maxSynthPendingDepth 7
set_option maxRecDepth 10000

namespace DegreeSix.Tensor
open scoped BigOperators Topology
open DegreeSix.Coupling Filter

theorem reference_trial_energy_limit {ι : Type*} {l : Filter ι}
    (q : ι → ℕ) (hq : Tendsto q l atTop) (B : ι → Weights) (C : Weights) (δ : Potential)
    (hn : ∀ᶠ n in l, ∀ a i j k, 0≤B n a i j k)
    (hs : ∀ᶠ n in l, ∀ a i j k, ¬allowed a i j k → B n a i j k=0)
    (hm : ∀ᶠ n in l, ∀ r i, Coupling.margin (B n) 0 r i+Coupling.margin (B n) 1 r i=
      (q n : ℝ)+highIndicator r i)
    (hδ : ∀ r i, Tendsto (fun n => Coupling.margin (B n) 0 r i-relaxedDegree (q n) r i)
      l (𝓝 (δ r i)))
    (hcell : ∀ e, Tendsto (fun n => mergedTensor (B n) e/(q n : ℝ)) l (𝓝 (mergedTensor C e)))
    (u : Potential) (hu : centered u) :
    Tendsto (fun n => (q n : ℝ)^3*(probabilityObjective (mergedTensor (B n))
      (referenceTrial (q n) ((-(135/2048 : ℝ))•u))-
      probabilityObjective (mergedTensor (B n)) (referenceProbability (q n))))
      l (𝓝 (gamma*objective C δ u)) := by
  have hv := reference_trial_value_limit q hq B C δ hn hs hm hδ hcell
    ((-(135/2048 : ℝ))•u) (centered_smul _ hu)
  have he : -(15/128 : ℝ)*dot δ ((-(135/2048 : ℝ))•u)-
      (8/9 : ℝ)*quadratic C ((-(135/2048 : ℝ))•u)=gamma*objective C δ u := by
    convert limiting_polynomial C δ u using 1 <;> norm_num [scalarSlope]
  rwa [he] at hv

end DegreeSix.Tensor
