# Portée du raccord arithmétique NP53.1 — 13 octobre 2026

## Résultat formalisé et compilé

Les nouveaux modules `DegreeSix.ArithmeticLinearDescent` et
`DegreeSix.ArithmeticOptimalField` compilent sans diagnostic. Le premier
prouve `linear_system_descends` : pour une matrice finie à coefficients dans
un corps `K` et un second membre dans `K`, une solution dans une extension
`L` donne une solution dans `K`. La matrice peut être rectangulaire ou
singulière. La preuve construit une rétraction `K`-linéaire de l'inclusion
`K → L`; elle ne suppose ni inverse ni déterminant non nul.

Le second module applique cette idée aux 48 coordonnées du potentiel réel
des trois modes D6 et à leur sous-espace centré. Pour tout couplage
`B : Coupling.Weights` satisfaisant `Coupling.Feasible B`, et toute charge
centrée `δ`, `finite_energy_has_stationary_potential` déduit de
`Coupling.energy B δ ≠ ⊤` un potentiel réel centré `p` tel que
`Coupling.laplace B p = δ`. Ce pas utilise le théorème générique compilé
`bounded_quadratic_compatible` du nouveau module distinct
`ArithmeticFiniteEnergy`, après identification exacte de sa forme quadratique
avec `Coupling.objective`. Aucun rang, noyau trivial, pseudoinverse ou
positivité stricte des cellules n'est exigé. Le module prouve aussi directement
`stationary_potential_descends` par la rétraction linéaire appliquée à
chaque coordonnée, en conservant le centrage et l'équation de Laplace.

Pour un corps intermédiaire `K` contenant les cellules de `B`, une charge
centrée rationnelle coordonnée par coordonnée et l'égalité exacte
`Coupling.energy B δ = (pencilEnergy θ : EReal)`, le théorème
`pencil_energy_mem_field_of_finite_optimal` conclut `pencilEnergy θ ∈ K`.
L'appartenance de l'énergie, auparavant prémisse de
`ArithmeticFieldObstruction`, est donc maintenant déduite des cellules,
de la rationalité de la charge et de la finitude donnée par l'égalité
optimale. La preuve reste valable si le Laplacien est singulier et si le
couplage n'est pas invariant.

`spatialCell B i j k = B 0 i j k + B 1 i j k` et `spatialCellField B`
est le corps engendré par ces 4096 cellules spatiales. Le support de
`Coupling.Feasible` implique
`coupling_cell_field_eq_spatial_cell_field`, égalité avec le corps des
cellules par couche. Le théorème
`pencil_energy_field_le_optimal_spatial_cell_field` formalise
`ℚ(pencilEnergy θ) ⊆ spatialCellField B`, **sans hypothèse d'algébricité**.
Si chaque cellule par couche est algébrique et `thetaPoly.aeval θ = 0`,
`degree_six_dvd_optimal_spatial_cell_field` prouve
`6 ∣ Module.finrank ℚ (spatialCellField B)`. Le théorème
`optimal_coupling_has_irrational_spatial_cell` exclut que les 4096 cellules
soient toutes rationnelles, sans hypothèse d'algébricité globale.

Le wrapper `degree_six_dvd_optimal_cp_spatial_cell_field` tire la rationalité
et le centrage de la charge d'une vraie
`GeneralCP.IGProfileFeasible 16 3 10 q side δ`, avec les hypothèses
explicites `q ≥ 96` et dix hautes étiquettes par mode. Il utilise
`ArithmeticCPCharges.cp_seed_charge_rational` et
`GeneralCP.ig_profile_feasible_iff_of_large` compilés. La relation entre
ce profil CP, le couplage `B` faisable dans les catégories gelées et la
valeur optimale D6 reste exprimée par l'hypothèse d'égalité énergétique.

Le wrapper assemblé `eventual_cp_optimal_spatial_field` part directement du
prédicat existant `GeneralPopulation.PBGeneral.EventuallyCP 16 3 10 P s side δ`,
avec `0 < P`, `s < P` et dix étiquettes hautes par mode. Le lemme existant
`exists_large_residue` produit un entier `q ≥ max Q 96` dans la classe
`q % P = s`, donc une vraie `IGProfileFeasible` au seuil requis. Le theorem
conclut simultanément l'inclusion
`IntermediateField.adjoin ℚ {pencilEnergy θ} ≤ spatialCellField B`,
l'existence d'une cellule spatiale irrationnelle, et, **si les 4096 cellules
spatiales de `B` sont algébriques**,
`6 ∣ Module.finrank ℚ (spatialCellField B)`. Les autres hypothèses restent
explicites : `thetaPoly.aeval θ = 0`, `Coupling.Feasible B` et
`Coupling.energy B δ = (pencilEnergy θ : EReal)`. Le wrapper ne présuppose
plus une graine CP choisie ; il ne classifie pas les profils hors de cette
classe résiduelle admissible. Le nouveau lemme
`layer_cell_algebraic_of_spatial` déduit l'algébricité des cellules par
couche à partir de celle des cellules spatiales : grâce au support disjoint,
chaque cellule par couche égale la cellule spatiale correspondante ou zéro.
C'est le raccord formel de l'hypothèse exactement formulée dans le manuscrit.

## Validation et conservation des essais

Commandes locales employées, chacune sous le verrou commun et avec les
options `lean -j2`, une limite de 540 secondes et archivage de **chaque**
tentative en fichiers `.lean`, `.log` et `.json` :

```bash
flock -w45 /tmp/finite_causal_lab_lean.lock python3 experiments/lean_general_followthrough_20261013/compile.py DegreeSix.ArithmeticLinearDescent --tag arithmetic_descent
flock -w45 /tmp/finite_causal_lab_lean.lock python3 experiments/lean_general_followthrough_20261013/compile.py DegreeSix.ArithmeticOptimalField --tag arithmetic_optimal
```

Derniers essais réussis :

| Module | SHA-256 source | Snapshot et métadonnées |
| --- | --- | --- |
| `ArithmeticLinearDescent` | `4ed03d07fa37241ec295405e5a6737b84278392ce75bef3358ba59a19628dd2d` | `arithmetic_descent_attempt_1791881044314206158_DegreeSix_ArithmeticLinearDescent.{lean,log,json}` ; code retour 0 et journal vide. |
| `ArithmeticOptimalField` | `ef124ab4ce871b151af806f79ef60c6d39e421ceb7b23d45afd2dc3251aa18d2` | `arithmetic_optimal_attempt_1791885092529248012_DegreeSix_ArithmeticOptimalField.{lean,log,json}` ; code retour 0 et journal vide. |

Les essais échoués intermédiaires sont conservés avec leurs diagnostics.
Les deux nouveaux fichiers Lean ne contiennent ni `sorry`, ni `admit`, ni
`native_decide`, ni déclaration `axiom`. Aucun fichier préexistant du
dépôt, registre, manuscrit ou module gelé n'a été modifié par ce lot.

## Limites explicites

Le raccord arithmétique ne prouve pas à lui seul que tout optimum de la
classe globale se présente comme un `Coupling.Feasible B` pour une charge
CP donnée, ni l'égalité `Coupling.energy B δ = pencilEnergy θ` pour un
couplage arbitraire ; ces passages doivent être fournis par les résultats
PB et D6 compilés lorsqu'on instancie le théorème. La divisibilité exige
l'algébricité des cellules afin d'obtenir un corps de dimension finie ;
l'inclusion des corps et l'exclusion des cellules toutes rationnelles n'en
ont pas besoin. L'audit d'antériorité des textes primaires reste distinct
de cette formalisation et ne permet pas de déclarer la nouveauté établie.
