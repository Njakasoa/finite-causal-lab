# Revue locale de construction — lissage fini

Revue de l’auteur des preuves, sans contre-revue indépendante revendiquée.
Les contrôles de compilation de développement passent ; le rejeu intégral
sous empreintes figées et l’audit des axiomes font foi pour le jalon final.

## Interface et quantificateurs

Le format reste16étiquettes et3modes indépendants. Les tenseurs entiers
sont des4096coefficients naturels, de masse16q+10. Le domaine relaxé impose
non-négativité, même masse et marges naturelles. La norme est celle de la
forme trilinéaire sur trois vecteurs non négatifs de somme des cubes1.
Les lemmes de lissage ne modifient aucune interface causale ou mémoire.
Le raccord causal demeure une obligation séparée, explicitement ouverte.

Un pas enregistre un mode, deux étiquettes et un écart naturel g. Le tenseur
est remplacé par (1−1/g)A+(1/g)σA, avec σ la transposition du mode choisi.
L’historique exige que g soit exactement la différence des degrés avant
ce pas et que cette différence soit au moins2. Chaque hypothèse de
faisabilité du tenseur final est déduite de l’opérateur enregistré.
Les mots de l’alphabet fini sur-couvrent les historiques réalisables ;
aucune faisabilité de tous les mots de cet alphabet n’est revendiquée.

## Terminaison quantitative

L’énergie réelle E_q(D)=Σ_ti(D_ti−q)² est définie pour tout q réel. Le
transfert diminue E_q de2(D_ti−D_tj−1), donc d’au moins2. Si les degrés
initiaux sont dans[q−N,q+N], la mesure initiale est au plus48N². La
non-négativité de l’énergie finale donne longueur≤24N². Les bornes sont
conservées par les transferts, donc2≤g≤2N à chaque pas. La soustraction
naturelle q−N, y compris q<N, est traitée dans les preuves ; q≥N n’est
pas une hypothèse ajoutée.

La relation terminante préexistante produit un historique et un tenseur
lissé effectif. Le compte final six bas/dix hauts dans chaque mode vient
de l’équilibre des degrés et de leur somme16q+10. Aucune catégorie bas/haut
initiale n’est supposée, ni aucun support central.

## Finitude commune

L’alphabet borné s’injecte dans
Fin3×Fin16×Fin16×Fin(2N+1). Les listes de longueur≤24N² sont finies.
Leurs opérateurs tensoriels et matrices sont des images d’un ensemble
fini. Pour chaque K≥0, la borne sur les offsets de marges totales déjà
compilée fournit un entier N commun, puis cette famille équilibre tous
les tenseurs entiers vérifiant ν(A)−λ_q≤K/q³, simultanément pour q≥6.
La famille est existentielle et exacte ; elle n’est pas issue d’une
énumération flottante ou d’une grille de tenseurs.

## Adjoint et orientation

Les pas agissent sur les tenseurs de gauche à droite, par fold-left.
L’adjoint agit sur les profils par fold-right. Les identités d’évaluation
sont démontrées pour tous les coefficients et profils réels, sans
positivité ou faisabilité supposée. La symétrie d’une transposition
justifie l’adjoint d’un pas ; la composition n’est pas supposée symétrique.

La ligne i de la matrice adjointe indexe la coordonnée de sortie du profil,
et la colonne j sa coordonnée d’entrée. Ainsi v_i=Σ_jP_ij y_j. Une ligne
qui mélange les niveaux de y porte le défaut cubique. Les descriptions
antérieures utilisant une colonne de la matrice tensorielle correspondent
à sa transposée : elles ne doivent pas inverser cette convention.

Les matrices de chaque mode sont non négatives, avec sommes de lignes et
de colonnes1. La finitude fournit η>0 commun à tous leurs coefficients
strictement positifs. Cela ne donne pas encore un seuil en q excluant
les mélanges entre niveaux.

## Défaut cubique et frontière

Pour Σ_iw_i=1, l’identité
Σ_iw_i x_i³−μ³=Σ_iw_i(x_i−μ)²(x_i+2μ), μ=Σ_iw_i x_i,
ne requiert aucun signe. Avec w_i≥0 et x_i≥b, le défaut est au moins
3b fois la variance. L’identité pairwise donne2Var=Σ_ijw_iw_j(x_i−x_j)².
En ne gardant qu’une paire ordonnée, la minoration compilée est
(3b/2)w_iw_j(x_i−x_j)². Ce coefficient est suffisant pour la suite, mais
n’est pas le coefficient3b proposé dans le plan antérieur.

Pour une matrice bistochastique, le défaut total des cubes est la somme
des défauts des lignes. Une ligne i mélangeant j,k donne une perte au
moins(3b/2)η²(y_j−y_k)² sous les hypothèses explicites y≥b≥0 et
P_ij,P_ik≥η≥0. Les théorèmes incluent b=0, les poids nuls et les indices
répétés ; une perte strictement positive exige les hypothèses strictes
appropriées. La contraction des cubes des profils non négatifs inclut
leurs coordonnées nulles. Aucune dérivée au bord n’est supposée.

## Test réel et frontière scientifique

Le test à deux niveaux du tenseur lissé donne directement une évaluation
au moins égale au quotient scalaire ; le maximum scalaire vaut le vrai
λ_q pour q≥6. L’adjoint ramène ce test au tenseur initial. Il ne s’agit
pas seulement d’une comparaison des normes oublieuse de l’opérateur.

Restent à compiler : la normalisation des profils transformés, le défaut
uniforme en1/q² des mélanges bas/haut, sa contradiction avec la proximité
en1/q³, puis centralité et équilibre individuels, profils de première
couche bornés, Taylor, extraction, récupération et limite complète.
PB global et CP D6 déjà clos restent distincts de ces obligations.
Les certificats historiques, manuscrit/PDF et audit d’antériorité sont
préservés ; aucune nouveauté historique n’est conclue.
