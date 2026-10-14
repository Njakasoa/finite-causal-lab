# Revue indépendante — coercivité des couches et défaut du résidu GH

Date : 13 octobre 2026. Revue des trois sources gelées et de leurs essais finaux. Aucun Lean ni goal n’a été modifié. Pour Poincaré, j’ai utilisé exclusivement le snapshot final `1791901011663706416` ; l’ancien essai `1791900162935246006` n’est pas retenu.

## Provenance des trois compilations

| Module | SHA-256 source et snapshot final | Essai terminal | Résultat |
|---|---|---|---|
| `GeneralTensorLayerPoincare` | `b4459e30bc38d84307c4a946191d6d29376cfc0bae8d791a2d4f5a300a8fc3d7` | `layer_poincare_attempt_1791901011663706416` | retour 0, 6.230 s, limite 540 s, `-j2`, source inchangée, log vide |
| `GeneralTensorGHResidualNormBound` | `50d62bbba0c600ea921c462d4c377e10f92bccfdb8a01fff38a6c49a2588887f` | `residual_norm_attempt_1791901117241763519` | retour 0, 8.283 s, limite 540 s, `-j2`, source inchangée, log vide |
| `GeneralTensorConstantActivity` | `8a592a0451cacd314a35ea823f4ee2fa13886854105b22a181542a1b786218e3` | `constant_activity_attempt_1791900593578030761` | retour 0, 3.824 s, limite 540 s, `-j2`, source inchangée, log vide |

J’ai recalculé les SHA des trois fichiers formels, des snapshots cités et des journaux : les paires source/snapshot concordent et les journaux ont tous le SHA du fichier vide `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

## Portée Poincaré, constantes et bords

L’énergie de support est la somme sur les cellules sélectionnées de l’énergie **ordonnée** sur toutes les paires de modes. Pour `T ≥ 3`, une couche complète d’indice intérieur `1 ≤ k < T` contrôle chaque paire de coordonnées par un diamètre au plus trois ; `interior_layer_poincare` donne donc

```text
squaredDisplacement ≤ 9 * (T*m) * supportPowerPairEnergy.
```

Pour `T = 2`, les paires de couches adjacentes entourant la couche 1 donnent un diamètre au plus quatre, d’où

```text
squaredDisplacement ≤ 16 * (2*m) * supportPowerPairEnergy.
```

Ces facteurs reflètent les paires ordonnées et les chemins quadratiques explicitement prouvés (`9` pour trois arêtes, `16` pour deux chemins de longueur deux), pas un résultat spectral avec une constante tacite. `dominant_layer_poincare` rassemble les cas avec la constante `(if T=2 then 16 else 9) * (T*m)`.

Les cas d’indice frontière sont traités explicitement : pour `T ≥ 3`, `k=0` utilise les couches adjacentes `0,1` et le graphe est fourni par la couche 1 ; les autres indices sont intérieurs, avec couche exacte si le reste est nul ou couches adjacentes sinon. Pour `T=2`, `k=0` utilise `0,1` et `k=1` utilise `1,2`. Le seul cas exclu par `dominant_layer_poincare` est `T=2` avec `layerRemainder=0`. Alors `2r` est divisible par `m` avec `0<r<m`, ce qui impose `m=2r`; la couche dominante exacte 1 ne donne pas le graphe utilisé ici. Cette exception doit rester séparée de la coercivité ; le module matriciel GH.5 correspondant établit une égalité exacte des minima dans ce format, mais ce n’est pas un cas couvert par le théorème Poincaré.

Le théorème est global en `x,y` du domaine unitaire et suppose `y` strictement positif. Les témoins de cellules établissent la complétude des arêtes à partir de la couche entière ; aucune hypothèse de connexité n’est laissée implicite. `support_poincare_to_weighted` donne ensuite le transfert conditionnel : si chaque cellule `e` du support `E` a `weightedTensor A y e ≥ c`, alors

```text
c * squaredDisplacement ≤ Kgeom * weightedPowerPairEnergy,
```

où `Kgeom` est la constante Poincaré. La positivité de `A` assure que les poids hors de `E` ne diminuent pas l’énergie pondérée.

## Activité du même arrondi

`constant_two_layer_values` rend littéralement constante la référence `C = constantTwoLayer …` sur chacune de ses couches : ses valeurs sont `a/M` et `b/M`, avec `M` le nombre de cellules de la couche. `bounded_uniform_cell_active` prouve que si `q≤2a`, `4*N*K≤q`, et `|u-a/M|≤K`, alors `u≥q/(4N)` pour `M≤N`. Les théorèmes inférieur et supérieur appliquent ceci au **même** tenseur naturel `A`, à la **même** référence constante `C` et à la **même** erreur uniforme par cellule `K`.

Les conditions sont distinctes selon la couche : `q≤2a` suffit pour l’activité de la couche basse ; la couche haute requiert `q≤2b`. Aucune activité linéaire de la couche haute n’est affirmée lorsque `b` reste borné.

Le seuil massique exact est disponible dans `GeneralTensorGHStabilization` : pour `q≥2mT`, l’indice stabilise à `layerIndex m T r`, la masse basse vérifie `q≤2*finiteGHA`, et, si `layerRemainder m T r>0`, la masse haute vérifie même `q≤finiteGHB`. Si le reste vaut zéro, `dominantLayerCells` ne retient que la couche basse ; la masse haute bornée n’a alors pas besoin d’activité. Ainsi, pour un `K` indépendant de `q`, le seuil commun `q≥max(2mT,4*N*K)` fournit les deux inégalités d’activité nécessaires sur le support dominant. Si la borne d’arrondi `K` dépend de `q`, cette conclusion éventuelle ne suit pas sans contrôle supplémentaire.

Une distinction importante demeure entre activité brute et activité pondérée. `GeneralTensorConstantActivity` donne `A_e≥q/(4N)` ; `support_poincare_to_weighted` réclame `weightedTensor A y e≥c`. Pour `y=scalarPotential high z`, la définition donne

```text
∏ₜ y(t,eₜ) = z^(highCount high e) / scalarDenominator(high,z),
scalarDenominator = (m-r) + r*z^T.
```

Sous `q≥1` et `1<z≤1+1/q≤2`, le dénominateur est au plus `m*2^T` et le numérateur au moins 1. Le passage cohérent avec les hypothèses existantes est donc `weightedTensor A y e ≥ q/(4*N*m*2^T)` sur les cellules où l’activité brute a été établie. Il faut formaliser explicitement cette conversion avec le même `A`, `C`, `K`, `high` et `z`; le théorème d’activité brute seul ne satisfait pas `hfull` du transfert pondéré.

## Résidu et raccord conditionnel

`scalar_residual_identity` exprime le gradient résiduel de `A` exactement par la différence de ses marges de couche haute et celles de `C`. Il déduit la stationnarité pondérée de `C` de `evaluate C y = norm C` ; aucune stationnarité n’est imposée à `A`. `layer_margin_error_le_card` transforme une proximité cellule par cellule `|A_e-C_e|≤K` en erreur de marge au plus `N*K`, sans symétrie.

Sous le support sur les deux couches adjacentes, les marges totales égales, et `1<z≤1+1/q`, les bornes compilées sont :

```text
|residualGradient(t,i)| ≤ 2^T * N * K / q,
residualSquare ≤ (T*m) * (2^T * N * K / q)^2.
```

Les énoncés admettent les extrémités `k=0` et `k=T-1` sous leurs hypothèses ; le cas `b=0` n’est pas exclu. `finite_gh_constant_rounding_norm_bound` dérive les marges de `C`, le maximum scalaire de `C` et son égalité à la valeur relaxée à partir de la référence GH exacte et de la racine. Il conserve comme prémisses explicites la proximité `K`, la borne de rapports `B`, le contrôle du résidu par graphe `hgraph` et `γ≥q/G`. La conclusion inverse-cube est donc conditionnelle :

```text
norm(integerToReal A) ≤ relaxedMinimum
  + (T*m) * (2^T*N*K)^2 * G / (4*q^3).
```

Les trois modules sont compatibles pour un raccord quantitatif explicite, mais ne forment pas seuls un théorème compilé end-to-end. Pour voir les constantes nécessaires, posons `Dgeom=(if T=2 then 16 else 9)*(T*m)`, `N=|Cell m T|`, `B=m*2^T` et `cweighted=q/(4*N*m*2^T)`. Poincaré puis activité donnent `weightedPowerPairEnergy ≥ (cweighted/Dgeom)*squaredDisplacement`; l’hypothèse `hgraph` suit en choisissant

```text
γ = q/G,     G = 32*N*m*2^T * B * T^2 * Dgeom.
```

Cette substitution montre qu’un `G` indépendant de `q` est disponible si `B=m*2^T`, si l’erreur uniforme de cellule `K` est indépendante de `q`, et si les conditions de masses et de bords ci-dessus sont raccordées. Elle ne prouve pas que les wrappers en cours établissent ces prémisses, ni qu’ils compilent. Il faut encore vérifier la même référence et la même constante `K` dans le constructeur arrondi, l’activité, le résidu et le transfert pondéré, puis compiler le raccord complet avant d’annoncer la fermeture de FCL-071/072.
