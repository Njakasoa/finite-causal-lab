# Revue Lean indépendante — `formal/degree_six` face à `main_v0_1.tex` et `supplement_v0_1.tex`

Date : 14 octobre 2026. Relecteur : sous-agent Claude Opus 5.5, sans modification des sources ni des `.olean`.

Ce rapport a été rendu sous forme de texte par le sous-agent, qui n'avait pas le droit d'écrire. La session principale l'enregistre ici. Les fichiers de vérification sont dans ce dossier : `CheckSupplementIds.*`, `AxiomsSupplementIds.*`, `KeyStatements.*`, `supplement_ids.txt`, `found.txt`, `recompile_*.out`, `leanchecker_*`.

## Résumé

- **Aucune construction dangereuse dans les 489 sources.** La recherche n'a trouvé ni `sorry`, ni `axiom`, ni `native_decide`, ni `implemented_by`/`extern`/`unsafe`/`opaque`/`csimp`, ni `skipKernelTC`/`ofReduceBool`, ni macro ou élaborateur personnalisé. Les deux seules correspondances sont des commentaires : « admit » dans `CanonicalGroupAlignment.lean:83` et « No native_decide » dans `FiniteCertificates.lean:5`.
- **Les 219 identifiants Lean cités par le supplément existent.** Chacun ne dépend que de `[propext, Classical.choice, Quot.sound]` ; aucun ne manque.
- **Le certificat G044 correspond à l'état actuel.** Les SHA-256 des 489 sources et des 489 `.olean` sont identiques à `validation_044/verification.json`.
- **Recompilation et rejeu noyau réussis.**
  - 8 modules de tête ont été recompilés sans `-o`.
  - Un test de mutation confirme que l'élaboration est réelle.
  - `leanchecker` passe sur 6 modules.
  - `leanchecker --fresh DegreeSix.GeneralCausalPreparationMinimax` passe (507 s).
- **Fidélité : les 10 résultats [A, L] de l'article sont couverts.** 8 sont FIDÈLES et 2 FIDÈLES AVEC RÉSERVE ; aucun MISMATCH.
- **Une seule affirmation [L] non adossée : `3 < E* < 4`.** Aucune borne sur `pencilEnergy θ` n'existe en Lean. Il faut la marquer [X] ou ajouter un lemme.
- **Deux réserves de portée sont présentes dans le supplément mais pas dans l'article :**
  - graine privée : le type de graine est dans un univers fixé et l'hypothèse `MeasurableSingletonClass A` est requise ;
  - dichotomie laplacienne : elle exige `c ≠ 0`, ce qui est vrai ici puisque `c = g/V > 0`.
- **Reproductibilité :** `DegreeSix.lean` n'importe que `Main`, si bien que `lake build` ne vérifie que 8 modules. 46 modules `*Audit` ne sont importés par aucun autre. Il reste deux oleans orphelins sans source (`CouplingRegularization`, `FiniteProbe`).

## 1. Commandes

Toutes depuis `formal/degree_six`, avec `PATH=$PWD/.tools/lean-4.34.1-linux/bin:$PATH LEAN_NUM_THREADS=2` et `timeout 600`.

| # | Commande | Résultat |
|---|---|---|
| 1 | `grep -rEn` des motifs dangereux sur `DegreeSix DegreeSix.lean` | voir §2 |
| 2 | Extraction des `\path{DegreeSix…}` du supplément vers `supplement_ids.txt` | 219 noms uniques |
| 3 | `lake env lean -j2 -T4000000 …/CheckSupplementIds.lean` (`#check @Nom` ×219) | exit 0, 219/219 |
| 4 | `lake env lean -j2 …/AxiomsSupplementIds.lean` (`#print axioms` ×219) | 219/219 n'utilisent que les 3 axiomes standard |
| 5 | `lake env lean -j2 -T4000000 …/KeyStatements.lean` | exit 0 ; 26/26 axiomes standard ; 5 `example` compilés |
| 6 | `lake env lean` sans `-o` sur 8 modules (liste ci-dessous) | 8/8 exit 0 |
| 7 | Mutation (`example : (1:ℕ)=2 := by decide`) sur une copie | erreur bien détectée |
| 8 | `lake env leanchecker DegreeSix.<M>` sur 6 modules | 6/6 exit 0 |
| 9 | `lake env leanchecker --fresh DegreeSix.GeneralCausalPreparationMinimax` | exit 0, 507 s |
| 10 | Hachages comparés à `validation_044/verification.json` | 489/489 sources et 489/489 oleans ; 3144 déclarations |

Les 8 modules de l'étape 6 sont RobustTerminal, D6ClassConstant, GHClassAsymptotics, PreparationMinimax, OperationalMinimax, GHClassLimit, CalendarSpectralAttainment et GHMinimizers.

## 2. Constructions dangereuses

| Motif | Résultat | Nuisible ? |
|---|---|---|
| `sorry`, `axiom` | 0 | — |
| `admit` | 1 occurrence, dans un docstring | non |
| `native_decide` | 1 occurrence, dans un commentaire | non |
| `implemented_by`, `extern`, `unsafe`, `opaque`, `csimp`, `debug.*`, `ofReduceBool`, `macro`, `elab`, `syntax`, `import Lean` | 0 | — |
| `set_option` | 978 : `autoImplicit` (488), `maxHeartbeats` (432), `maxRecDepth` (35), `maxSynthPendingDepth` (23) | non |
| `Decidable` | 183, toutes des instances ordinaires | non |

Il y a bien 489 modules (488 + racine), et aucune source n'est plus récente que son `.olean`.

## 3. Fidélité des énoncés

**Modèle commun** (`GeneralCausalModel.lean`, `CausalFiniteProbability.lean`) :
- `Distribution` : poids ≥ 0, de somme 1 ;
- `tv d e = (∑|d a − e a|)/2` ;
- `Policy T A O := (t : Fin T) → History A O t → Distribution A` : politique comportementale à mémoire parfaite ;
- `Machine` : `encode : L → Distribution S`, `transition : Fin T → S → A → Distribution (O × S)`. Seul `encode` lit l'étiquette, et l'état `Fin m` est la seule mémoire ;
- `advance` : l'action est tirée, puis la transition jointe ;
- `preparationMinimaxError = sInf_M sSup_{ρ,π} tv`, sur des ensembles non vides et bornés.

Côté tenseurs :
- `integerDomain` : masse `m*q + r`, sans contrainte de marge ;
- `relaxedDomain` : cellules réelles ≥ 0 et marges entières ;
- `norm` : multilinéaire non symétrisée, sup atteint ;
- `M > 0` est prouvé, donc `1/M^T` n'est pas une valeur par défaut de Lean.

| Résultat de l'article | Lean | Verdict |
|---|---|---|
| Stabilité α + Tβ | `preparation_tv_le` | FIDÈLE |
| Identité robuste et atteinte | `preparation_minimax_spectral_formula`, `preparation_minimax_attained`, `exists_machine_spectral_worst`, `minimax_spectral_formula` | FIDÈLE |
| Budget k ≤ m, graine mesurable, approximation rationnelle | `budget_preparation_minimax_eq_exact`, `measurable_seed_minimax_spectral_formula`, `robust_rational_budget_minimax_spectral_formula`, `exists_rational_machine_uniform_approx`, `exists_rational_machine_near_robust_optimum` | FIDÈLE AVEC RÉSERVE |
| Valeur et tous les minimiseurs (G031) | `finite_gh_relaxed_minimum_eq_scalar_sup`, `finite_gh_all_relaxed_minimizers_iff` | FIDÈLE |
| Critère d'atteinte entière | `finite_gh_integer_attainment_iff`, `finite_gh_integer_minimum_eq_iff`, `finite_gh_integer_gap_pos_iff` | FIDÈLE |
| Structure à terme et développement | `finite_gh_eventual_integer_minimizers`, `finite_gh_eventual_integer_second_order_bound`, `finite_gh_positive_root_slope_limit`, `finite_gh_positive_root_spec` | FIDÈLE |
| Énergie laplacienne | `ig_profile_energy_pseudo_inverse_dichotomy`, `ig_profile_energy_ne_top_iff_full_kernel`, `ig_pseudo_inverse_penrose` | FIDÈLE (hypothèse `c ≠ 0`) |
| Existence globale par classe (G037–G040) | `gh_global_class_asymptotics` | FIDÈLE |
| Limite variationnelle à fibre fermée | même terminal, `ghClassVariationalMinimum`, `ghClassSeedProfile`, `ghIGLimitFeasible` | FIDÈLE |
| Classe de degré six | `d6_general_class_variational_and_operational_constants`, `d6_class_constant_eq_of_limit`, `Tensor.d6_actual_minimum_degree_six_limit`, `physical_pencil_certificate`, `pencil_energy_degree` | FIDÈLE AVEC RÉSERVE (`3<E*<4` absent) |

**Détails.**

**(a) Stabilité.** `preparation_tv_le` suppose `tv encode ≤ α` et `tv transition ≤ β`, sur les lignes jointes et le même espace d'états. La conclusion est `tv(preparationLaw M π ρ, preparationLaw N π ρ) ≤ α + T·β`.

**(b) Identité robuste.**
- Hypothèses : `[Nonempty L]`, `0 < m`, `2 ≤ T`, `card L = m*q + r`, `response i a₀ = i`.
- Conclusion : `preparationMinimaxError (S := Fin m) = 1 − 1/integerMinimum^T`.
- `0 < r < m` n'est pas requis ; testé avec m=1, n=5.
- `exists_machine_spectral_worst` donne une machine commune à tous ρ et π.

**(c) Budget, graine et approximation rationnelle.**
- Le budget est l'union des `Fin k` pour k ≤ m.
- La graine est une donnée du testeur, indépendante de la machine et de la préparation ; l'erreur porte sur la TV des lois intégrées.
- `RationalMachine` : lignes rationnelles, zéros préservés et normalisation exacte.
- Réserves : le type de graine est dans `Type u` ; hypothèse `MeasurableSingletonClass A` ; pas d'atteinte rationnelle.

**(d) Relaxation.**
- `relaxedMinimum = sSup scalaire` sur `Ioi 0`.
- `(A ∈ relaxedDomain ∧ norm A = relaxedMinimum) ↔ finiteGHRowLayerProfile`.
- Les k, b, a sont ceux de l'équation (gh-data) ; les ensembles hauts sont choisis par mode ; les quatre degrés sont exacts.
- Les cas b=0, k=0 et k=T−1 sont inclus.

**(e) Critère d'atteinte entière.**
- `integerMinimum = relaxedMinimum ↔ (T*r ∣ k*a ∧ T*(m−r) ∣ (T−k)*a)`.
- Gap strictement positif ↔ critère faux.

**(f) Structure à terme et développement.**
- `∃ C ≥ 0, ∃ Q, ∀ q ≥ Q` : `0 ≤ M−λ ≤ C/q³` ; tout minimiseur entier a des marges q/q+1, un support sur les couches k, k+1 et des masses (n−b, b).
- `|M_q − (q + r/m + g²/(2V)/q)| ≤ K/q²`.
- `q(z_q − 1) → g/V`.
- `scalarVariance = T²p(1−p) − β(1−β)` est vérifié.

**(g) Énergie laplacienne.**
- Hypothèses : B ≥ 0, δ centré, c ≠ 0.
- Énoncé : `Φ = c²/(2m)·⟨δ, L†δ⟩` si δ est orthogonal au noyau, `⊤` sinon.
- Les quatre équations de Penrose sont prouvées.

**(h) et (i) Existence par classe et fibre fermée.**
- Ordre des quantificateurs : `∃ D, famille finie uniforme, ∃ P > 0, ∀ s < P, ∃ (h, δ, B, C)`.
- (h, δ) est ensemencé par un vrai tenseur naturel en q ≥ 2mT, q ≡ s, avec structure centrale et profil = δ.
- B ≥ 0 : masse m, marges 1, couches k/k+1, degrés limites conformes à l'article.
- `ghClassVariationalMinimum = Φ(B, δ) = C ≥ 0`.
- Équivalences prouvées : C=0 ⟺ critère ⟺ égalité à terme ; C>0 ⟺ ¬critère.
- Pour toute suite divergente finalement dans la classe, q³(M−λ) → C et les deux déficits → T·C. C'est une vraie limite, pas seulement le long d'une sous-suite.

**(j) Degré six.**
- Seules hypothèses : θ dans `Ioo lower upper` et racine de `thetaPoly`. Elles sont satisfiables via `physical_root_exists_unique`.
- Conclusion : une classe compatible (`∃ q₀, q₀ % P = s ∧ q₀ % 45 = 7`) a pour constante `gamma·pencilEnergy θ`, avec gamma = 2025/524288 et degré 6 ; la limite opérationnelle vaut 3C.
- `d6_class_constant_eq_of_limit` est universel en P.
- `det (pencil θ) ≠ 0` est prouvé.
- **`3 < E* < 4` est absent de Lean.**

**Exemples de non-vacuité compilés :**
1. Identité robuste sur `Fin 3` avec `R = i+a mod 3`, m=2, T=3.
2. Identité robuste avec m=1, n=5.
3. `integerMinimum 2 3 1 1 = integerMinimum 2 3 0 3`.
4. Pont D6 inconditionnel.
5. La classe `7 % P` est toujours compatible.

## 4. Affirmations [L] non adossées

1. `3 < E* < 4` : c'est une vérification exacte (Annexe A), sans contrepartie Lean. Il faut la marquer [X] dans le théorème, ou ajouter un lemme Lean.
2. Réserves de portée absentes de l'article : univers et `MeasurableSingletonClass` pour la graine ; `c ≠ 0` pour la dichotomie laplacienne.

## 5. Reproductibilité

- `defaultTargets = ["DegreeSix"]` et la racine n'importe que `Main` : `lake build` ne vérifie que 8 modules. Il faut importer les modules de tête ou utiliser `globs`.
- 46 modules `*Audit` ne sont importés par aucun autre.
- Les oleans orphelins `CouplingRegularization` et `FiniteProbe` sont à nettoyer.

## 6. Limites

- Énoncés et définitions lus ; preuves non relues (elles sont acceptées par le noyau).
- Un seul rejeu `--fresh` complet a été fait.
- Pas d'audit de nouveauté.
