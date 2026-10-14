# Revue d’assemblage et frontière — 13 octobre 2026

Le socle autoritatif est G028 : retour au même profil canonique,
réalisabilité CP éventuelle et minimum PB général sur toute classe admissible
non vide. Cette extension conserve ce résultat et ses hypothèses ; elle ne
remplace pas le théorème général par D6. L’objectif intégral reste inachevé.

## Raccord arithmétique

Le vrai supremum quadratique fini impose l’annulation de la charge sur le
noyau ; en dimension finie, la symétrie identifie l’orthogonal du noyau à
l’image. `ArithmeticFiniteEnergy` ne suppose ni matrice inversible, ni
déterminant non nul, ni solution stationnaire initiale. La conversion
vers le sous-espace euclidien des potentiels centrés est explicitement
prouvée dans `ArithmeticOptimalField`. La rétraction linéaire sur le corps
des cellules conserve l’équation de Laplace et le centrage. La valeur est
donc dans ce corps. La rationalité des charges se déduit des vraies marges
de tenseurs naturels CP, via `ArithmeticCPCharges`.

Le champ spatial contient les 4096 sommes des deux couches. Le support
faisable rend les couches disjointes ; chaque cellule séparée est une
cellule spatiale ou zéro. Cette équivalence est requise pour comparer
fidèlement les hypothèses d’algébricité du manuscrit. Le dernier wrapper
part de CP éventuel et extrait réellement une graine assez grande.
L’égalité énergétique avec E* définit explicitement le couplage globalement
optimal considéré. Elle ne postule ni appartenance de E* au corps, ni rang.
L’inclusion Q(E*) dans le corps et l’irrationalité d’une cellule n’exigent
aucune algébricité globale ; la divisibilité du degré exige cette algébricité.

Le contre-lecteur spectral a demandé le wrapper CP éventuel et la conversion
d’algébricité spatiale. Ses remarques et le SHA final sont conservés dans
`arithmetic_field_independent_review.md`. NP53.1 est distingué de toutes
les autres parties de FCL-220.

## Séparation et rigidité : portée partielle

`ArithmeticPolynomialSeparation` applique le théorème de Liouville de
mathlib au polynôme entier certifié de degré six : une constante strictement
positive sépare E* de tous les rationnels à l’échelle den(x)^-6. Le passage
à N^-270 suppose encore explicitement den(x)≤2025(4N)^45. Cette dernière
borne pour les vraies énergies de couplages n’est pas démontrée ; NP53.4
reste ouvert. La constante est existentielle et non le M explicite de la
preuve analytique du manuscrit.

`ArithmeticAffineRayStructure` quantifie sur les vrais tenseurs naturels,
leur vraie norme et le vrai minimum relaxé. La proximité O(q^-3) et une
identité affine cellule par cellule pour une suite q divergente donnent une
orientation UNIQUE et fixe dans les coordonnées d’origine, des marges
exactes q+σ, la non-négativité de la pente et l’annulation des deux termes
hors des couches centrales. Le support ou l’équilibrage ne sont pas des
prémisses. La dérivation d’un rayon depuis un incrément entier fixe, le
liminf strict, la hauteur et les conséquences semilinéaires/Presburger ne
sont pas formalisés par ces seuls lemmes. NP53.3 et NP53.5–6 restent ouverts.

## Général et contre-exemples

Les deux modules `GeneralTensor` utilisent des modes indépendants et les
domaines fermés. Pour les tenseurs signés, leur supremum peut être négatif :
le mot norme correspond à l’usage pour les tenseurs non négatifs du labo,
et non à une norme vectorielle sur tous les tableaux signés. Le candidat GH
est issu de vrais tenseurs naturels CP divisés par S=T*l*r ; sa stationnarité
positive est encore explicite. L’existence de la racine, la réduction du
minimum général et FCL-071/072 complets restent ouverts.

Les contre-exemples FCL-083 et FCL-135 ont chacun une revue indépendante
et des contrôles rationnels exacts distincts de leur preuve Lean. Pour083,
les 18 cellules, les marges, la variance universellement minimale, le
quotient de Rayleigh, la non-stationnarité et la vraie énergie EReal sont
compilés ; la comparaison du couplage avant/après échange n’est pas emballée
dans un théorème supplémentaire. Pour135, le témoin CP29, sa réalisation
éventuelle mod42, N0+2 et l’exclusion de TOUS les profils CP minimaux dans
l’orbitope complet de ce témoin sont compilés. Aucun optimum opérationnel
nouveau n’en est déduit.

## Provenance

Tous les nouveaux essais, échecs inclus, ont un snapshot source, journal et
JSON de commande/empreinte. L’audit nouveau utilise une liste explicite de
onze sources. L’ancien générateur dynamique PB est contrôlé sur son
instantané G028 : le relancer contre les nouvelles sources mélangerait les
lots. Le prochain certificat préserve310 objets et466 entrées G028, puis
recompile seulement l’extension. Il ne sera pas décrit comme une nouvelle
recompilation intégrale de tous les anciens modules.

Aucun texte primaire extérieur supplémentaire n’a été consulté. Les outils
classiques sont attribués ; l’antériorité reste non établie. Tout est local,
sans commit, réseau, publication ni mémoire opérationnelle ajoutée.
