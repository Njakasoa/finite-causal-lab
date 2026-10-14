import DegreeSix.CausalIncidenceCompletion

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Causal
open scoped BigOperators Topology Classical
open Filter
variable {L : Type*} [Fintype L]

abbrev EmissionArray (L : Type*) := Fin 3 → D6State → L → ℝ

def emissionArrayDomain : Set (EmissionArray L) :=
  {w | (∀ r s i, 0 ≤ w r s i) ∧ ∀ r s, (∑ i, w r s i)=1}

def emissionsOfArray (w : EmissionArray L) (hw : w∈emissionArrayDomain) :
    CalendarEmissions L D6State := fun r s => ⟨w r s,hw.1 r s,hw.2 r s⟩

def arrayOfEmissions (b : CalendarEmissions L D6State) : EmissionArray L :=
  fun r s i => b r s i

theorem array_of_emissions_mem (b : CalendarEmissions L D6State) :
    arrayOfEmissions b∈emissionArrayDomain :=
  ⟨fun r s i => (b r s).nonnegative i,fun r s => (b r s).normalized⟩

theorem emission_array_domain_closed : IsClosed (emissionArrayDomain (L := L)) := by
  unfold emissionArrayDomain
  simp only [Set.ofPred_and,Set.ofPred_forall]
  refine (isClosed_iInter (fun r => isClosed_iInter (fun s => isClosed_iInter (fun i =>
    isClosed_le continuous_const (by fun_prop))))).inter ?_
  exact isClosed_iInter (fun r => isClosed_iInter (fun s =>
    isClosed_eq (by fun_prop) continuous_const))

theorem emission_array_domain_compact : IsCompact (emissionArrayDomain (L := L)) := by
  apply (isCompact_Icc (a := (0 : EmissionArray L)) (b := fun _ _ _ => 1)).of_isClosed_subset
    emission_array_domain_closed
  intro w hw
  refine ⟨hw.1,?_⟩
  intro r s i
  exact distribution_weight_le_one (emissionsOfArray w hw r s) i

/-- All row laws converge along one common subsequence. This includes
    empty calendar blocks and zero probabilities, without dividing by mass. -/
theorem calendar_emissions_compact_subsequence (b : ℕ → CalendarEmissions L D6State) :
    ∃ c : CalendarEmissions L D6State, ∃ φ : ℕ → ℕ, StrictMono φ ∧
      ∀ r s i, Tendsto (fun n => b (φ n) r s i) atTop (𝓝 (c r s i)) := by
  have hf : ∀ᶠ n in atTop, arrayOfEmissions (b n)∈emissionArrayDomain :=
    Eventually.of_forall (fun n => array_of_emissions_mem (b n))
  obtain ⟨w,hw,φ,hφ,hlim⟩ := emission_array_domain_compact.tendsto_subseq' hf.frequently
  refine ⟨emissionsOfArray w hw,φ,hφ,?_⟩
  intro r s i
  have he : Continuous (fun v : EmissionArray L => v r s i) := by fun_prop
  exact he.continuousAt.tendsto.comp hlim

theorem calendar_supported_limit (f : Calendar L D6State)
    (b : ℕ → CalendarEmissions L D6State) (c : CalendarEmissions L D6State)
    (hb : ∀ n, CalendarSupported f (b n))
    (hc : ∀ r s i, Tendsto (fun n => b n r s i) atTop (𝓝 (c r s i))) :
    CalendarSupported f c := by
  intro r s h i hi
  have hz : Tendsto (fun n => b n r s i) atTop (𝓝 (0 : ℝ)) := by
    have he : (fun n => b n r s i)=fun _ => 0 := funext (fun n => hb n r s h i hi)
    rw [he]
    exact tendsto_const_nhds
  exact tendsto_nhds_unique (hc r s i) hz

end DegreeSix.Causal
