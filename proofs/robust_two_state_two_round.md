# Deux états, deux tours : tous les nombres de préparations

10 octobre 2026. Conséquence analytique du pont spectral de
`robust_two_round_spectrum.md`. Noyaux joints dépendant du temps, encodeur
commun E(s|i) compté dans l'initialisation, aucun aléa extérieur persistant.
Nouveauté non établie ; l'optimisation matricielle ci-dessous est élémentaire.

Soit s(n,2,2) la probabilité minimale optimale de reproduire i deux fois,
pour toutes les préparations i, avec le même E et le même simulateur.
L'erreur TV minimax est 1-s. Alors

`s(n,2,2)=1` si n<=2 ;
`s(2q,2,2)=1/q²` pour q>=1 ;
`s(2q+1,2,2)=4/(1+sqrt(1+4q²))²` pour q>=1.             (RS.1)

## Preuve

Le pont spectral réduit le problème à minimiser ||A||_2 parmi les matrices
entières non négatives2x2 de somme n. Pour n=2q, les vecteurs constants
donnent ||A||_2>=n/2=q, et A=qI atteint cette valeur.

Supposons n=2q+1, q>=1. La matrice

`A_0=[[1,q],[q,0]]`

a norme lambda_0=(1+sqrt(1+4q²))/2. Son carré vérifie

`lambda_0²=q²+1/2+(1/2)sqrt(1+4q²)<=q²+q+1`.

Si les sommes des deux lignes d'une matrice admissible ne sont pas q,q+1,
leur somme étant2q+1, elles sont au moins aussi déséquilibrées que q-1,q+2.
Appliquer A au vecteur unitaire (1,1)/sqrt2 donne

`||A||_2² >= [(q-1)²+(q+2)²]/2 = q²+q+5/2 >lambda_0²`.

Le même argument avec A transposée vaut pour les colonnes. Tout minimiseur
a donc ses sommes de lignes ET de colonnes égales à q,q+1, à permutation près.
Placer chaque somme q+1 en premier impose

`A=[[a,q+1-a],[q+1-a,a-1]]`, avec a entier,1<=a<=q+1.

Cette matrice est symétrique non négative, de trace2a-1>0. Sa norme est donc
sa plus grande valeur propre

`lambda(a)=(2a-1+sqrt(1+4(q+1-a)²))/2`.

Pour a réel dans[1,q+1],

`lambda'(a)=1-2(q+1-a)/sqrt(1+4(q+1-a)²)>0`.

Le minimum entier est atteint à a=1, ce qui donne A_0 et (RS.1). Les cas
n<=2 se réalisent par mémorisation exacte des labels.

## Construction des noyaux et comparaison

Pour n impair, distribuer les labels dans les trois cellules non vides
de A_0 : un label dans(0,0), q dans(0,1), q dans(1,0). La ligne donne
l'encodage initial et la colonne l'état après la première émission.
Soit u=(lambda_0,q), vecteur de Perron positif de A_0. Pour chaque label
de cellule(a,b), choisir à la première émission

`x_i=u_b/(lambda_0*u_a)`

et à la seconde, depuis l'état b,

`y_i=u_a/(lambda_0*u_b)`.

Les sommes sur chaque ligne/colonne valent un par A_0u=lambda_0u.
Tous les succès sont x_i*y_i=1/lambda_0². Les probabilités sont réelles ;
les approximants rationnels atteignent le même supremum par continuité.

Pour n=3, on retrouve(3-sqrt5)/2. Pour n=5, le succès vaut
`(9-sqrt17)/32`, contre1/9 avec mémoire latente fixe. Pour chaque n impair
>=3, lambda_0<q+1, donc le gain dynamique est strict. Pour n pair, la
mémoire fixe atteint déjà1/q². Le transfert modulaire conserve le même
encodeur et le même simulateur pour toutes les politiques adaptatives.
