# Contre-revue complémentaire : raccord GH vers la limite singulière

Cette note vérifie les interfaces GH déjà présentes et les obligations nécessaires pour leur raccord aux limites d’amplitude. Elle ne modifie aucune preuve et aucune compilation n’a été lancée. Le résultat reste un plan de raccord : aucune limite singulière complète n’est établie par les interfaces actuellement lues.

## Données à fournir par la suite de minimisateurs

Fixer `m T r` avec `2 ≤ m`, `2 ≤ T`, `0 < r < m`, une suite `q : ι → ℕ` tendant vers `atTop`, et pour chaque indice un minimiseur entier `A n` de `integerMinimum m T (q n) r`. Pour les indices assez grands, `finite_gh_eventual_integer_minimizer_layer_profiles` fournit une orientation `high n` et, avec un même seuil fini, les tailles de groupes, marges exactes `q+1/q`, support limité aux couches `k/k+1`, masses de couches `finiteGHA/finiteGHB`, ainsi que l’appartenance du profil centré à une famille finie.

Le seuil des profils est celui de ce théorème. Les identités de stabilisation et les bornes d’expansion scalaires utilisent en plus `q ≥ 2*m*T`. Dans toute application simultanée, il faut donc filtrer à partir du maximum des seuils concernés; la limite de racine elle-même ne demande pas de prémisse globale `q ≥ 2*m*T`.

## Racine, potentiel et limite `y^T → 1/m`

Pour chaque `q`, prendre `z n := finiteGHPositiveRoot hm hT hr hrm (q n)`. `finite_gh_positive_root_spec` fournit, dès `1 ≤ q n`, `1 < z n`, l’équation `ghStationarity` et `finiteGHScalar … (z n) = relaxedMinimum …`. L’interface générale `finite_gh_root_slope_limit` n’exige que ces trois faits éventuellement et `q → ∞`; le wrapper `finite_gh_positive_root_slope_limit` les construit automatiquement pour cette racine. Il donne

`q n * (z n - 1) → scalarRootSlope m T r`.

En particulier `z → 1`. Le coefficient positif est précisément
`c = scalarRootSlope m T r = scalarFirstDerivative m T r / scalarVariance m T r`;
`scalar_root_slope_pos` donne `c > 0`.

Avec `D n = (m-r) + r*z n^T`, `row_scalar_potential_pow` donne exactement
`(rowScalarPotential (high n) (z n) t i)^T = (if high n t i then z n^T else 1)/D n`.
Ainsi `D → m` et le numérateur tend vers `1`, même si `high n` varie : les deux branches ont la même limite. On obtient donc `y n t i ^ T → 1/m` sans stabiliser les orientations. `row_scalar_mem` fournit en parallèle le domaine unitaire requis par les limites d’amplitude.

Si une interface demande la convergence des coordonnées `y n t i`, la formule de `scalarPotential` donne aussi `y n t i → m^(-1/T)` par continuité de la racine positive. Pour la limite normalisée actuelle, la prémisse utile est directement la convergence des puissances `hβ` ci-dessus; la convergence coordonnée est surtout utile pour les produits.

## Limite du tenseur pondéré

Après extraction d’une sous-suite, la compacité en dimension finie donne `A n / q n → B` cellule par cellule : les entrées sont non négatives et la masse totale vaut `m + r/q n`, donc uniformément bornée. Les marges exactes `q/q+1` impliquent ensuite `margin B t i = 1` pour chaque mode et état. La limite `B` est un cluster point, pas nécessairement la limite de toute suite de minimiseurs.

Pour éviter de prouver une convergence coordonnée puis de multiplier `T` facteurs qui dépendent de l’orientation, utiliser `row_scalar_product` : le produit des coordonnées de `y` sur une cellule `e` est exactement `z n ^ rowHighCount (high n) e / D n`. `gh_root_power_difference_bound` borne uniformément `|z^j-1| ≤ j*2^j*(z-1)` pour `j ≤ T` dès `1 ≤ z ≤ 2`. Le compte `rowHighCount` peut varier, mais est toujours dans `{0,…,T}`; ce contrôle donne uniformément `z n ^ rowHighCount → 1`. Par définition de `weightedTensor`,

`weightedTensor (A n) (y n) e / q n = (A n e / q n) * z n ^ rowHighCount / D n → B e / m`.

Cette preuve ne requiert ni support positif de `B`, ni connexité, ni marges de `A n` autres que celles déjà obtenues du théorème de profils.

## Résidu et constante exacte

Poser `λ n = evaluate (A n) (y n)` et le résidu d’amplitude existant
`amplitudeResidualGeneral (A n) (y n) (λ n)`. Le théorème
`row_layer_tangent_residual_identity` s’applique si l’on a les tailles `highSize = r`, le support sur `k/k+1`, les marges exactes, `z>1`, la stationnarité GH et `evaluate A y = finiteGHScalar`. Il n’exige ni positivité des coefficients ni borne de degrés en plus de ces données. En utilisant `weighted_margin_eq_mul_modeSlope` et la définition de `amplitudeResidualGeneral`, son membre de gauche est exactement le résidu, et non un multiple de celui-ci. Il donne donc

`R n t i = z n^k * (z n - 1) * upperDeviation n t i / D n`.

La déviation `upperDeviation` de cette identité est écrite avec `finiteGHUpperDegree`. `gh_upper_layer_deviation_eq_neg` écrit la même quantité avec `ghUpperLayerDegree` et donne exactement l’opposé de `centeredLayerDeviation`. Les deux définitions de degré supérieur ont les mêmes formules réelles; une petite égalité par cas sur `high t i` (ou un lemme d’alignement public) suffit pour réécrire l’identité, sans correction de constante.

Pour conclure `q n * R n t i → -c*δ t i/m`, prendre une sous-suite où le profil centré inférieur converge. `finite_gh_eventual_integer_minimizer_layer_profiles` garantit que ces fonctions appartiennent à une famille finie; on peut donc extraire une sous-sous-suite où le profil est constant. La déviation supérieure vaut alors `-δ`. De plus, `z n^k → 1` avec la même borne uniforme sur les puissances, `D n → m`, et `q n*(z n-1) → c`. L’identité exacte donne alors le facteur annoncé, sans `T`, sans facteur `m` additionnel, et sans hypothèse de non-annulation des cellules de `B`.

La constante `c` de ce résidu est `scalarRootSlope`, et non `scalarMeanCorrection`. Cette dernière est le coefficient distinct dans les limites d’ordre deux de la valeur. Il faut garder ces deux constantes séparées dans le wrapper.

## Égalité d’évaluation et valeur d’échelle

Pour un vrai minimiseur entier suffisamment grand, le théorème de profils donne les masses de couches exactes et le support `k/k+1`. `evaluate_row_scalar`, puis `row_two_layer_numerator`, réduisent alors l’évaluation à
`(finiteGHA*z^k + finiteGHB*z^(k+1))/D`, qui est `finiteGHScalar`. Avec la racine positive construite ci-dessus,

`evaluate A y = finiteGHScalar = relaxedMinimum`.

C’est cette valeur qui doit être choisie pour `λ` dans le résidu d’amplitude. L’égalité est exacte pour cette évaluation. Elle n’affirme pas `norm A = relaxedMinimum` : pour un minimiseur entier, `norm A = integerMinimum`, qui peut différer de la relaxation. Le contrôle G035 de l’écart inverse-cubique est une inégalité, pas une identification des deux minima.

La limite G035 `finite_gh_relaxed_second_order_scaled_limit` donne ensuite `λ/q → 1` lorsque `λ=relaxedMinimum`; son coefficient d’ordre suivant est `scalarMeanCorrection`. La limite `finite_gh_integer_second_order_scaled_limit` concerne `integerMinimum`, et ne doit remplacer la limite relaxée dans `hvalue`.

## Fermeture de l’interface d’amplitude et portée restante

Pour un test centré `u`, choisir `w n = amplitudeCenterGeneral (y n) u`. `amplitude_center_exact` satisfait exactement la contrainte de centrage pondérée; `amplitude_center_limit`, avec `β=1/m`, donne `w n → u`. Les quatre convergences requises par `amplitude_normalized_scaled_limit` deviennent alors
`β=1/m`, `D=B/m`, `g=-cδ/m`, `value=1`. Sa limite, puis
`amplitude_graph_pair_identity` et `margin B=1`, se simplifie en

`-(c/m) * amplitudeDotGeneral δ u - amplitudeGraphGeneral B u/(2*m)`,

exactement `amplitudeEnergyObjectiveGeneral B δ c u`. C’est la limite pour chaque test fixe. Comme `norm A ≥ evaluate A x` pour tout test faisable, elle alimente une borne inférieure de liminf et, en prenant le supremum, l’énergie étendue définie dans `GeneralTensorAmplitudeEnergy`.

Il reste à formaliser la sélection simultanée des sous-suites `A n/q n → B` et du profil centré, ainsi que le wrapper qui transporte ces résultats vers une suite de valeurs de minimisateurs. Cette voie prouve une borne cluster/liminf inférieure; elle ne donne pas à elle seule une borne supérieure de la classe entière ni une limite complète, notamment lorsque l’énergie singulière vaut `+∞`. Les obligations générales FCL-073 et FCL-075 restent ouvertes.
