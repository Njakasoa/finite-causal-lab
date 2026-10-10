# Réduction des profils par équilibrage des blocs

Boucle22. Preuve analytique relue par root et Sol6.1Max ; pas de nouveauté établie,
aucune formalisation compilée. Contrat IG inchangé : encodeur/transducteur
communs à toutes préparations et politiques adaptatives, action avant
observation, m états persistants, temps externe, aucune graine extérieure.

## BR.1 — Valeur convexe et symétrique

Fixer m,T,r et P,L_B,U de IG. Pour delta dans U, poser

    F(delta)=min_(B∈P) E(B,delta),
    E(B,delta)=sup_(x∈U) [2 delta·x−x'L_B x].

L'énergie étendue traite aussi les noyaux singuliers. Le supremum de formes
affines en (B,delta) est convexe et semi-continu inférieur. P est compact,
donc le minimum est atteint dès que F est fini ; l'infimum partiel d'une
fonction conjointement convexe sur un ensemble convexe est convexe. Hors
T2,r=m/2, le B0 d'IG est défini positif sur U, assurant F fini partout sur U.
Le cas exceptionnel a coefficient global nul et peut être traité séparément.

Toute permutation des états préservant les types, indépendamment dans chaque
mode, agit sur P et conjugue L_B. Donc F est invariant sous ce groupe. Pour
une combinaison convexe de tels réarrangements de delta, Jensen donne

    F(sum_g theta_g g delta)<=F(delta).                 (BR.1)

Ces mélanges sont des opérations sur les tenseurs limites et les profils ;
ils n'ajoutent aucune mémoire aléatoire au modèle opérationnel.

## BR.2 — Équilibrage entier sans hypothèse de profil minimal

Fixer q dans une classe et un profil central réalisable. Dans chaque bloc
(mode,type), les degrés de couche inférieure sont des entiers d_i, et d*_i
est constant. Si d_i>=d_j+2, remplacer (d_i,d_j) par (d_i−1,d_j+1).
Le nouveau vecteur de profil est la combinaison

    delta'=(1−theta)delta+theta (ij)delta,
    theta=1/(d_i−d_j) ∈ (0,1/2].                      (BR.2)

La permutation (ij) conserve le type et le mode ; BR.1 diminue F. Le carré
de la norme diminue de2(d_i−d_j−1)>0. Les bornes entières 0<=d<=q+sigma
sont conservées. Les sommes par mode et hautes ne changent pas ; CP assure
la faisabilité du profil modifié. Répéter finit après un nombre fini d'étapes,
car la somme entière des d_i² décroît. On obtient dans chaque bloc des degrés
qui diffèrent d'au plus1, sans augmenter F ni ||delta||².

Ainsi le minimum IG sur D_s est atteint par un profil équilibré à l'intérieur
de CHAQUE bloc. Il n'est PAS prouvé que les degrés soient les deux voisins
de d* : leurs deux valeurs sont les voisins de la MOYENNE DU BLOC, qui peut
différer de d*. Aucune égalisation entre modes n'est déduite de BR.2.

## BR.3 — Paramétrisation par T entiers et rayon explicite

Pour un q fixé, noter H_t la somme des degrés hauts de couche inférieure
dans le mode t. Alors

    somme_t H_t=ka,
    somme degrés bas dans mode t = a−H_t.

À permutations internes près, le profil équilibré est entièrement déterminé
par ces T entiers : r degrés voisins de H_t/r et l degrés voisins de
(a−H_t)/l. Poser z_t=H_t−r d*_H(q). Alors somme_t z_t=0, et Cauchy donne

    ||delta||² >= (1/r+1/l) somme_t z_t²
               =m/(lr) somme_t z_t².                 (BR.3)

On peut donc restreindre IG à

    z_t∈Z−r d*_H(q), somme_t z_t=0,
    somme_t z_t²<=lrR/m,

puis vérifier CP et la vraie norme du profil reconstruit. Les permutations
des modes permettent de trier z_1<=...<=z_T. Cette réduction exacte élimine
l'énumération des mT degrés au profit d'un réseau de dimension T−1. Elle
ne garantit pas une complexité polynomiale en T ni une petite borne R.

Le choix du q de référence n'introduit pas une nouvelle restriction : si
q augmente de P_deg, chaque d*_type augmente d'un entier. H_t se translate
donc de r fois cet entier et z_t, les écarts équilibrés et leurs multiplicités
restent inchangés. Les contraintes persistantes de CP doivent être conservées.
Le facteur c²/(2m) transforme min F en la constante IG habituelle.

## BR.4 — Limites

La convexité conjointe de la fonction matricielle inverse et les équilibrages
par mélanges de permutations sont des outils classiques ; antériorité à
vérifier précisément. BR réduit la liste des profils, mais ne prouve ni
l'optimalité de la norme minimale, ni l'optimalité d'une face de variance,
ni la rationalité du minimum d'énergie. Ces trois questions sont distinctes.

## BR.6 — Limite de l’argument de symétrie

Si deux profils delta,eta de même norme euclidienne ne sont pas dans la même
orbite du groupe fini G des permutations autorisées, eta n’appartient pas
à conv(G delta). Une combinaison de vecteurs de même norme ne conserve
cette norme que si tous ses termes positifs sont égaux. Plus explicitement,
la fonction convexe G-invariante phi(x)=max_(g∈G) eta·g x satisfait
phi(eta)=||eta||² et phi(delta)<||eta||², par Cauchy–Schwarz strict.
La fonction construite en échangeant eta et delta donne l’ordre contraire.
Donc convexité et invariance seules ne comparent pas les profils minimaux
non équivalents. Cela ne décide pas leur comparaison pour l’énergie IG.
Observation issue de la revue Claude, vérifiée ici directement.

L’équilibrage et l’infimum partiel utilisent des outils classiques de
majorisation et convexité ; voir l’audit dans ../literature/round22.md.
