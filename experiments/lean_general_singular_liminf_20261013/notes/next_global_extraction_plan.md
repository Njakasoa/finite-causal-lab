# Plan Lean : extraire les données GH d'une suite de vrais minimiseurs

Plan du prochain lot FCL-075, rédigé avant toute nouvelle preuve. Aucun énoncé ci-dessous n'est déclaré compilé. Le lot G036 existant reste inchangé.

## Entrée et témoins déjà acquis

Fixer `m T r`, avec `2 ≤ m`, `2 ≤ T`, `0 < r < m`, une suite `q : ℕ → ℕ` telle que `Tendsto q atTop atTop`, et une suite `A : ℕ → IntegerTensor m T` telle que, éventuellement, `A n ∈ integerDomain m T (q n) r` et `norm (integerToReal (A n)) = integerMinimum m T (q n) r`. Ces deux dernières conditions caractérisent la suite de **vrais** minimiseurs ; elles ne supposent pas son existence. Si le théorème doit construire une telle suite, utiliser `integer_minimum_attained (show 0 < m by omega)` à chaque `q n`, puis `Classical.axiomOfChoice`. La non-vacuité du domaine provient déjà du tenseur concentré d'une cellule dans `GeneralTensorGHIntegerDomain`, pas d'un candidat de proximité postulé.

`finite_gh_eventual_integer_upper` ou le terminal `finite_gh_eventual_integer_minimizers` donnent réellement `C≥0`, `Q`, et pour `q≥Q` :

```
0 ≤ integerMinimum m T q r - relaxedMinimum m T q r
integerMinimum m T q r - relaxedMinimum m T q r ≤ C / (q : ℝ)^3.
```

`finite_gh_eventual_integer_minimizer_layer_profiles` donne en plus `D≥0`, la finitude de `centeredLayerProfileFamily m T r D`, et, pour chaque minimiseur assez grand, un `high` de cardinal `r` **dans chaque mode**, les marges `q/q+1`, le support `finiteGHK/finiteGHK+1`, les masses GH exactes et l'appartenance du tableau `centeredLayerDeviation` à cette famille. Ses marges sont exprimées sur `integerToReal A`; convertir en `naturalMargin` par `integer_to_real_margin` et `exact_mod_cast` comme dans `GeneralTensorEventualMinimizers`. Les degrés GH de G034 coïncident exactement avec le tableau du réseau par `finite_gh_lower_degree_eq_lattice_degree`; aucune approximation supplémentaire de `δ` n'est requise.

## API proposées

Créer dans un lot **nouveau** un module `GeneralTensorGHMinimizerExtraction.lean` avec des lemmes auxiliaires distincts. La forme suivante est un contrat visé ; les noms et parenthèses Lean seront fixés à la compilation :

```lean
def ghMinimizerStructure (m T r q : ℕ) (A : IntegerTensor m T)
    (high : Fin T → Fin m → Bool) : Prop :=
  (∀ t, highSize (high t) = r) ∧
  (∀ t i, naturalMargin A t i =
    if high t i = true then q + 1 else q) ∧
  (∀ e, rowHighCount high e ≠ finiteGHK m T r q →
    rowHighCount high e ≠ finiteGHK m T r q + 1 → A e = 0)

theorem gh_minimizer_cell_ratio_bounds ...
    (hq : 1 ≤ q) (hA : A ∈ integerDomain m T q r) (e : Cell m T) :
    0 ≤ (A e : ℝ) / (q : ℝ) ∧
      (A e : ℝ) / (q : ℝ) ≤ (2 * m : ℝ)

theorem gh_minimizer_scaled_gap_bounds ...
    (hq : Q ≤ q) :
    0 ≤ (q : ℝ)^3 *
      (integerMinimum m T q r - relaxedMinimum m T q r) ∧
    (q : ℝ)^3 *
      (integerMinimum m T q r - relaxedMinimum m T q r) ≤ C
```

La borne cellule vient de `integer_entry_le hA e : A e ≤ m*q+r`, puis `r<m≤m*q` pour `q≥1`. Elle ne requiert ni support central ni marges équilibrées. La borne de l'écart utilise `q>0`, `mul_le_mul_of_nonneg_left` et `field_simp`; l'égalité avec l'écart de `norm A` utilise seulement l'hypothèse de minimum.

Terminal proposé, avec `high` fixé le long de la suite mais libre de varier **d'un mode à l'autre** :

```lean
theorem gh_integer_minimizer_joint_cluster
    {m T r : ℕ} (hm : 2 ≤ m) (hT : 2 ≤ T)
    (hr : 0 < r) (hrm : r < m)
    (q : ℕ → ℕ) (hq : Tendsto q atTop atTop)
    (A : ℕ → IntegerTensor m T)
    (hA : ∀ᶠ n in atTop, A n ∈ integerDomain m T (q n) r)
    (hmin : ∀ᶠ n in atTop,
      norm (integerToReal (A n)) = integerMinimum m T (q n) r) :
    ∃ (C D : ℝ) (high : Fin T → Fin m → Bool)
      (δ : Potential m T) (B : RealTensor m T) (L : ℝ)
      (φ : ℕ → ℕ),
      0 ≤ C ∧ 0 ≤ D ∧ StrictMono φ ∧
      δ ∈ centeredLayerProfileFamily m T r D ∧
      (∀ᶠ n in atTop,
        A (φ n) ∈ integerDomain m T (q (φ n)) r ∧
        ghMinimizerStructure m T r (q (φ n)) (A (φ n)) high ∧
        (fun t i => centeredLayerDeviation r (q (φ n))
          (A (φ n)) high t i) = δ) ∧
      (∀ e, Tendsto (fun n =>
        (A (φ n) e : ℝ) / (q (φ n) : ℝ)) atTop (𝓝 (B e))) ∧
      Tendsto (fun n => (q (φ n) : ℝ)^3 *
        (norm (integerToReal (A (φ n))) -
          relaxedMinimum m T (q (φ n)) r)) atTop (𝓝 L) ∧
      0 ≤ L ∧ L ≤ C
```

L'ajout de `∀ t, highSize (high t)=r` dans `ghMinimizerStructure` fournit directement `hh` au raccord G036. Préférer placer les masses GH exactes en champ auxiliaire si la certification du centrage de `δ` utilise `gh_limit_profile_centered_of_structure`; ce dernier retrouve les masses depuis la structure et le domaine, donc elles ne sont pas nécessaires au terminal minimal.

Le corollaire `gh_integer_minimizer_cluster_energy_bound` composera `gh_singular_ig_finite_cluster_bound` avec ce terminal et conclura l'existence d'un couple limite `(B,δ)` et d'un cluster fini `L∈[0,C]` tels que `igProfileEnergyGeneral B δ (scalarRootSlope m T r) ≤ (L:EReal)`. Sur la même sous-suite, appliquer `gh_limit_tensor_nonneg`, `gh_limit_tensor_unit_margins`, `gh_limit_tensor_central_support`, `gh_limit_tensor_lower_degrees`, `gh_limit_profile_centered_of_structure` et `gh_limit_tensor_mass` : `B` satisfait alors les contraintes IG fermées, y compris support et degrés de couche. Aucun `B_e>0` ni aucune connexité n'est supposé. Ce corollaire ne prétend pas que tout cluster est identique ni que l'écart a une limite entière.

## Extraction mathlib, dans cet ordre

1. Former `H := Fin T → Fin m → Bool`, un type fini, et `F := centeredLayerProfileFamily m T r D`, fini par G034. Le produit `((Set.univ : Set H) ×ˢ F)` est fini via `Set.Finite.prod`. Pour chaque indice suffisamment grand, G034 fournit un couple `(high,δ)` dans ce produit et la structure exacte. Passer de `∀ᶠ n, ∃ pair∈P, ...` à `∃ pair∈P, ∃ᶠ n, ...` par `Set.Finite.frequently_exists` (ou `Filter.frequently_exists_finite`), puis à `φ₀ : ℕ→ℕ`, `StrictMono φ₀`, satisfaisant la structure et le même `δ` pour tout indice extrait via `Filter.extraction_of_frequently_atTop`. Cette méthode n'exige pas de choisir une orientation arbitraire aux petits `q`.
2. `hq.comp hφ₀.tendsto_atTop` préserve `q→∞`; les hypothèses éventuelles de domaine et de minimum se transportent aussi. Poser sur cette première sous-suite `f n := ((fun e => (A (φ₀ n) e : ℝ)/(q (φ₀ n) : ℝ)), scaledGap (q (φ₀ n)))`. Les bornes précédentes donnent éventuellement `f n ∈ S ×ˢ Icc 0 C`, avec `S := Set.Icc (fun _ => 0) (fun _ => (2*m:ℝ))` dans le produit fini `RealTensor m T`. `IsCompact.prod isCompact_Icc isCompact_Icc` et `IsCompact.tendsto_subseq' hf.frequently` livrent un `B`, un `L∈[0,C]` et `φ₁ : ℕ→ℕ` strictement croissant. C'est le patron déjà compilé dans `DegreeSix.Tensor.integer_layers_gap_compact_subsequence` (`CentralLayerCompactness.lean`). Projeter la convergence avec les applications continues `fun z => z.1 e` et `Prod.snd` (`fun_prop`, `continuous_snd`).
3. Poser `φ := φ₀ ∘ φ₁`. `StrictMono.comp` et `hφ.tendsto_atTop` garantissent une vraie sous-suite divergente. La structure et l'égalité du profil fixes survivent exactement ; la limite du tableau de profils est la limite d'une suite éventuellement constante. La convergence cellule par cellule est la projection de la convergence du produit. Le cluster `L` est réel car l'intervalle compact est dans `ℝ`, et son existence n'est pas une hypothèse ajoutée.

## Classes de congruence et équivalence des profils

Pour une classe prescrite, utiliser `q n := igRecoveryIndex q₀ P n` avec `0<P`; `ig_recovery_index_tendsto` et `ig_recovery_index_mod` sont déjà compilés. Choisir les minimiseurs par `integer_minimum_attained` à chaque `q n`, puis appliquer l'extraction. Le fait `q (φ n) % P = q₀ % P` survit automatiquement à toute sous-suite. Une variante du terminal avec `hmod : ∀ᶠ n, q n % P = s` conserve cette hypothèse dans la conclusion ; si la classe n'est pas prescrite, extraire d'abord une valeur fixe de `q n % P` par finitude de `Fin P` pour `P>0`.

La famille G034 de profils réels finis est **indépendante de `q`**, mais elle n'est pas l'ensemble exact des profils réalisables d'une classe. Pour relier son `δ` au réseau congruent, garder l'identité déjà compilée `δ = (centeredLayerNumerator : ℝ)/centeredLayerScale`, avec `L₀ := T*r*(m-r)>0`. Après stabilisation de `finiteGHK=k`, `finiteGHA` est affine entière en `q`. La congruence de `centeredLayerNumerator` modulo `L₀` est donc déterminée par `high` et `q mod L₀`; prendre une période multiple de `L₀`, ou raffiner la classe par `q mod L₀`, fixe le coset nécessaire du profil. Prouver cette congruence par une nouvelle identité entière, sans confondre **condition nécessaire de réseau** et réalisation d'un tenseur CP. Si l'on souhaite comparer des orientations différentes sous permutations des labels, formaliser séparément le transport de `A`, de `high`, de `δ`, de `B` et de la norme ; l'extraction de couple `(high,δ)` évite toute identification non prouvée pour le liminf.

Pour `T=2,m=2r`, `finite_gh_matrix_integer_minimum_eq` donne l'écart exactement nul pour tout `q≥1`, et `finite_gh_matrix_all_integer_minimizers_exact_profile` donne le profil GH exact, donc `δ=0` pour l'orientation témoin. On peut garder le terminal compact uniforme avec `C=0`, puis ajouter un corollaire qui utilise ces égalités ; ne pas imposer `layerRemainder>0`. Pour `T=2` avec reste nul, `two_mode_zero_remainder_integer_minimum_eq` réduit arithmétiquement à `m=2r`. Le support `k/k+1` peut comporter une couche de masse nulle : ne jamais exiger les deux couches non vides.

Le jalon suivant établira seulement l'existence de sous-suites et leur borne inférieure IG. Un liminf global demanderait ensuite un argument de contradiction/extraction à partir de **toute** sous-suite suspecte, puis une optimisation sur les couples limites admissibles. La borne supérieure sur toutes les classes et l'égalité aux frontières singulières exigent les réalisations/régularisations séparées de FCL-075 ; aucune de ces étapes n'est déduite par le présent plan.
