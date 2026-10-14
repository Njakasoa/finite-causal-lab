# Transport exact des orientations IG — 13 octobre 2026

Deux nouveaux modules, 48 déclarations publiques :
`GeneralTensorIGOrientationData` (24) et
`GeneralTensorIGOrientationTransport` (24). Leurs dernières compilations
Lean réussissent sous le verrou commun, avec journaux vides.

## Interface et portée prouvée

Les permutations `σ : Fin T → Equiv.Perm (Fin m)` sont indépendantes par
mode. Les conventions existantes sont conservées :
`cellRelabel σ e t = σ t (e t)`,
`permuteTensor σ B e = B (cellRelabel σ e)` et
`relabelPotential σ x t i = x t (σ t i)`.
Les seules nouvelles actions sont
`relabelHigh σ high t i = high t (σ t i)` et
`permuteIntegerTensor σ A e = A (cellRelabel σ e)`.
Les actions inverses sont explicites et compilées.

La covariance exacte couvre les comptes hauts, leurs cardinalités dans
chaque mode, les masses de couches, les marges réelles et naturelles,
les degrés GH inférieur/supérieur et la pente IG inférieure. Les profils
centrés des deux couches d’un tenseur naturel suivent la même permutation.
Les domaines entier et relaxé, la structure GH et toutes les contraintes
fermées de `ghIGLimitFeasible` sont transportés dans les deux sens.
La normalisation `A/q` commute aussi avec cette action.

Le centrage des potentiels est invariant. L’opérateur de centrage pondéré
commute exactement avec l’action. `centeredPotentialRelabelEquiv` est une
bijection explicite de tous les tests réels centrés ; les produits scalaires,
formes quadratiques et objectifs correspondants sont covariants.
Les énergies amplitude et physique IG restent exactement égales dans
`EReal`, même à +∞. Aucune positivité, connexité, inversibilité ni finitude
de l’énergie n’est requise ; les identités demeurent valables sans
hypothèses `m>0` ou `T>0`.

La famille de réseau bornée `centeredLayerProfileFamily m T r D` est
invariante avec exactement le même `D`. Pour
`ghClassSeedProfile m T r P s D high δ`, la vraie graine naturelle est
remplacée par `permuteIntegerTensor σ A` au même `q`. Le seuil, la classe
`q % P = s`, la période `P` et le profil covariant sont conservés. La
réciproque est compilée avec les permutations inverses. Aucune graine
nouvelle n’est inférée d’une simple appartenance au réseau.

## Validation et limites

Commande utilisée pour chaque module :

```text
flock -w45 /tmp/finite_causal_lab_lean.lock python3 -B experiments/lean_general_singular_regularization_20261013/compile.py DegreeSix.NOMMODULE --tag orientation
```

Le lanceur archive chaque source, journal, commande, paramètres et SHA256 ;
Lean utilise `-j2`, `-T4000000` et un timeout de 540 s. Sept essais sont
conservés : cinq pour Data et deux pour Transport, dont quatre échecs
Data. Ces échecs concernent uniquement la réécriture/simplification de la
cardinalité filtrée ; la preuve finale construit directement les
appartenances des deux filtres. Les derniers journaux sont vides, les
sources inchangées durant chaque compilation et les empreintes
correspondent aux sources courantes. Aucun `sorry`, `admit`, `native_decide`
ou nouvel axiome déclaré n’apparaît dans ces deux sources.

Cette livraison n’aligne pas encore les groupes hauts sur une orientation
canonique, ne construit pas le limsup, ne prouve aucune formule
pseudo-inverse, ne postule aucun inverse spectral et ne clôt aucun
objectif global FCL-073/075. Elle n’inclut aucun audit de nouveauté primaire.
Elle reste locale, sans commit, push ou publication. Registre, STATE,
manuscrit et goal partagé sont réservés au parent et n’ont pas été modifiés
par cet agent.
