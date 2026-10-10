# Deux états, quatre et cinq tours : recherche contradictoire finie

10 octobre 2026, boucle treize. Découverte flottante, certificats rationnels
et identités analytiques sont séparés ci-dessous. Aucune originalité ni
formalisation compilée n'est affirmée. Cette recherche finie ne prouve pas
la conjecture pour tous les horizons ou tous les nombres de labels.

## 1. Modèle, cible et résultat borné

Le contrat est celui de `preparation_robust_encoding.md` : un encodeur commun
E(s|i) reçoit le label initial i, puis un transducteur commun Q possède deux
états persistants, une horloge externe et des tirages privés frais. Il ne
reçoit plus i. Les mêmes E,Q doivent servir pour toutes les préparations et
politiques ; l'action précède l'observation. Aucun aléa public persistant
gratuit n'est disponible. La forme normale donne T partitions des n labels
et des probabilités par bloc. Le succès robuste est le minimum des produits
le long des n mots constants ; l'erreur TV est un moins ce succès.

La cible attaquée est l'hypothèse suivante : pour n=2q+1, un calendrier
optimal entier peut avoir toutes ses partitions de tailles q,q+1 et son
tenseur porté sur les deux couches de Hamming qui encadrent T(q+1)/n,
après orientation du petit bloc comme bit0.

Les quatre problèmes (n,T)=(5,4),(5,5),(7,4),(7,5) ont maintenant une
classification complète des calendriers optimaux, modulo permutations
des labels, des tours et échanges d'états par tour. Il y a respectivement
1,2,2,2 orbites optimales. Toutes satisfont l'hypothèse attaquée. La
classification utilise les exclusions rationnelles finies de la section3
et, pour établir les égalités entre les orbites retenues, les identités
analytiques des sections5–6. Aucune valeur numérique flottante n'est
utilisée comme preuve d'exclusion ou d'égalité.

## 2. Représentation et couverture

Une partition équilibrée est représentée par le masque entier de son petit
bloc, de cardinal q. Un calendrier est un multiensemble de T masques.
Chaque label donne le mot binaire de ses appartenances, bit0 dans le petit
bloc et bit1 dans le grand ; le tenseur compte les multiplicités de ces mots.

La découverte énumère les multisets de partitions et leurs orbites sous
S_n par parcours des transpositions adjacentes. Le vérificateur utilise
indépendamment les n! permutations explicites des labels. Il contrôle
l'absence d'intersection entre les orbites fournies et vérifie que leur
union a cardinal binom(binom(n,q)+T-1,T). Comme tous ses éléments sont des
multisets équilibrés, cette égalité prouve leur couverture complète.

| n | T | Tenseurs bruts binom(n+2^T-1,n) | Multisets équilibrés | Orbites équilibrées | Exclusions | Retenues |
|---|---|---:|---:|---:|---:|---:|
| 5 | 4 | 15 504 | 715 | 17 | 16 | 1 |
| 5 | 5 | 376 992 | 2 002 | 35 | 33 | 2 |
| 7 | 4 | 170 544 | 73 815 | 62 | 60 | 2 |
| 7 | 5 | 12 620 256 | 575 757 | 272 | 270 | 2 |

Au total : 386 orbites équilibrées et 379 exclusions, avec couverture des
13 183 296 tenseurs possibles par quotient et par la borne analytique
suivante. Les 13 millions de tenseurs n'ont pas été individuellement
énumérés. Aucun solveur sur une grille de noyaux n'est utilisé.

## 3. Certificats indépendants des flottants

### 3.1 Toutes les partitions déséquilibrées

Pour le poids dual uniforme sur les n labels, une partition en blocs de
cardinaux c,n-c contribue [c log c+(n-c)log(n-c)]/n au coût entropique.
La convexité de x log x donne le minimum équilibré, et le minimum parmi
les partitions déséquilibrées est atteint en q-1,q+2. Cela inclut les
partitions à un bloc : leur contribution est supérieure. Poser

    B=q^q (q+1)^(q+1),   U=(q-1)^(q-1)(q+2)^(q+2).

Un calendrier ayant au moins une partition déséquilibrée a donc

    succès <= [B^(T-1) U]^(-1/n).

Dans chaque cas, le seuil rationnel t du tableau ci-dessous vérifie
exactement t^n B^(T-1)U>1. Les calendriers déséquilibrés ont donc tous
un succès strictement inférieur à t.

### 3.2 Calendriers équilibrés

Pour un calendrier fixé, choisir des entiers k_i>=0, non tous nuls,
W=sum_i k_i, et M_(t,b)=sum_(i dans bloc b) k_i. Sur les labels de poids
positif, poser R_i=product_t k_i/M_(t,b_t(i)). Le dual entropique donne

    succès^W <= product_i R_i^k_i
               = product_i k_i^(T k_i) / product_(t,b) M_(t,b)^M_(t,b).

Les facteurs de poids nul sont omis. Les exclusions comparent ces entiers
par multiplication croisée avec t^W, sans logarithme ni flottant. Le choix
de k_i vient des archives de découverte, mais leur justification est
entièrement indépendante de cette provenance.

Pour un témoin primal, tous les k_i sont positifs et les probabilités
k_i/M_(t,b) sont exactement normalisées dans chaque bloc. Le minimum des
R_i donne alors un succès réalisable. Chaque orbite retenue possède un
témoin rationnel strictement au-dessus du seuil, et toutes les autres
orbites possèdent un dual strictement en dessous.

| n,T | Seuil rationnel t | Valeur flottante du meilleur succès, informative |
|---|---:|---:|
| 5,4 | 293/12500 | 0,02345938714087194 |
| 5,5 | 231/25000 | 1/108 exactement |
| 7,4 | 31897/5000000 | 0,00638003323730872 |
| 7,5 | 18067/10000000 | 0,00180674903047330 |

Sept arrondis de poids trop grossiers ont échoué avant qu'un poids plus
précis valide l'exclusion. Tous les essais sont archivés dans
`build_diagnostics.json`. Ils ne sont pas supprimés ni traités comme des
contre-exemples. La construction et la vérification complète initiales
ont pris 1,190 seconde dans l'environnement présent.

## 4. Les cinq labels

Pour T=4, l'unique orbite retenue a les petits blocs de masques

    (3,5,10,20).

Ce sont les arêtes du chemin 3–1–0–2–4 sur les labels. Le tenseur, dans
l'ordre binaire lexicographique, est

    (0,0,0,1,0,1,0,0,0,0,1,0,0,1,1,0).

Les exclusions prouvent déjà qu'il s'agit de l'unique orbite optimale,
même sans exprimer sa valeur algébrique.

Pour T=5, les deux orbites ont les masques

    (3,5,10,20,24),   (3,3,12,20,24).

Leurs petits blocs forment respectivement un cycle C5 et un triangle
disjoint d'une arête doublée. Chaque label apparaît deux fois dans un
petit bloc et trois fois dans un grand. Avec les probabilités uniformes
par bloc, chaque succès est (1/2)^2(1/3)^3=1/108, atteignant la borne
entropique connue. Cela explique leur égalité. Inversement, l'égalité
entropique impose ici un multigraphe sans boucle 2-régulier ; sur cinq
sommets ses seules décompositions sont précisément ces deux types.

## 5. Sept labels, quatre tours : deux optima exactement égaux

Les deux calendriers retenus sont

    A=(7,25,42,84),   B=(7,11,52,112).

Attribuer aux labels 0,...,6 les poids respectifs

    A : (x,1,1,1,1,y,y),
    B : (1,1,x,y,1,1,y).

En calculant les sommes de poids dans chaque bloc, les deux calendriers
ont les mêmes trois produits, selon la classe du label :

    R_x = x^4 / [(x+2)^2 (x+2+y)^2],
    R_1 = 1 / [(x+2) 2(1+y) (2+y) (x+2+y)],
    R_y = y^4 / [4(1+y)^2 (2+y) (x+2+y)].

Les égalités R_x=R_1=R_y équivalent à

    (x+2)y^4 = 2(1+y),
    2x^4(1+y)(2+y) = (x+2)(x+2+y).

Une solution positive existe. Poser x(y)=2(1+y)/y^4-2. Pour y dans
[1,6/5], x(y)>0. Le second membre soustrait du premier dans la seconde
équation vaut 172 à y=1,x=2. À y=6/5, x=79/648<1/8 : son premier terme
est inférieur à 24/4096<1, tandis que le second est supérieur à 6.
Il est donc négatif. La continuité fournit une racine intérieure.

À cette racine, les probabilités proportionnelles aux poids donnent
exactement un même succès S=R_1 pour tous les labels, dans les deux
calendriers. Utiliser les mêmes poids dans le dual entropique donne la
borne S, puisque la moyenne pondérée de log R_i vaut log S. Primal et
dual coïncident : S est donc leur optimum exact commun. Cette preuve
n'exige pas l'unicité de la racine ; toute solution positive des équations
donne nécessairement la même valeur optimale.

Les supports tensoriels ont respectivement sept et cinq cellules.
Ils ne peuvent donc être équivalents sous permutation des modes et
échanges d'états. Avec les exclusions de la section3, ce sont exactement
les deux orbites optimales globales pour n=7,T=4.

## 6. Sept labels, cinq tours : une équation scalaire

Les deux calendriers retenus sont

    A=(7,25,42,76,112),   B=(7,11,28,100,112).

Dans A, donner le poids x au label3 ; dans B, au label2. Tous les autres
labels ont poids1. Les sommes de blocs se calculent directement. Le
label spécial a produit

    R_x = x^5 / [(x+2)^3(x+3)^2],

et chacun des six autres labels a produit

    R_1 = 1 / [48(x+2)(x+3)].

Il suffit donc de prendre l'unique racine positive de

    48x^5 = (x+2)^2(x+3).

Le polynôme 48x^5-x^3-7x^2-16x-12 a une seule variation de signe, donc
au plus une racine positive ; il est négatif en0 et positif en1, d'où
l'existence et l'unicité. Avec ces poids, tous les produits valent R_1.
Le même argument primal-dual que ci-dessus prouve l'optimum exact commun.

Les supports ont tailles sept et cinq : les deux calendriers sont
inéquivalents. Les exclusions de la section3 montrent qu'ils constituent
exactement les deux orbites optimales globales pour n=7,T=5.

## 7. Échec strict de la simple répétition de deux tours

Les calendriers optimaux à T=4, pour n=5 comme pour n=7, possèdent tous
quatre partitions distinctes. Répéter deux fois un calendrier à deux tours
donne au contraire deux partitions répétées deux fois, ou une seule
partition répétée quatre fois. Ces types ne peuvent être équivalents aux
optima et sont tous exclus exactement par les certificats. Ainsi la
simple répétition d'un optimum à deux tours est strictement sous-optimale
à quatre tours dans ces deux cas. L'assertion reste vraie si les
probabilités sont réoptimisées à chaque occurrence des partitions.

Pour n=5, l'optimum à deux tours a norme (1+sqrt(17))/2. La répétition
donne le succès

    2/[49+9 sqrt(17)] = 0,0232266589246895...,

tandis que notre témoin rationnel dépasse 293/12500=0,02344. La comparaison
est exacte, par exemple avec sqrt(17)>103/25 et
(293/12500)(49+9*103/25)>2. Ce résultat est une réfutation d'une règle de
répétition, et non un contre-exemple à la conjecture des couches adjacentes.

## 8. Commandes, empreintes, limites et suite utile

Découverte flottante séparée, chaque processus armé d'une limite de590s :

    python3 experiments/round13_search/explore.py 5 4
    python3 experiments/round13_search/explore.py 5 5
    python3 experiments/round13_search/explore.py 7 4
    python3 experiments/round13_search/explore.py 7 5

Leurs durées archivées sont respectivement 0,008s,0,021s,0,238s,2,092s.
Vérification exacte sans appel au solveur flottant :

    python3 experiments/round13_search/certify.py

Régénération depuis les archives, en répertoire distinct si souhaité :

    python3 experiments/round13_search/certify.py --build --output-dir /tmp/round13-certificate

Le certificat SHA256 est
`6348f72ce7423e1ada4293b4855026558b94c3b9911f2c552e372aa41029ecc6`.
Les empreintes des sources et des quatre archives sont dans
`experiments/round13_search/manifest.json`.

Aucun contre-exemple à l'équilibre ou aux couches adjacentes n'a été trouvé
dans ces quatre problèmes entièrement couverts. Cela ne permet pas de
conclure aux paramètres non traités. L'absence d'unicité des optima
entiers dans les classes où la relaxation est inatteignable est en revanche
établie par les deux exemples n7 ci-dessus. La question générale utile
reste de prouver ou réfuter la réduction aux couches adjacentes dans
toutes les classes obstructives, sans ajouter une hypothèse d'unicité.
