# Prochaine cible — exclusion uniforme des mélanges entre niveaux

## Frontière après le rejeu validation_013

La stabilité structurelle uniforme est compilée pour tous les tenseurs proches : centralité, équilibre individuel, permutations canoniques et famille finie commune de profils de première couche. Restent Taylor, hessienne, limites singulières, extraction compacte, faisabilité limite, récupération et limite tensorielle complète. La minoration des cellules n’est pas une conclusion générale de stabilité. Le plan antérieur reste ci-dessous.

## Frontière après le rejeu validation_012

La normalisation indépendante, l’absence uniforme de mélange entre niveaux, les groupes initiaux construits six/dix et leurs sommes de degrés sont compilés. Les couches extérieures sont exclues pour tous les tenseurs entiers proches au-delà d’un seuil commun. Cette centralité porte sur les groupes dérivés. Restent alignement canonique, équilibre individuel, profils de première couche bornés, Taylor, extraction, récupération et limite complète. Le plan antérieur reste ci-dessous.

Plan de preuve non compilé. Les mots de lissage, leur finitude, l’adjoint,
la bistochasticité, η>0 commun, le défaut cubique pondéré et le test
scalaire ramené au tenseur initial sont compilés en développement.
Leur validation finale est celle du prochain rapport de rejeu.

## Conventions à préserver

Les matrices P sont celles de l’adjoint sur les profils :
v_ti=Σ_jP_tij y_tj. Une ligne i mélange un bas et un haut si elle a un
coefficient positif sur une coordonnée de chaque niveau. Les produits
matriciels ne sont pas supposés symétriques. Les six/dix niveaux sont
déduits des marges finales, sans permutation finale imposée.

## Normalisation de trois profils indépendants

Prouver pour tout tenseur réel non négatif A et profil v≥0 :

  Φ_A(v)³ ≤ ν(A)³ ∏_t Σ_i(v_ti)³.

Si une somme de cubes est nulle, toutes les coordonnées du mode sont
nulles et l’évaluation est nulle. Sinon définir pour chaque mode sa
racine cubique positive c_t, normaliser par c_t et appliquer la définition
de la vraie norme. Prouver l’identité de l’évaluation normalisée et les
cubes, sans supposer un même facteur dans les trois modes. Le test
scalaire donne λ_q≤Φ_A(v). La non-négativité de A et de v donne les
signes nécessaires au passage aux cubes.

## Écart des deux niveaux

Poser u_q=1/c_q et v_q=t_q/c_q avec c_q³=6+10t_q³.
La limite t_q→1 et q(t_q−1)→45/128 sont compilées. Il faut raccorder
le normalisateur pour obtenir q(v_q−u_q)→(45/128)/16^(1/3)>0.
Une borne élémentaire suffit aussi : c_q≤4, t_q≤7/6, et q(t_q−1)
finalement≥45/256 donnent v_q−u_q≥45/(1024q). Les coordonnées
u_q,v_q sont uniformément positives (par exemple≥1/4, si c_q≤4).
Vérifier explicitement ces constantes avant de les employer.

## Perte et seuil uniforme

Pour toute matrice du fini, chaque coefficient positif est≥η>0. Une
ligne mélangeant les niveaux a une perte en cubes au moins
(3b/2)η²(v_q−u_q)², d’après StochasticCubicDefect. Les autres modes
ont somme de cubes≤1 et toutes ces sommes sont non négatives. Déduire
un défaut c/q² dans le produit, avec c>0 commun. Si les sommes de
cubes transformées sont positives, le test normalisé s’applique ; le
cas nul contredit déjà λ_q>0.

Combiner alors λ_q³≤ν(A)³(1−c/q²),
ν(A)≤λ_q+K/q³ et λ_q/q→1. Une preuve polynomiale peut éviter de
prendre la racine cubique de1−c/q² : pour q assez grand,
λ_q est entreq et2q, puis développer (λ_q+K/q³)³−λ_q³ et comparer
au terme soustrait c*ν(A)³/q², d’ordreq. Le coût de proximité en
cubes est d’ordre1/q ; la contradiction est donc uniforme.
Ne pas remplacer cette estimation par une hypothèse d’exclusion.

## Après l’exclusion

La bistochasticité et l’absence de mélange séparent les colonnes d’entrée
en six basses et dix hautes. Relier les sommes de degrés initiaux aux
sommes finales à l’aide des mêmes matrices. Prouver ensuite l’absence
de cellules extérieures par la perte entière du test scalaire, puis
l’équilibre individuel et la bornitude des profils de première couche.
Aucune de ces conclusions structurelles n’est encore formalisée.
