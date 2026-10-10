# Matrices entières de somme fixée : compression et trois états

10 octobre 2026. On pose, pour n,m entiers positifs,

`M(n,m) = min{ ||A||_2 : A dans Z_+^(m x m), somme A_ij=n }`.

La norme est la norme opérateur euclidienne, donc la plus grande valeur
singulière. Dans le contrat à encodeur commun et sans graine persistante
extérieure de `preparation_robust_encoding.md`, le succès robuste à deux
tours est exactement `s(n,m,2)=M(n,m)^(-2)` ; voir
`robust_two_round_spectrum.md`. Les noyaux peuvent dépendre du temps.

Ce fichier détermine M(n,3) pour tout n positif, donne un relâché général
à marges équilibrées et réfute une forme matricielle trop restrictive.
Il ne résout pas toutes les dimensions m. La compression de Rayleigh et les
quotients équitables sont classiques ; voir Cioabă–Gupta–Marques,
[On the minimum spectral radius of connected graphs of given order and size](https://arxiv.org/pdf/2405.15046v2),
théorèmes 2.7–2.8, page 3. Leur article porte sur les graphes simples ;
la preuve autonome ci-dessous autorise les multiplicités et les matrices
non symétriques. Aucune priorité scientifique n'est affirmée.

**Complément d'antériorité, huitième boucle.** Les deux familles équitables
quadratiques et la borne du quotient global découlent aussi directement
de Ben-Shimon–Eisner–Hoory2026, théorèmes1.4–1.5, avec réalisation entière.
Les deux familles cubiques ci-dessous traitent les cas où cette relaxation
n'est pas atteinte. Voir `literature/round8.md` et
`dimension_general_extrema.md` pour le transfert et les attributions.

## 1. Relâché exact lorsque les deux marges sont équilibrées

Écrire `n=mq+r`, avec `q>=1`, `0<r<m`, et poser

`s=m-r`, `H=q+1`, `L=q`, `a_*=max(0,H-sL/r)`.

Supposons que les sommes des lignes ET celles des colonnes de A soient
H répété r fois et L répété s fois. Alors

`||A||_2 >= lambda_max Q(a_*)`,                              (IME.1)

où

```text
        [ a                   sqrt(r/s)(H-a)       ]
Q(a) =  [                                         ].
        [ sqrt(r/s)(H-a)       L-(r/s)(H-a)         ]
```

La borne est atteinte par une matrice réelle non négative ayant ces
marges. Elle ne suppose pas que A soit symétrique.

**Preuve.** Des permutations indépendantes des lignes et des colonnes
placent les r grandes marges en premier. Les deux vecteurs de marges
coïncident alors. La matrice `B=(A+A^t)/2` conserve ces marges, est
symétrique non négative et vérifie `||B||_2<=||A||_2`. Pour une matrice
symétrique non négative, la norme est sa plus grande valeur propre.

Comprimer B sur les indicatrices normalisées des deux groupes. Si a est
la somme moyenne du bloc haut–haut par ligne haute, la compression est
exactement Q(a). La non-négativité impose `a>=0` et
`L-(r/s)(H-a)>=0`, donc `a>=a_*`. Le principe de Rayleigh donne
`||B||_2>=lambda_max Q(a)`. Or

`Q(a)-Q(a_*)=(a-a_*) w w^t`, avec `w=(1,-sqrt(r/s))`.

Cette différence est positive semi-définie, d'où (IME.1).

Pour atteindre la borne sur les réels, prendre les blocs constants :
valeur `a_*/r` dans haut–haut, `(H-a_*)/s` dans les deux blocs croisés,
et `[L-(r/s)(H-a_*)]/s` dans bas–bas. Ces blocs ont les marges voulues.
Le sous-espace des vecteurs constants sur chaque groupe porte le vecteur
de Perron : son quotient est Q(a_*), donc sa norme est exactement la
borne. La restriction d'intégralité peut empêcher cette réalisation. □

Ce lemme ne dit pas que les marges d'un minimiseur entier sont toujours
équilibrées. Les sections suivantes établissent cette propriété dans
les cas auxquels elles s'appliquent.

## 2. Exclure les marges non équilibrées pour trois états

Pour toute matrice A de taille 3, si d est son vecteur de sommes de lignes,
appliquer A au vecteur `(1,1,1)/sqrt(3)` donne

`||A||_2^2 >= (d_1^2+d_2^2+d_3^2)/3`.                      (IME.2)

La même borne vaut pour les sommes des colonnes, en utilisant A transposée.
Par déplacement d'une unité du plus grand entier vers le plus petit,
la somme des carrés d'un triplet entier de somme fixée est minimale
exactement lorsque ses entrées diffèrent d'au plus un. De plus, la somme
des carrés a la même parité que la somme des entrées. Tout triplet non
équilibré dépasse donc le minimum d'au moins deux unités.

Ainsi, si n=3q+1 et si l'une des deux marges n'est pas équilibrée,

`||A||_2^2 >= q^2+2q/3+1`.                                (IME.3)

Si n=3q+2, dans la même situation,

`||A||_2^2 >= q^2+4q/3+4/3`.                              (IME.4)

Ces seuils sont les valeurs obtenues respectivement avec les triplets
`(q+1,q+1,q-1)` et `(q+2,q,q)`.

## 3. Première famille : n=3q+1, q impair

Pour tout q impair positif,

`M(3q+1,3) = (q-1+sqrt(9q^2+14q+9))/4 =: lambda_1(q)`.     (IME.5)

Si `q=2h+1`, un minimiseur est

```text
       [ 0     h+1   h+1 ]
A_1 =  [ h+1   0     h   ].
       [ h+1   h     0   ]
```

**Preuve.** Ses marges sont `(q+1,q,q)`. La partition premier indice /
deux derniers indices est équitable, avec compression

```text
Q_1 = [ 0               (q+1)/sqrt(2) ]
      [ (q+1)/sqrt(2)   (q-1)/2       ].
```

Sa plus grande valeur propre est lambda_1(q). Un vecteur propre positif
du quotient se relève en un vecteur propre positif de A_1, ce qui
prouve que `||A_1||_2=lambda_1(q)`, même lorsque h=0.

Pour exclure les marges non équilibrées, poser `delta=lambda_1(q)-q`.
L'équation caractéristique donne

`q(3delta-1)+2delta^2+delta-1=0`.

Le membre de gauche est strictement croissant pour delta>=0 et négatif
en delta=1/3 ; ainsi delta>1/3. En réarrangeant la même identité,

`lambda_1(q)^2 = q^2+2q/3+(2-2delta-delta^2)/3`

`                 < q^2+2q/3+1`.

La borne (IME.3) exclut donc toute marge non équilibrée pour un minimiseur.
Pour des marges équilibrées, (IME.1) avec r=1,s=2,a_*=0 donne précisément
le quotient Q_1 et la borne lambda_1(q). A_1 l'atteint. □

Exemples : n=4 donne M=sqrt(2) ; n=10 donne
`M=(1+sqrt(33))/2`, donc `M^2=(17+sqrt(33))/2`.

## 4. Seconde famille : n=3q+2, q pair

Pour tout q pair positif,

`M(3q+2,3) = (q+2+sqrt(9q^2+4q+4))/4 =: lambda_2(q)`.       (IME.6)

Si `q=2h`, un minimiseur est

```text
       [ 0     h+1   h ]
A_2 =  [ h+1   0     h ].
       [ h     h     0 ]
```

**Preuve.** Ses marges sont `(q+1,q+1,q)`. Le quotient équitable entre
les deux premiers indices et le dernier est

```text
Q_2 = [ q/2+1       q/sqrt(2) ]
      [ q/sqrt(2)   0         ],
```

de norme lambda_2(q), qui est aussi celle de A_2. Ici `r=2,s=1` et
`a_*=q/2+1` dans (IME.1).

Poser `delta=lambda_2(q)-q`. Son équation est

`q(3delta-2)+2delta^2-2delta=0`.

Le membre de gauche est strictement croissant pour delta>=2/3, négatif
en 2/3 et positif en 1. Ainsi `2/3<delta<1`, et

`lambda_2(q)^2=q^2+4q/3+(4delta-delta^2)/3`

`                 <q^2+4q/3+1<q^2+4q/3+4/3`.

La borne (IME.4) impose les deux marges équilibrées à tout minimiseur.
Le lemme de compression donne alors lambda_2(q), atteinte par A_2. □

Exemples : n=8 donne `M=1+sqrt(3)`, donc `M^2=4+2sqrt(3)` ;
n=14 donne `M=(3+sqrt(41))/2`.

Pour n=3q, la borne générale `||A||_2>=n/3` et la matrice qI donnent
`M(3q,3)=q`. Les cas n<=3 ont succès robuste un.

## 5. Les deux autres parités : polynômes cubiques exacts

Les mêmes outils, avec un argument de Perron tenant compte de l'intégralité,
résolvent les deux parités qui ne réalisent pas le quotient réel optimal.

**Première parité.** Si `n=3q+1`, `q=2h`, `h>=1`, alors M(n,3) est la
plus grande racine de

`p_h(z)=z^3-z^2-(3h^2+2)z-(2h^3-h^2-4h-1)`.                (IME.7)

Un minimiseur, unique à permutations indépendantes des lignes et colonnes
près, est

```text
       [ 0     h+1   h   ]
C_1 =  [ h+1   0     h-1 ].
       [ h     h-1   1   ]
```

**Seconde parité.** Si `n=3q+2`, `q=2h+1`, `h>=1`, alors M(n,3) est la
plus grande racine de

`p_h(z)=z^3-z^2-(3h^2+4h+2)z-(2h^3+3h^2-1)`.                (IME.8)

Un minimiseur, unique à ces mêmes permutations près, est

```text
       [ 0     h+1   h   ]
C_2 =  [ h+1   0     h+1 ].
       [ h     h+1   1   ]
```

Le cas h=0 de la seconde formule, n=5, a la même matrice C_2 et le même
polynôme ; sa valeur `M(5,3)=2cos(pi/7)` suit également du théorème des
chemins dans `robust_two_round_spectrum.md`.

### 5.1. Première parité : imposer a=0

La matrice C_1 est symétrique non négative et connexe. Soit lambda sa
valeur propre de Perron, donc sa norme, et p_h son polynôme caractéristique
(IME.7). La borne constante donne `lambda>=q+1/3>q`.

Pour des marges équilibrées `(q+1,q,q)`, placer le singleton de grande
marge en premier et poser `a=A_11`. La compression de la section 1 est

```text
Q(a) = [ a                (q+1-a)/sqrt(2) ]
       [ (q+1-a)/sqrt(2)  (q-1+a)/2       ].
```

Au point a=1, sa plus grande valeur propre est

`beta=(q+2+sqrt(9q^2-4q+4))/4`.

Avec `delta=beta-q`, son équation devient

`(3q/2-1)delta+delta^2=q/2`.

Elle implique `1/3<delta<1/2` pour q>=2. En conséquence,

`beta^2=q^2+2q/3+(4delta-delta^2)/3 < q^2+2q/3+1`.         (IME.9)

Le polynôme p_h est strictement croissant sur `[q,+infini)` :
`p_h'(q)=9h^2-4h-2>0`, et sa dérivée y croît. Réduire p_h(beta) avec
`beta^2-(h+1)beta-2h^2+h=0` donne

`p_h(beta)=4h+1-2beta>0`,

puisque `beta<q+1/2=2h+1/2`. Comme p_h(lambda)=0 et lambda>q,
on a `lambda<beta`. Le témoin C_1 et (IME.9) excluent donc toute marge
non équilibrée par (IME.3). Une fois les marges équilibrées, a>=1 impose
`||A||_2>=beta>lambda`, par monotonie de la compression. Ainsi tout
minimiseur a ses marges équilibrées et a=0.

### 5.2. Seconde parité : imposer a=0

Les marges de C_2 sont `(q,q+1,q+1)`. Ici on place le singleton de PETITE
marge en premier, et on définit de nouveau a comme sa case diagonale.
La compression est

```text
Q(a) = [ a                (q-a)/sqrt(2) ]
       [ (q-a)/sqrt(2)    (q+2+a)/2     ].
```

Sa différence Q(a)-Q(1) est encore positive semi-définie si a>=1.
À a=1, la plus grande valeur propre vaut

`beta=(q+5+sqrt(9q^2-14q+9))/4`.

Pour q>=3, `delta=beta-q` satisfait

`(3q-5)delta+2delta^2-2q+2=0`, avec `2/3<delta<3/4`.

Par suite,

`beta^2=q^2+4q/3+(-4+10delta-delta^2)/3`

`      <q^2+4q/3+4/3`.                                    (IME.10)

Soit lambda la norme de C_2 ; elle est sa valeur propre de Perron,
et `lambda>=q+2/3>q`. Son polynôme (IME.8) est strictement croissant
sur `[q,+infini)` : `p_h'(q)=9h^2+4h-1>0` pour h>=1. La réduction
avec `beta^2-(h+3)beta-2h^2+h+2=0` donne

`p_h(beta)=2beta-4h-3=2delta-1>0`.

Donc lambda<beta. Comme précédemment, (IME.10) puis la compression
excluent respectivement les marges non équilibrées et a>=1.

### 5.3. À a=0, l'intégralité et Perron fixent toute la matrice

Dans les deux parités, la somme de la ligne singleton est 2h+1. Après
permutation indépendante des deux colonnes restantes et des deux lignes
restantes, ses deux cases sont `h+1+x,h-x` et celles de la colonne
singleton sont `h+1+y,h-y`, avec x,y entiers non négatifs. Poser d égal
à la première case du bloc bas–bas. Les contraintes de marges déterminent
toutes les autres cases. Si C désigne respectivement C_1 ou C_2,

`(A+A^t)/2 = C + ((x+y)/2)D + dL`,                          (IME.11)

avec d>=0 et

```text
D = [  0   1  -1 ]             L = [ 0   0   0 ]
    [  1   0  -1 ]                 [ 0   1  -1 ].
    [ -1  -1   2 ]                 [ 0  -1   1 ]
```

Soit v=(v_0,v_1,v_2)>0 un vecteur de Perron de C, de valeur lambda.
Pour C_1, les différences de ses équations propres donnent

`(lambda+h+1)(v_0-v_1)=v_2>0`,
`(lambda+h-1)(v_1-v_2)=v_0-v_2`.

En remplaçant `v_0-v_2=(v_0-v_1)+(v_1-v_2)` dans la seconde, on obtient
`(lambda+h-2)(v_1-v_2)=v_0-v_1>0`. Le coefficient est positif puisque
lambda>2h et h>=1. Ainsi `v_0>v_1>v_2`.

Pour C_2, les mêmes différences donnent

`(lambda+h+1)(v_0-v_1)=-v_2<0`,
`(lambda+h+1)(v_1-v_2)=v_0-v_2`.

La seconde équivaut à `(lambda+h)(v_1-v_2)=v_0-v_1<0` ; ainsi
`v_0<v_1<v_2`.

Dans les deux cas,

`v^t D v=2(v_0-v_2)(v_1-v_2)>0`,
`v^t L v=(v_1-v_2)^2>0`.

Appliquer la forme quadratique à (IME.11) montre que
`||A||_2>=v^t A v/(v^t v)>=lambda`, avec inégalité stricte dès que
x+y>0 ou d>0. Tout minimiseur est donc C lui-même après les permutations
déjà effectuées. Cela établit les deux formules et l'unicité annoncée. □

Avec les familles quadratiques, le cas divisible et les petits cas,
cette preuve détermine M(n,3) pour TOUT n positif. Les racines cubiques
sont un énoncé exact ; aucun ajustement numérique n'entre dans la preuve.

## 6. Sept labels : certificat court et unique orbite

Pour n=7,m=3, soit z_* la plus grande racine de

`p(z)=z^3-11z^2+33z-16`.

Alors `M(7,3)^2=z_*`, et tout minimiseur est obtenu par permutations
indépendantes des lignes et des colonnes de

```text
       [ 0  2  1 ]             [ 5  0  1 ]
A_0 =  [ 2  0  0 ],   A_0^t A_0 = [ 0  4  2 ].
       [ 1  0  1 ]             [ 1  2  2 ]
```

**Preuve.** Le polynôme caractéristique du Gram affiché est p.
Pour `x=23/4`, les trois mineurs principaux dominants de
`xI-A_0^t A_0` sont `3/4`, `21/16`, `11/64`. Ils sont positifs.
Le critère de Sylvester donne donc

`||A_0||_2^2<23/4<3+2sqrt(2)<19/3`.

La dernière borne de marge est (IME.3) à q=2. Tout minimiseur doit
ainsi avoir les deux marges `(3,2,2)`. Aligner la grande ligne et la
grande colonne en première position et poser `a=A_11`.
Dans la compression de la section 1,

```text
Q(a) = [ a                (3-a)/sqrt(2) ]
       [ (3-a)/sqrt(2)    (1+a)/2       ].
```

Si a>=1, la monotonie positive semi-définie démontrée plus haut donne
`||A||_2>=lambda_max Q(1)=1+sqrt(2)`, contradiction avec le témoin A_0.
Donc a=0.

Écrire la première ligne `(0,b,3-b)`. Chaque colonne basse a somme 2,
donc `b` est 1 ou 2. De même la première colonne est `(0,c,3-c)^t`
avec c égal à 1 ou 2. Des permutations indépendantes des deux indices
bas fixent b=c=2. La deuxième ligne et la deuxième colonne ont alors
déjà leur masse totale 2 ; toutes leurs autres cases sont nulles.
La dernière case vaut nécessairement 1. On obtient exactement A_0.
L'existence d'un minimiseur parmi le nombre fini de matrices admissibles
conclut l'optimalité et l'unicité à ces permutations près. □

Cette preuve est analytique ; elle n'utilise pas l'exhaustivité d'une
énumération numérique. À titre indicatif, `z_*` vaut environ 5,71871.

## 7. Une forme qP+reste est trop restrictive

Une proposition tentante serait de chercher seulement des matrices
`A=qP+R`, où P est une matrice de permutation, R est entière non négative
et `somme R=r`, lorsque n=mq+r. Elle est fausse dès n=7,m=3.

Ici q=2,r=1. Si l'unique unité de R rencontre le support de P, la norme
vaut 3. Sinon, après permutations indépendantes, la partie non triviale
est `[[2,1],[0,2]]`. Sa norme est `(1+sqrt(17))/2` ; le troisième bloc
scalaire vaut 2. Pourtant

```text
B = [ 1  1  1 ]
    [ 1  1  0 ]
    [ 1  0  1 ]
```

a pour norme `1+sqrt(2)<(1+sqrt(17))/2`, comme le montre son vecteur de
Perron `(sqrt(2),1,1)`. Ce témoin, qui n'est lui-même pas optimal, suffit
à réfuter la restriction. Les marges de B sont équilibrées ; ce constat
ne réfute donc pas une conjecture distincte sur l'équilibre des marges.

## 8. Portée et limites

Les familles (IME.5)–(IME.6) exploitent une réalisation entière d'un
relâché réel exact ; les familles cubiques utilisent la positivité d'une
forme de Rayleigh sur les perturbations entières restantes. L'équilibre
des deux marges est démontré pour tous les cas non triviaux m=3 traités
ici, mais n'est pas extrapolé à m>=4. La classification des matrices
optimales est complète dans les deux familles cubiques pour h>=1 ;
elle ne l'est pas dans les familles quadratiques. Le cas n=8 admet
notamment des réalisations équitables de formes différentes.

Pour m général, le quotient de la section 1 reste conditionnel aux
marges équilibrées. L'intégralité peut empêcher l'égalité et requiert
alors un argument supplémentaire. Aucun résultat d'énumération seul
n'est transformé en assertion générale.

Les probabilités réalisant `M(n,m)^(-2)` se reconstruisent par les
vecteurs singuliers comme dans `robust_two_round_spectrum.md`. Elles
peuvent être irrationnelles ; les modèles rationnels ont le même
supremum par approximation continue des noyaux. Aucune affirmation
d'atteinte rationnelle générale n'est nécessaire aux résultats ci-dessus.
