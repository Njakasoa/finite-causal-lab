# Après la séparation des niveaux — résidu central et stabilité

## Frontière après le rejeu validation_013

La stabilité structurelle uniforme est compilée pour tous les tenseurs proches : centralité, équilibre individuel, permutations canoniques et famille finie commune de profils de première couche. Restent Taylor, hessienne, limites singulières, extraction compacte, faisabilité limite, récupération et limite tensorielle complète. La minoration des cellules n’est pas une conclusion générale de stabilité. Le plan antérieur reste ci-dessous.

## Frontière après le rejeu validation_012

La normalisation indépendante, l’absence uniforme de mélange entre niveaux, les groupes initiaux construits six/dix et leurs sommes de degrés sont compilés. Les couches extérieures sont exclues pour tous les tenseurs entiers proches au-delà d’un seuil commun. Cette centralité porte sur les groupes dérivés. Restent alignement canonique, équilibre individuel, profils de première couche bornés, Taylor, extraction, récupération et limite complète. Le plan antérieur reste ci-dessous.

Plan non compilé, à appliquer seulement après la séparation bas/haut et
l’exclusion des cellules extérieures. Aucun nouveau théorème validé ici.

## Éviter une hypothèse circulaire

Les identités `stationary_central_margin` et
`evaluate_central_reference` actuellement compilées prennent des marges
individuellement équilibrées comme hypothèse. Elles ne suffisent donc pas
à prouver cet équilibre pour tous les tenseurs proches. À ce stade il faut
utiliser les sommes de degrés par groupe, que l’absence de mélange doit
fournir, puis établir des variantes des identités sans équilibre individuel.

Pour un tenseur central, des niveaux σ_i∈{0,1}, un degré total D_i et
un degré de première couche F_i, la marge pondérée vaut
(t F_i+t²(D_i−F_i))/(6+10t³). En soustrayant la valeur stationnaire
idéale, le résidu normalisé attendu est

  ρ_i = [t² e_i+(t−t²)δ_i]/t^(3σ_i),
  e_i=D_i−(q+σ_i), δ_i=F_i−relaxedDegree(q,σ_i).

Cette identité doit être démontrée avec toutes ses hypothèses. La valeur
du test de référence est λ_q seulement après le raccord des sommes de
groupes, de la centralité et du comptage des couches.

## Test polynomial à un mode autour d’une référence positive

Pour un profil unitaire positif y et Φ_A(y)=λ>0, poser
β_i=y_i³ et ρ_i=margin(weightedTensor A y)_i/β_i−λ.
Alors Σ_iβ_i=1 et Σ_iβ_iρ_i=0. Une perturbation d’un seul mode
p_i∝y_i(1+sρ_i) a, avant normalisation,

  numérateur = λ+sV,
  somme des cubes = 1+3s²V+s³T,
  V=Σ_iβ_iρ_i², T=Σ_iβ_iρ_i³.

Les autres modes restent les vecteurs indépendants y. Ne pas réutiliser
`oneModeProfile` tel quel : il impose deux modes uniformes, alors qu’ici
les deux modes fixes sont à deux niveaux.

Si |sρ_i|≤1/2, alors |s³T|≤s²V/2 et s²V≤1/4. Sous λs≤1/8,
la comparaison polynomiale donne le gain attendu ≥sV/2. Une voie est

  1+3s²V+s³T ≤ (1+2s²V)³,
  λ+sV ≥ (λ+sV/2)(1+2s²V).

Il faut démontrer les signes, les facteurs de normalisation et ces
comparaisons dans Lean. La masse16q+10 et une borne positive sur y
permettraient un choix commun s=1/(Cq), sans minoration des cellules
centrales de A. La proximité K/q³ donnerait alors V=O(q⁻²), puis
ρ_i=O(q⁻¹) puisque β_i est uniformément minorée.

## Forcer l’équilibre entier, puis borner δ

Les offsets totaux sont déjà bornés par une constante indépendante de q.
La non-négativité donne0≤F_i≤D_i, donc |δ_i|≤q+O(1).
Comme q(t_q−1)→45/128<1 et t_q→1, le terme(t−t²)δ_i ne peut finalement
compenser t² e_i lorsque l’entier e_i est non nul : sa taille limite
maximale est strictement inférieure à1, tandis que |t²e_i|≥1.
Le résidu ρ_i=O(q⁻¹) imposerait donc e_i=0 pour tous les labels.

Ensuite ρ_i=(t−t²)δ_i/t^(3σ_i). La minoration finale de q(t_q−1)>0
et la borne sur qρ_i donneraient δ_i borné. L’intégralité et la congruence
D6 conduiraient à une famille finie de profils de première couche.
Chaque étape, y compris le seuil uniforme sur tous les tenseurs proches,
reste à formaliser ; aucune conclusion structurelle n’est importée ici.
