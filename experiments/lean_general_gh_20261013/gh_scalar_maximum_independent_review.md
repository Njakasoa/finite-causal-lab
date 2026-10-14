# Contre-revue indépendante — maximum scalaire GH.3

13 octobre 2026. Relecture en lecture seule de
`DegreeSix.GeneralTensorGHScalarMaximum`, SHA-256
`3f0152a0092ed0adf6447f931de0665cc4465c73ba280adb7f39cc0bf12fac59`.
Aucune preuve Lean n'a été modifiée ni recompilée pour cette contre-revue.

## Dérivée et nécessité de GH.4

`ghScalarQuotient T k l r a b z` est exactement
`(a*z^k+b*z^(k+1))/(l+r*z^T)` sur `z>0`. Le lemme
`gh_pow_derivative_mul` traite `n=0` par un cas explicite, de sorte que la
puissance `z^(n-1)` en soustraction naturelle n'introduit aucune
hypothèse tacite `n>0`. `gh_derivative_numerator_identity` prouve
algébriquement

`z*(N'(z)D(z)-N(z)D'(z))=z^k*ghStationarity T k l r a b z`.

Dans `gh_scalar_maximizer_stationary`, `l>0` et `z>0` donnent `D(z)>0`,
le quotient possède la vraie dérivée
`(N'D-ND')/D²`, et un maximum global sur l'ouvert `z>0` est un maximum
local intérieur. Sa dérivée est nulle. Les facteurs `D²`, `z` et `z^k`
étant non nuls, GH.4 suit. Le théorème ne **suppose** pas GH.4 ; il la
déduit de l'optimalité. Il ne suppose pas non plus `k>0` ou `b>0`.

## Existence et unicité du maximum

`gh_scalar_unique_maximizer` demande `T≥2`, `k<T`, `l,r,a>0` et le signe
GH.4 strictement positif en `1`. Il invoque `gh_root_exists_gt_one`, qui
construit une racine `z>1`. Il construit ensuite un vrai candidat CP à
deux couches par `exists_gh_reference_norm` sur `m=l+r` états : ce
certificat fournit **l'inégalité pour tout `w>0`** du quotient scalaire,
donc l'existence effective d'un maximum, et non une simple valeur
stationnaire. Pour tout autre maximiseur positif, le théorème de dérivée
ci-dessus donne une seconde racine ; `gh_root_unique_positive` les
identifie. La conclusion est bien `∃! z>0` avec maximalité globale.

`finite_gh_unique_scalar_maximizer` spécialise cette chaîne aux masses
euclidiennes `finiteGHK`, `finiteGHA`, `finiteGHB` sous les seules
hypothèses affichées `m,T≥2`, `q≥1`, `0<r<m`. Il dérive `k<T`, `a>0`,
`l=m-r>0` et le signe positif à `1` des lemmes de
`GeneralTensorGHFiniteMasses`; aucun seuil grand `q` ni signe stationnaire
ajouté en hypothèse. Le quotient de ce wrapper est le même polynôme
rationnel que `finiteGHScalar` de `GeneralTensorGHMinimum` après expansion
des définitions. Les deux conclusions — valeur du minimum réel et
unicité du maximum scalaire — demeurent énoncées dans deux théorèmes
distincts ; le module relu n'affirme pas une classification de tous les
tenseurs minimiseurs.

## Cas de bord ciblés

Pour `k=0`, la dérivée de `z^k` est traitée par le cas `n=0` et
`z^k=1` reste non nul. Pour `b=0`, l'existence du candidat CP et la
preuve de norme acceptent une couche supérieure vide ; l'unicité de la
racine dans `GeneralTensorGHRoot` n'exige que `a>0`. Le couple
`k=0,b=0` ne satisfait pas le signe positif à `1` lorsque `T,r,a>0`,
et n'est donc pas introduit subrepticement par le wrapper fini. Un cas
fini admissible avec `b=0` est `(m,T,r,q)=(2,3,1,1)`, donnant `k=2`.
La preuve admet aussi `k=T−1`, dont le coefficient supérieur bas peut
s'annuler. Toutes ces vérifications portent sur les hypothèses et les
identités exactes des sources, sans calcul flottant.

## Provenance et limites

Dernier essai archivé :
`gh_scalar_attempt_1791888357366649719_DegreeSix_GeneralTensorGHScalarMaximum.json`.
Son code retour est `0`, le journal est vide, le SHA du snapshot de
source concorde avec le module gelé, et la commande est
`lake env lean -j2 -T4000000 -o` avec délai 540 s. Huit essais sont
conservés en triplets source, journal, JSON, dont cinq échecs de mise au
point. Aucun `sorry`, `admit`, `native_decide` ou axiome nouveau n'a été
repéré dans le module. Le certificat global G030 est distinct de cet
essai local. La réalisation entière sans facteur d'échelle, la
classification de tous les minimiseurs, le raccord opérationnel et
l'antériorité restent hors de cette contre-revue.
