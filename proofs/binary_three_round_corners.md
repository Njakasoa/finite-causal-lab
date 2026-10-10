# Trois tours binaires : exclusion quantitative des coins et optimum global

10 octobre 2026. Preuve analytique de la boucle douze. Les calculs de
concavité ont été recalculés indépendamment par les sous-agents construction
et contre-exemples. Aucune formalisation compilée, aucune nouveauté établie.
Les deux petits cas q=2,3 sont traités par des inégalités rationnelles
explicites, sans dépendance à une énumération ni à un programme.

## 1. Objet et résultat

Contrat robuste, interface modulaire et ordre action/observation tels que
fixés dans `binary_three_round_construction.md` : deux états persistants,
trois tours, un même encodeur et les mêmes noyaux pour toutes préparations
et politiques adaptatives, temps externe, aucun aléa partagé persistant
hors mémoire. Le nombre de préparations est n=2q+1, q>=1. La norme Lambda
est la norme multilinéaire l3 de BT.1 et le succès vaut Lambda^(-3).

**Théorème BC.1.** Un tenseur entier globalement optimal est

    A000=A111=0,
    A_(e_i)=a_i, A_(1-e_i)=a_i+1,
    sum a_i=q-1, avec les trois a_i équilibrés.             (BC.1)

Tout minimiseur possède les marges q,q+1 dans chaque mode et, après
orientation des plus grandes marges du côté1, les deux coins nuls.
Le lemme BI.1 de `binary_three_round_rigidity.md` impose aussi que tous
les triplets a_i minimisants soient équilibrés. Il y a donc UNE orbite
de calendriers optimaux sous permutations des modes et échanges des bits.
Cette classification des calendriers ne classe pas tous les noyaux
probabilistes qui peuvent les réaliser.

Cette valeur est donnée exactement par BT.4–8, l'unique racine positive
admissible de l'équation scalaire. Les n pairs, n=2q, donnent q^(-3) ;
n<=2 permet la reproduction exacte. Ainsi deux états et trois tours
sont résolus pour tout nombre de préparations.

## 2. Pourquoi un contrôle de l'arrondi est nécessaire

Le théorème BB.1 exclut déjà toute marge déséquilibrée. Orienter donc
chaque mode avec marges (q,q+1). Le tenseur relaxé C possède les six
cellules médianes de poids (q-1)/3 et (q+2)/3 ; noter lambda sa norme.
Son Perron diagonal est (u,v), u^3+v^3=1 et r=v/u>1. Il satisfait

    (q-1)+2(q+2)r-2(q-1)r^3-(q+2)r^4=0.                 (BC.2)

Pour tout concurrent de coins x=A000,y=A111, l'évaluation BT.12 donne

    Lambda(A)>=lambda+(r-1)^2*(x+r*y)/(1+r^3).           (BC.3)

Un coin entier occupé coûte donc au moins (r-1)^2/(1+r^3). Il faut
comparer ce coût à l'écart entre le candidat entier BC.1 et C.

## 3. Une inégalité quantitative de concavité, sur tout le domaine

Soit B le candidat BC.1. Poser h=floor((q-1)/3). Chacune de ses six
cellules médianes est de poids au moins h. Écrire les vecteurs de chaque
mode en coordonnées probabilistes : p_i est le cube de la coordonnée1,
et 1-p_i celui de la coordonnée0. La fonction à maximiser est

    F_B(p)=sum_e B_e prod_(i=1..3) p_(i,e_i)^(1/3),
    p_(i,1)=p_i, p_(i,0)=1-p_i.                         (BC.4)

C'est une fonction concave sur [0,1]^3. Au point diagonal p*=(v^3,v^3,v^3),
F_B(p*)=lambda puisque les écarts d'arrondi ont somme nulle.

Pour des nombres R_i dans [0,3], on dispose de l'inégalité uniforme

    (R1+R2+R3)/3-(R1 R2 R3)^(1/3)
       >= (1/6) sum_(i<j)(sqrt(R_i)-sqrt(R_j))^2
       >= (1/72) sum_(i<j)(R_i-R_j)^2.                 (BC.5)

La première étape revient à AM–GM sur sqrt(R1R2),sqrt(R1R3),sqrt(R2R3).
La seconde utilise (sqrt(R_i)+sqrt(R_j))^2<=12 ; si les deux termes
sont nuls, l'inégalité correspondante est immédiate. Il n'y a pas de
division par un maximum éventuellement nul.

L'unique racine BC.2 vérifie 1<r<=2^(1/3) : le polynôme est positif en1
et vaut -3(q-1)<=0 en 2^(1/3). Donc u^3,v^3>=1/3. Pour chaque cellule,
appliquer BC.5 aux ratios R_i=p_(i,e_i)/p*_(i,e_i), qui appartiennent
bien à [0,3]. La différence entre la tangente de F_B au point p* et
F_B(p) est exactement la somme des écarts arithmético-géométriques,
pondérés par B_e prod_i(p*_(i,e_i))^(1/3). Ce dernier produit vaut au
moins1/3. En notant Delta_i=p_i-v^3, on obtient

    F_B(p*)+grad F_B(p*) dot Delta-F_B(p)
       >= (h/216) Q(Delta),                           (BC.6)

avec

    Q=sum_(six cellules e) sum_(i<j)
        (Delta_(i,e_i)/p*_(i,e_i)-Delta_(j,e_j)/p*_(j,e_j))^2,
    Delta_(i,1)=Delta_i, Delta_(i,0)=-Delta_i.

Poser s=1/u^3,t=1/v^3. La matrice de Q a diagonale 6(s^2+t^2) et
coefficients hors diagonale -(s^2+t^2)+4st. En effet, pour chaque paire
de modes, les motifs00 et11 apparaissent une fois, et01 et10 deux fois.
Ses valeurs propres sont

    4(s+t)^2,             7(s^2+t^2)-4st (multiplicité2).

Comme s+t=st=1/(u^3 v^3)>=4, elles sont au moins64 et40 respectivement.
Ainsi, pour tous p, y compris au bord,

    F_B(p)<=lambda+g dot Delta-(5h/27)||Delta||_2^2,
    g=grad F_B(p*).                                   (BC.7)

## 4. L'écart entier est plus petit que le coût d'un coin

Poser delta_i=a_i-(q-1)/3. La contribution du relaxé au gradient est
nulle. En différentiant BC.4 par rapport à la probabilité du bit1,

    g_i=-delta_i*(r-1)*(r+r^(-2))/3.                    (BC.8)

Dans les deux classes obstructives, sum delta_i^2=2/3 ; dans la classe
q congrue à1 modulo3, tous les delta_i sont nuls. Pour h>0, maximiser le
quadratique BC.7 sur tout R^3 donne donc, dans tous les cas,

    Lambda(B)-lambda
      <= (r-1)^2*(r+r^(-2))^2/(10h).                  (BC.9)

Sur 1<=r<=2^(1/3), la fonction r+r^(-2) décroît et vaut au plus2.
Pour q>=4, on a en outre r<9/8 : le polynôme BC.2, évalué en9/8 pour
q=4, vaut -6774/4096 ; son coefficient en q est

    1+2r-2r^3-r^4=-(r-1)(r+1)^3<0.

Il reste donc négatif en9/8 pour tout q>=4. Comme h>=1,

    Lambda(B)-lambda <= (2/5)*(r-1)^2
        < (512/1241)*(r-1)^2
        <= (r-1)^2/(1+r^3).                          (BC.10)

Le milieu est strict puisque 2*1241<5*512. Comparer BC.10 et BC.3 :
aucun tenseur à coin occupé ne peut minimiser, pour aucun q>=4.
La démonstration couvre tous les noyaux via la réduction préalable ;
aucune grille ni hypothèse sur la forme des concurrents n'intervient.

## 5. Petits paramètres et assemblage du théorème

Pour q=1, la relaxation BR.1 est entière et son cas d'égalité impose
BC.1. Pour q=2,3, la section8 de `binary_three_round_construction.md`
fournit une preuve courte par évaluation diagonale et poids rationnels.
Pour q=2, tout coin impose Lambda>=876/341, dont le cube dépasse1000/59 ;
le candidat a succès strictement supérieur à59/1000. Pour q=3, les bornes
correspondantes sont Lambda>=4400/1241 et succès candidat>9/400, avec
(4400/1241)^3>400/9. Toutes les fractions et comparaisons sont écrites
explicitement. Les certificats exhaustifs antérieurs sont des contrôles
supplémentaires, et ne sont plus nécessaires à la preuve globale.

Pour q>=4, BB.1 puis BC.10 forcent les marges équilibrées et les coins
nuls. BT.11 réduit alors tout concurrent à la famille BT.2. L'équilibrage
entier par convexité et permutations (BT.1) fournit BC.1. Enfin BT.4–8
calcule exactement sa valeur et BT.§7 donne les probabilités réalisatrices.
Le transfert strict BI.1 exclut tout triplet non équilibré parmi les
minimiseurs et termine la classification. Cela achève la preuve analytique
globale, petits paramètres inclus.

## 6. Portée scientifique

Le lissage bistochastique, la concavité des moyennes géométriques,
Perron–Frobenius et la norme spectrale à calendrier fixé sont des outils
connus et attribués dans `../literature/round12.md`. Le contenu précis à
comparer aux antécédents est l'optimisation entière globale, avec exclusion
des marges et coins, et son transfert au contrat robuste. Les recherches
bornées ne permettent ni une priorité certaine ni l'annonce d'une percée
majeure. Ce résultat à trois tours n'est pas un théorème à tous horizons.


## 7. Cas pairs et nombre de tenseurs impairs étiquetés

Pour n=2q, q>=1, une marge non équilibrée impose par BB.3 une norme
strictement supérieure à q. Inversement, si chaque marge vaut q, Collatz
au vecteur dont les six coordonnées valent1 donne une norme au plus q ;
les vecteurs constants normalisés donnent au moins q. Tous les minimiseurs
pairs sont donc exactement les tenseurs entiers dont les six marges valent q.
Ils peuvent appartenir à plusieurs orbites. Cela inclut n=2 ; n=1 donne
un seul label, reproduit exactement.

Pour n impair, les plus grandes marges fixent une orientation unique de
chaque mode. Le triplet équilibré a une seule permutation distincte si
q≡1 mod3, et trois sinon. Les huit échanges indépendants des bits donnent
donc exactement8 tenseurs minimaux étiquetés dans la première classe et24
dans les deux autres. Les labels à l'intérieur des cellules ne sont pas
comptés par ce nombre, ni les différentes réalisations probabilistes.
