import DegreeSix.ProfileRegularization
import Mathlib.Data.Rat.Cast.Order

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Coupling
open scoped BigOperators

/-- Every labeled layer cell is the cast of a rational number. -/
def RationalWeights (B : Weights) : Prop :=
  ∀ l i j k, ∃ x : ℚ, (x : ℝ)=B l i j k

def rationalTau (t : ℚ) : ℚ :=
  (585639660-12688844*t-8907120*t^2+2484000*t^3-864000*t^4) /
    (1772497160+274603700*t-81816000*t^2-6300000*t^3)

def rationalOrbitMass (t s : ℚ) : Fin 14 → ℚ :=
  ![34/45+(2/3)*t, 2/15-(2/3)*t, 4/9-(2/3)*t, (2/3)*t,
    4/45+(2/3)*t, 2/45-(2/3)*t, 8/15, 14/15+(14/3)*s,
    28/15, 14/3, 28/15-(14/3)*s, 28/9-(14/3)*s, 14/9, (14/3)*s]

def rationalNormalizer : Fin 14 → ℚ :=
  ![216,24,108,12,18,36,144,432,108,432,48,324,162,72]

def rationalCandidate (t : ℚ) (l : Fin 2) (i j k : Labels) : ℚ :=
  match orbitIndex l (category 0 i) (category 1 j) (category 2 k) with
  | none => 0
  | some o => rationalOrbitMass t (rationalTau t) o / rationalNormalizer o

theorem rational_tau_cast (t : ℚ) : (rationalTau t : ℝ)=tau (t : ℝ) := by
  unfold rationalTau tau tauNumerator tauDenominator
  push_cast
  congr 1 <;> ring

theorem rational_orbit_mass_cast (t s : ℚ) (o : Fin 14) :
    (rationalOrbitMass t s o : ℝ)=orbitMass (t : ℝ) (s : ℝ) o := by
  fin_cases o <;> norm_num [rationalOrbitMass,orbitMass] <;> ring

theorem rational_normalizer_cast (o : Fin 14) :
    (rationalNormalizer o : ℝ)=normalizer o := by
  fin_cases o <;> norm_num [rationalNormalizer,normalizer]

theorem rational_candidate_cast (t : ℚ) (l : Fin 2) (i j k : Labels) :
    (rationalCandidate t l i j k : ℝ)=candidate (t : ℝ) l i j k := by
  unfold rationalCandidate candidate density
  cases orbitIndex l (category 0 i) (category 1 j) (category 2 k) with
  | none => simp
  | some o => simp only [Rat.cast_div,rational_orbit_mass_cast,
      rational_normalizer_cast,rational_tau_cast]

theorem candidate_rational (t : ℚ) : RationalWeights (candidate (t : ℝ)) :=
  fun l i j k => ⟨rationalCandidate t l i j k,rational_candidate_cast t l i j k⟩

theorem uniform_rational : RationalWeights uniformCoupling := by
  intro l i j k
  unfold uniformCoupling liftWeights uniformCategory
  split
  · split
    · exact ⟨1/540,by norm_num⟩
    · exact ⟨7/900,by norm_num⟩
  · exact ⟨0,by norm_num⟩

theorem rational_weights_mix (a : ℚ) {B C : Weights}
    (hB : RationalWeights B) (hC : RationalWeights C) :
    RationalWeights (mixWeights (a : ℝ) B C) := by
  intro l i j k
  obtain ⟨x,hx⟩ := hB l i j k
  obtain ⟨y,hy⟩ := hC l i j k
  refine ⟨(1-a)*x+a*y,?_⟩
  push_cast
  rw [hx,hy]
  rfl

theorem regularized_candidate_rational (t a : ℚ) :
    RationalWeights (mixWeights (a : ℝ) (candidate (t : ℝ)) uniformCoupling) :=
  rational_weights_mix a (candidate_rational t) uniform_rational

end DegreeSix.Coupling
