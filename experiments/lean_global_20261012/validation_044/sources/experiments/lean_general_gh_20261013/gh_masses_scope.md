# Portée du pont GH des masses IG finies — 13 octobre 2026

Module neuf : `formal/degree_six/DegreeSix/GeneralTensorGHMasses.lean`.
SHA-256 de la source compilée :
`854bb26fe459923c2d76498c2c83ed5fddc609612aaeba6c2d834e4591b4bc36`.

Compilation locale réussie, sans diagnostic, par
`flock -w45 /tmp/finite_causal_lab_lean.lock python3 -B experiments/lean_general_gh_20261013/compile.py DegreeSix.GeneralTensorGHMasses --tag gh_masses`.
Dernier certificat d'essai :
`gh_masses_attempt_1791887134835793412_DegreeSix_GeneralTensorGHMasses.{lean,log,json}` ;
`returncode=0`, Lean `-j2`, limite 540 s, source inchangée pendant la compilation.
Huit tentatives ont chacune leur source, journal et JSON ; les trois échecs
intermédiaires sont conservés.

Hypothèses finales : `2 ≤ m`, `2 ≤ T`, `0 < r < m` et `2*m*T ≤ q`, tous
naturels. Les sous-théorèmes explicitent quand une hypothèse plus faible suffit.
On pose `k = GeneralPopulation.IG.layerIndex m T r` et
`ℓ = GeneralPopulation.IG.lowSize m r = m-r`. Les conclusions compilées sont :

- `finite_layer_masses_positive` : les deux formules de masses finies sont
  strictement positives, y compris lorsque le reste de division vaut zéro ou
  lorsque `k=0` ou `k=T-1`.
- `finite_layer_masses_positive_natural` : les masses ont des témoins naturels
  `a,b>0`, avec somme `a+b=mq+r` et incidence
  `ka+(k+1)b=Tr(q+1)` dans les réels.
- `finite_ig_gh_stationarity_one` : pour ces masses exactes,
  `ghStationarity T k ℓ r a b 1 = Tℓr > 0` ; la positivité en découle avec
  les hypothèses finales.
- `finite_ig_gh_root` : il existe `z>1` résolvant réellement GH.4. Cette
  conclusion utilise le théorème de racine compilé dans
  `GeneralTensorGHRoot.lean` ; aucune racine ou stationnarité n'est supposée
  dans l'énoncé final.
- `exists_high_partition` : il existe une partition binaire des `m` états
  avec exactement `r` états hauts et `ℓ` bas.
- `margin_eq_two_layer_margins` et `finite_ig_total_margin_formulas` : pour
  le support sur les seules couches `k,k+1`, les marges sont la somme des deux
  marges de couches ; les quatre formules de degrés GH s'additionnent à
  `q` côté bas et `q+1` côté haut.
- `finite_ig_gh_cp_reference` : construit cette partition, `a,b,z`, et un
  tenseur réel `A` issu des deux tenseurs CP naturels du théorème
  `exists_real_two_layer_gh` après division par leur échelle positive. Il
  établit `A≥0`, son support et ses masses exacts sur les deux couches,
  `margin A t i = if high i = true then q+1 else q` pour chaque mode et état,
  et `norm A = (a z^k+b z^(k+1))/(ℓ+r z^T)`. L'égalité de norme repose sur
  `two_layer_norm_eq_scalar`, qui certifie la norme contre tous les potentiels
  indépendants admissibles, sans supposer une symétrie du maximiseur.

La portée est un **candidat CP GH effectif** et sa norme exacte au seuil
stable. Ni `finite_ig_gh_cp_reference` ni le présent module ne démontrent que
ce candidat minimise la norme sur tous les tenseurs relâchés, que toutes les
familles optimales sont à deux couches, ou une classification hors de cette
plage de paramètres. Ces raccords demeurent des obligations séparées.
Aucun `sorry`, `admit`, `axiom` ou `native_decide` n'est ajouté au module.
