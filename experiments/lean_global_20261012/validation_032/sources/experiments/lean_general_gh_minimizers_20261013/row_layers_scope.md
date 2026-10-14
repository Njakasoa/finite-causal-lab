# Couches GH par mode et certificat suffisant — portée compilée

13 octobre 2026. Deux nouveaux modules dans le namespace
`DegreeSix.GeneralTensor`, sans modification des sources G030.

`GeneralTensorRowLayers.lean` définit
`rowLayerMass A high j = ∑ e, if rowHighCount high e = j then A e else 0`
et `rowLayerMargin A high j t i` par la même somme conditionnelle,
restreinte à `e t=i`. Le paramètre
`high : Fin T → Fin m → Bool` permet un ensemble haut **différent dans
chaque mode**. Sous support dans les seules couches `k` et `k+1`, les
lemmes `row_two_layer_mass`, `row_two_layer_margin`,
`row_two_layer_moment` et `row_two_layer_numerator` donnent les
décompositions exactes de masse, marges, moment de comptage haut et
numérateur scalaire. `row_weighted_margin_two_layers` calcule chaque
marge du vrai tenseur pondéré ; `row_scalar_potential_pos` et
`row_scalar_potential_pow` donnent la positivité et le dénominateur
commun `m-r+r*z^T`, sous `highSize (high t)=r` pour tout mode. Le test
scalaire est réellement admissible dans la norme à modes indépendants.

`GeneralTensorRowLayerCertificate.lean` prouve
`row_two_layer_norm_eq_scalar` : pour un tenseur réel non négatif, des
groupes hauts de taille `r` dans chaque mode, le support `k/k+1`, les
masses de couches `a,b`, les quatre degrés GH par couche et un `z>0`
qui satisfait GH.4, la **vraie norme** vaut
`(a*z^k+b*z^(k+1))/(m-r+r*z^T)`. La preuve applique
`weighted_norm_eq` à `rowScalarPotential`; les identités des quatre
degrés et GH.4 donnent les marges pondérées requises, tandis que le
vecteur test atteint le quotient. Les concurrents au bord du domaine de
la norme sont inclus dans ce majorant.

`row_two_level_margins_mem_relaxed` démontre directement l'appartenance
à la relaxation lorsque les marges totales valent `q` ou `q+1` suivant
les ensembles hauts propres aux modes. Enfin,
`finite_gh_row_layer_certificate` suppose explicitement `m,T≥2`,
`q≥1`, `0<r<m`, positivité du tenseur, taille `r` des groupes hauts,
support `k/k+1`, masses euclidiennes `finiteGHA/B`, quatre degrés GH
exactement indiqués et marges totales `q/q+1`. À partir des lemmes G030,
il **construit** la racine `z>1`, prouve GH.4 et
`norm A=finiteGHScalar m T r q z`, puis compare `A` à **tout** tenseur
réel non négatif à marges naturelles et de masse `m*q+r`. Il conclut
`IsMinOn norm (relaxedDomain m T q r) A` et
`relaxedMinimum m T q r=norm A`. Le cas `b=0` demeure dans la signature.

Il s'agit d'une condition **suffisante** pour un tenseur donné. Aucune
preuve de nécessité des quatre degrés pour tous les minimiseurs, aucune
classification exhaustive, réalisation entière GH.5 ou conclusion
opérationnelle n'est ajoutée. La nouveauté/priorité demeure non établie
sans audit des textes primaires proches.

## Compilations et provenance

| Source | SHA-256 final | Dernier essai |
|---|---|---|
| `GeneralTensorRowLayers.lean` | `0f91165f61dbd60a135147d7d86f747a8f26d229b8aed94330c03595ad1bbb49` | `row_layers_attempt_1791889881754091353_DegreeSix_GeneralTensorRowLayers.json` |
| `GeneralTensorRowLayerCertificate.lean` | `521fcabc4be28b775f7d848abf93a82dc7f094a21c26b938af83af4ea63820c4` | `row_certificate_attempt_1791889996096505676_DegreeSix_GeneralTensorRowLayerCertificate.json` |

Chaque essai possède son snapshot `.lean`, journal `.log` et JSON dans
ce dossier. Les deux essais finaux ont code retour zéro, journal vide,
snapshot identique à la source, `lake env lean -j2 -T4000000 -o`, délai
540 s, avec verrou externe
`flock -w 45 /tmp/finite_causal_lab_lean.lock`. Quatre essais ont été
archivés au total : le premier essai des couches compilait avec
avertissements de simplification ; le premier essai du certificat
échouait sur une tactique redondante, également conservée. Aucun
`sorry`, `admit`, `native_decide` ni axiome nouveau n'apparaît dans les
deux sources finales. Aucun rejeu global de ce nouveau lot n'est
revendiqué ici.
