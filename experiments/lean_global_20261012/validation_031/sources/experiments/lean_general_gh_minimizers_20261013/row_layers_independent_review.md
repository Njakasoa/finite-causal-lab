# Contre-revue indépendante : stationnarité et couches GH

13 octobre 2026. Revue **en lecture seule** des quatre sources ci-dessous,
complétée par la lecture des définitions de `norm`, `relaxedDomain`, du
certificat `weighted_norm_eq` et du raccord d'égalité scalaire. Aucune
compilation nouvelle ni modification des modules n'a été effectuée.

| Module | SHA-256 de la source gelée | Dernier essai archivé |
| --- | --- | --- |
| `GeneralTensorPositiveStationarity.lean` | `8fb9cc3966a6d66465825c1587014a3b72d261bfcdc6865683700ca470760b36` | `stationarity_attempt_1791890237090980125` |
| `GeneralTensorRowLayers.lean` | `0f91165f61dbd60a135147d7d86f747a8f26d229b8aed94330c03595ad1bbb49` | `row_layers_attempt_1791889881754091353` |
| `GeneralTensorRowLayerCertificate.lean` | `521fcabc4be28b775f7d848abf93a82dc7f094a21c26b938af83af4ea63820c4` | `row_certificate_attempt_1791889996096505676` |
| `GeneralTensorGHMinimizers.lean` | `1fa4f19fb885e4b6d59ec68275c34dac5bc7e9dec075377c4037864d21cd5470` | `gh_minimizers_attempt_1791890821303551902` |

Les quatre JSON de ces essais donnent `returncode: 0`, la même empreinte
que les fichiers présents, et leurs quatre journaux sont vides. Les échecs
antérieurs restent archivés. Une recherche textuelle dans ces modules et
leurs deux dépendances `GeneralTensorGHMinimizerEquality` et
`GeneralTensorStrictChord` ne relève ni `sorry`, ni `admit`, ni
`native_decide`, ni déclaration `axiom` ; cette recherche n'est pas un
nouveau contrôle transitif des axiomes de toute la bibliothèque.

## Quantificateurs et vrai maximum tensoriel

`unitDomain m T` (`GeneralTensorNorm.lean:18`) contient **un vecteur par
mode** `t : Fin T`, non négatif, dont la somme des puissances `T` vaut un.
`evaluate A x` (`:89`) somme les produits des `T` coordonnées indépendantes
et `norm A` (`:98`) est le supremum de cette forme sur tout `unitDomain`,
bord compris. Ainsi, les preuves ne remplacent pas le problème tensoriel
par un test diagonal ni par une hypothèse de symétrie de `A`.

`positive_maximizer_weighted_margins`
(`GeneralTensorPositiveStationarity.lean:234`) suppose `m,T>0`,
`x∈unitDomain`, **toutes** les coordonnées de `x` strictement positives et
`evaluate A x=norm A`. Il conclut pour **chaque** mode et état
`margin (weightedTensor A x) t i = norm A * (x t i)^T`. La variation
normalisée modifie uniquement le mode choisi ; son domaine contient un
voisinage de zéro grâce à `x t i>0`. La dérivée du maximum global donne
l'équation coordonnée. La non-négativité `_hA` apparaît dans la signature
mais n'est pas utilisée dans cette preuve ; cela ne crée pas d'hypothèse
masquée pour le raccord GH, où `A≥0` est disponible.

`rowLayerMass` et `rowLayerMargin` (`GeneralTensorRowLayers.lean:11,16`)
comptent les cellules selon `rowHighCount` avec
`high : Fin T → Fin m → Bool`. Les ensembles hauts peuvent donc varier
librement d'un mode à l'autre. Les lemmes de décomposition `:20–106`
déduisent les masses, marges, moments et numérateur de la seule restriction
du support aux couches `k/k+1`. Les identités du potentiel scalaire
`:123–174` n'utilisent un même dénominateur qu'après l'hypothèse explicite
`∀t, highSize (high t)=r`.

Pour la direction suffisante, `row_two_layer_norm_eq_scalar`
(`GeneralTensorRowLayerCertificate.lean:36`) exige explicitement :
`A≥0`, `m,T,r>0`, `r<m`, `r` états hauts par mode, support `k/k+1`,
masses `a,b`, les quatre degrés par état et l'équation GH.4 pour un
`z>0`. Il calcule `evaluate A (rowScalarPotential high z)` puis applique
`weighted_norm_eq` (`GeneralTensorScalarReference.lean:135`). Ce dernier
borne `norm A` contre **tout** concurrent de `unitDomain`, y compris les
potentiels de bord, par l'inégalité AM–GM à `T` variables
(`GeneralTensorScalarReference.lean:45,90`), et obtient l'égalité grâce
à l'admissibilité du potentiel candidat. GH.4 seule ne serait pas un
certificat de maximum ; ici les quatre équations pondérées et `A≥0`
fournissent la borne globale requise. `finite_gh_row_layer_certificate`
(`:146`) ajoute les marges individuelles `q/q+1` pour conclure
`A∈relaxedDomain` et la minimalité parmi **tous** ses tenseurs.

## Les quatre degrés et l'équivalence

`row_two_layer_degrees_of_stationary`
(`GeneralTensorGHMinimizers.lean:336`) part d'un **vrai** maximiseur
scalaire positif `z>1`, de marges totales déjà égales à `q` ou `q+1`,
et de la restriction de support. La stationnarité donne une équation
pondérée pour chaque état (`:140`) ; avec la somme de ses deux marges
de couche, `z>1` rend le système de deux équations non dégénéré et
force chaque degré de couche à être constant sur son côté, même entre
deux modes distincts (`:211`). Le double comptage des incidences hautes
et basses (`:14,54,263,301`) fixe alors, pour tous les états concernés :

| Côté de l'état | Couche `k` | Couche `k+1` |
| --- | --- | --- |
| Bas | `(T-k)a / (T(m-r))` | `(T-k-1)b / (T(m-r))` |
| Haut | `ka / (Tr)` | `(k+1)b / (Tr)` |

Ces quatre égalités sont **réelles** et portent sur chaque paire
`(t,i)` du côté indiqué, sans divisibilité entière implicite. Les
seules divisions sont par `T`, `r`, `m-r`, positifs sous les hypothèses
finales ; aucune division par `b`, `k` ou `T-k-1` n'exclut `b=0`,
`k=0` ou `k=T-1`.

Le profil `finiteGHRowLayerProfile` (`:416`) contient un témoin `high`
mode par mode, `A≥0`, cardinal haut `r`, marges **individuelles**
`q/q+1`, support `k/k+1`, masses `a,b` et les quatre égalités ci-dessus,
avec `k=finiteGHK`, `a=finiteGHA`, `b=finiteGHB`. Sa suffisance
(`:447`) appelle le certificat spectral et la borne scalaire globale
de G030. Sa nécessité (`:462`) ne suppose ni ce profil, ni des marges
équilibrées, ni stationnarité : `all_relaxed_minimizers_scalar_structure`
construit les groupes hauts, `z>1`, les sommes hautes exactes, le support
et l'égalité au vrai maximum à partir d'un minimiseur quelconque.
Cette étape utilise l'égalité du test scalaire, le défaut strict de la
sécante hors `k/k+1` (`GeneralTensorStrictChord.lean:17,52`), et la
valeur du minimum déjà prouvée. La rigidité des marges utilise ensuite
`q<relaxedMinimum<q+1`, l'intégralité des marges du domaine et les
sommes hautes ; les masses puis les quatre degrés sont dérivés. Le
théorème final `finite_gh_all_relaxed_minimizers_iff` (`:492`) assemble
les deux directions sous **exactement** `m,T≥2`, `q≥1`, `0<r<m`, pour
chaque `A : RealTensor m T`.

## Conclusion de portée

Je ne relève pas de circularité ni d'hypothèse de maximum tensoriel,
de symétrie ou d'équilibrage ajoutée en silence au côté « minimiseur »
de l'équivalence. La classification compilée vise la relaxation des
**cellules réelles non négatives avec marges naturelles** (`relaxedDomain`,
`GeneralTensorRelaxedDomain.lean:26`), et non les cellules entières :
GH.5 arithmétique, valeur du minimum entier et réalisation opérationnelle
ne sont pas des conséquences de ce théorème. Aucun test indépendant sur
des instances n'a été exécuté pour cette contre-revue ; son verdict est
une analyse des signatures, preuves et archives de compilation gelées.
