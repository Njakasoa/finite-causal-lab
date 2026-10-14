# Contre-revue ciblée des bornes et de la chaîne d'égalité GH.1

13 octobre 2026. Relecture locale **sans modification de preuve ni
nouvelle compilation** des deux sources suivantes :

| Source | SHA-256 constaté |
|---|---|
| `formal/degree_six/DegreeSix/GeneralTensorGHBounds.lean` | `3e21ca9295eb2bd18cf14fec7aef34ff0d85c82e2502827ca4e452077076c91c` |
| `formal/degree_six/DegreeSix/GeneralTensorGHMinimizerEquality.lean` | `76b10a76c2be92f2b2e9aa45e952e089886d4bb8dfb7a218bae7bd3c7a8cab6b` |

## `GeneralTensorGHBounds`

`evaluate_le_average_margin_powers` applique AM–GM aux **T facteurs
propres à une cellule**, puis regroupe exactement les puissances par
marge à un indice ; il ne remplace pas la norme par un test diagonal.
Dans `norm_lt_q_succ_of_balanced_positive_maximizer`, le témoin bas
existe car `lowSize high>0`, et sa coordonnée strictement positive rend
stricte l'inégalité devant `q+1` dans chaque mode. Cette preuve locale
suppose bien des marges équilibrées et un maximiseur positif ; elle
n'est utilisée que sur le témoin construit par `finite_gh_cp_reference`.
La borne du minimum s'applique ensuite à **tout** le domaine via
`relaxed_minimum_le`, sans imposer ces propriétés aux concurrents.

La borne basse évalue le maximum scalaire en `z=1`, soit
`(m*q+r)/m>q` car `r>0`. La borne haute utilise le témoin de G030 et
sa vraie norme atteinte au potentiel positif, puis AM–GM. Ainsi
`finite_gh_relaxed_minimum_between_margins` conclut exactement
`q<relaxedMinimum m T q r<q+1` pour `m,T≥2`, `q≥1`, `0<r<m`.
Il n'y a pas d'hypothèse `b>0` ni de seuil de grand `q` ; les preuves
ne divisent pas par `b` ou `k`, et couvrent `b=0`, `k=0`, `k=T-1`.

## `GeneralTensorGHMinimizerEquality`

`exists_row_high_groups` part des **marges naturelles de chaque mode**
et de la masse `m*q+r` ; la sélection finie produit séparément dans
chaque mode `r` indices dont la somme des marges est au moins
`H=r(q+1)`. Aucune marge individuelle `q/q+1` n'est présupposée.
`row_scalar_coordinate_pos` et `evaluate_row_scalar` gardent le vrai
test admissible à modes indépendants et son dénominateur commun
`m-r+r*z^T`.

Dans `tight_scalar_forces_structure`, la somme pondérée des comptes
hauts `M` est au moins `T*H`. Le défaut de sécante est non négatif,
donc le numérateur évalué est au moins
`N+(M-T*H)*(z^(k+1)-z^k)` ; le test de norme et l'égalité de valeur
imposent l'inégalité opposée `≤N`. Comme `z>1`, la différence de
puissances est strictement positive : il suit `M=T*H`, puis chacune
des sommes hautes est exactement `H`. Le défaut total nul et la
stricte sécante hors `k,k+1` forcent **chaque coefficient non négatif**
hors de ces deux couches à être zéro. Enfin, l'évaluation du potentiel
scalaire vaut réellement `norm A`. La stricte sécante de
`GeneralTensorStrictChord` est formulée pour tous `k,j:ℕ`, y compris
`k=0`; aucune masse positive dans la couche haute n'est requise.

`all_relaxed_minimizers_scalar_structure` applique cette chaîne à un
minimiseur **arbitraire** du domaine réel à marges naturelles. Son
`z>1` et son équation GH.4 proviennent de la valeur optimale déjà
construite par `finite_gh_relaxed_minimum` ; le calcul ne suppose pas
la stationnarité du tenseur arbitraire ni ses marges équilibrées.
La définition euclidienne de `a,b,k` rend aussi valide le cas `b=0`.
L'hypothèse de vraie minimalité et la comparaison à tous les
concurrents sont essentielles à cette déduction.

Conclusion de cette contre-revue : aucune lacune logique identifiée
dans les interfaces et les étapes inspectées. Elle ne constitue pas
une seconde compilation ni un audit exhaustif des dépendances G030.
Elle ne formalise pas les questions entières ou opérationnelles GH.5,
et ne tranche pas la priorité scientifique.
