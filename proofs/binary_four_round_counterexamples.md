# Deux états et quatre tours : neuf et onze préparations

**Mise à jour du 10 octobre 2026.** Ce fichier conserve la portée de sa
preuve finie et son état historique. La conjecture mentionnée en section5
a depuis été démontrée pour tout n dans
[binary_four_round_global.md](binary_four_round_global.md).

10 octobre 2026, boucle quatorze, base `0c8f22c`. Recherche contradictoire
bornée, découverte flottante archivée séparément des exclusions rationnelles.
Les identités symboliques ci-dessous donnent une preuve analytique de
l'égalité des calendriers retenus. Aucune nouveauté bibliographique ni
formalisation compilée n'est affirmée.

## 1. Contrat et conclusions exactement obtenues

On conserve le modèle robuste de `preparation_robust_encoding.md` : un
encodeur E(s|i) commun à toutes les préparations lit i une fois, puis un
transducteur Q commun à toutes les préparations et politiques adaptatives
dispose de deux états persistants. L'action précède l'observation, le temps
est externe, les tirages privés sont frais et aucune graine extérieure
persistante n'est gratuite. La source répète i durant quatre tours après
décodage modulaire des actions. Le succès est le minimum des probabilités
des mots constants ; l'erreur minimax TV vaut un moins ce succès.

La forme normale permet de représenter un calendrier par un tenseur
entier A sur {0,1}^4 de somme n. On attaque les hypothèses d'équilibre
des marges et de support sur les couches de Hamming2 et3, pour n=2q+1.
Les labels, les quatre tours et les états de chaque tour peuvent être
relabelés. Pour des marges équilibrées, orienter le petit bloc q comme
bit0 rend cette dernière liberté unique ; il ne reste que S4 sur le tenseur.

Résultat fini : pour n=9, exactement DEUX orbites de calendriers sont
optimales ; pour n=11, exactement TROIS. Elles ont toutes des marges q,q+1
et leur support est dans les couches2/3. Tous leurs autres concurrents,
y compris ceux à marges déséquilibrées, sont strictement exclus. Le résultat
ne présuppose pas l'équilibre pour les noyaux arbitraires : il passe par
la forme normale et par une borne uniforme sur toutes les autres marges.

L'égalité de la valeur des calendriers retenus est démontrée à la section4,
pas déduite de leurs approximations numériques. Leur optimalité globale
à n=9/11 utilise la certification finie de la section3. La même famille
possède une valeur commune à tous n impairs>=5, mais son optimalité globale
au-delà des paramètres certifiés n'est pas établie par le présent fichier.

## 2. Domaines annoncés puis complètement explorés

Pour un tenseur équilibré, ses huit cellules de premier bit0 ont masse q,
ses huit cellules de premier bit1 masse q+1. La découverte énumère ces
deux compositions, les groupe par leurs trois autres marges, puis apparie
les marges complémentaires. Elle ne parcourt pas les n! permutations de
labels. Le quotient par les24 permutations des quatre coordonnées donne :

| n | Tenseurs bruts | Tenseurs équilibrés | Orbites S4 équilibrées | Orbites sur couches2/3 | Retenues |
|---|---:|---:|---:|---:|---:|
| 9 | 1 307 504 | 2 452 | 201 | 8 | 2 |
| 11 | 7 726 160 | 8 739 | 598 | 12 | 3 |

Les domaines équilibrés ont été comptés et annoncés avant optimisation.
Les nombres bruts sont binom(n+15,15). Le total couvert est 9 033 664
tenseurs, par quotient et exclusion analytique ; les neuf millions de
tenseurs ne sont pas énumérés individuellement.

Le solveur flottant utilise l'optimisation alternée de la forme
multilinéaire, avec normalisation l4 dans chaque mode. Il propose des
poids primaux et duaux mais n'est jamais invoqué par le vérificateur exact.
Les découvertes ont pris0,084s et0,267s, dans des processus munis d'une
alarme590s, un seul processus de calcul à la fois.

La recherche numérique n'a trouvé aucun contre-exemple. Elle a donné :

| n | Succès des gagnants, informatif | Meilleur autre type équilibré | Meilleur hors couches2/3 |
|---|---:|---:|---:|
| 9 | 0,002376096375093431 | 0,002376003239754984 | 0,002372582398792438 |
| 11 | 0,001074136731756561 | 0,001074123781565912 | 0,001073273031168549 |

Ces nombres orientent les certificats suivants ; ils ne sont pas utilisés
comme inégalités prouvées.

## 3. Exclusion rationnelle et couverture indépendante

Le vérificateur `experiments/round14_search/certify.py` n'importe ni
l'énumérateur ni le solveur. Il calcule le nombre des tenseurs équilibrés
par les coefficients du produit générateur

    product_(e in {0,1}^3) (1-z x_1^e1 x_2^e2 x_3^e3)^(-1),

tronqué aux masses q et q+1, puis apparie les marges complémentaires.
Ce programme de coefficients compte sans lister les compositions. Il
retrouve exactement2452 et8739. Pour chaque représentant fourni, il
calcule indépendamment ses images par S4, contrôle son équilibre et sa
canonicité, vérifie que les orbites sont disjointes, puis exige que leur
union ait le cardinal ainsi calculé. Cela prouve la couverture complète
du domaine équilibré, sans faire confiance aux nombres de la découverte.

Pour traiter les marges déséquilibrées, le poids dual uniforme donne,
avec B=q^q(q+1)^(q+1), U=(q-1)^(q-1)(q+2)^(q+2),

    succès <= (B^3 U)^(-1/n).

La convexité de x log x assure qu'une partition déséquilibrée contribue
au moins log U/n, les autres au moins log B/n. Les partitions à un seul
bloc sont également couvertes. Les seuils rationnels ci-dessous vérifient
exactement t^n B^3 U>1 : tous ces concurrents ont donc succès<t.

Pour un tenseur équilibré fixé, donner un poids entier k_e>=0 à chaque
label de cellule e, avec W=sum_e A_e k_e>0. Les sommes de blocs M_(t,b)
donnent, sur les labels de poids positif, les produits
R_e=product_t k_e/M_(t,e_t). Le dual entropique implique

    succès^W <= product_e k_e^(4 A_e k_e)
                  / product_(t,b) M_(t,b)^M_(t,b).

Le vérificateur compare cette fraction à t^W uniquement par puissances
entières et multiplications croisées. Les poids nuls sont autorisés pour
le dual et leurs facteurs sont omis. Pour les témoins primaux retenus,
tous les labels ont un poids positif ; les probabilités proportionnelles
à ces poids sont normalisées exactement dans chaque bloc. Leur minimum
de produits est recalculé en fractions et dépasse t.

| n | Seuil exact t | Exclusions rationnelles | Témoins primaux retenus |
|---|---:|---:|---:|
| 9 | 47521/20000000 | 199 | 2 |
| 11 | 107413/100000000 | 595 | 3 |

Au total799 types sont vérifiés,794 sont strictement exclus et5 sont
retenus. Les68 essais d'arrondis de poids trop grossiers restent dans
`build_diagnostics.json`; tous ont été suivis d'un arrondi qui satisfait
l'inégalité exacte. Ils ne sont ni supprimés ni comptés comme exclusions.
La construction et la vérification initiales ont pris0,303s.

## 4. Une famille de même valeur, indépendamment du split croisé

Cette identité analytique vaut pour tout q>=2, en posant h=q-1>=1.
Nommer les quatre tours A,B,C,D. Mettre une cellule de multiplicité1 sur
ACD et une sur BCD, donc deux triples omettant respectivement B et A :

    ACD=BCD=1,  AB=1,  CD=0,
    AC=BD=j,  AD=BC=h-j,     0<=j<=h.

Tous les autres coefficients sont nuls. La masse totale vaut2h+3=n.
Chaque mode a marge q+1 pour le bit1. Les marges du bit0 valent q.
Les degrés de la couche2 sont(q,q,q-1,q-1) et ceux de la couche3
(1,1,2,2). La matrice croisée entre {A,B} et {C,D} est régulière de
sommes h. Les choix j et h-j sont équivalents, et les représentants
0<=j<=floor(h/2) sont inéquivalents : la couche3 distingue les deux
paires, et ses symétries ne font qu'échanger j et h-j. Leur nombre est
floor((q-1)/2)+1.

Dans l'ordre binaire0000,...,1111 avec A premier bit, le tenseur est

    (0,0,0,0,0,j,h-j,1,0,h-j,j,1,1,0,0,0).          (F4.1)

Donner le poids x à l'unique label AB, le poids1 à chacun des2h labels
croisés et le poids y aux deux labels ACD,BCD. Normaliser ces poids
dans chaque bloc. Les produits des labels sont, dans chaque membre de
la famille et indépendamment de j,

    R_x = x^4 / [(x+h)^2 (x+h+y)^2],
    R_1 = 1 / [(x+h)(h+y)(h+2y)(x+h+y)],
    R_y = y^4 / [(h+y)(h+2y)^2(x+h+y)].             (F4.2)

Cette identité suit directement des quatre masses de blocs : les modes
A,B ont masses h+y et x+h+y ; les modes C,D ont masses x+h et h+2y.
Un label croisé utilise une fois chaque masse ; le label AB et les
triples donnent les deux autres produits.

Les égalités R_x=R_1=R_y sont équivalentes à

    y^4(x+h)=h+2y,
    x^4(h+y)(h+2y)=(x+h)(x+h+y).                    (F4.3)

Une solution x,y>0 existe pour chaque h>=1. Le polynôme
H(y)=hy^4-2y-h est négatif en1 et positif en2. Sa dérivée est positive
sur[1,+inf), donc il a une unique racine rho dans(1,2). Poser

    x(y)=(h+2y)/y^4-h.

Alors x(1)=2, x(rho)=0 et x(y)>0 pour1<=y<rho. En substituant dans
la seconde équation de F4.3, le résidu gauche moins droite est continu,
vaut (h+2)(15h+13)>0 en1 et -h(h+rho)<0 enrho. Il possède donc une
racine dans(1,rho), où x,y sont strictement positifs.

À cette solution, tous les labels ont un même produit S=R_1. Les
probabilités construites donnent le minorant primal S ; les mêmes poids
dans le dual entropique donnent exactement S, car tous les log R valent
log S. La valeur optimale de CHAQUE calendrier F4.1 est donc exactement
S, indépendante du split j. Aucun argument d'égalité numérique ni aucune
hypothèse de symétrie du concurrent n'est utilisé. L'unicité de x,y n'est
pas nécessaire : toute solution positive fournit le même optimum.

## 5. Classification finie et portée de la famille

Pour n=9, h=3, les représentants F4.1 ont j=0,1 ; ce sont exactement les
deux orbites retenues par les certificats. Pour n=11,h=4, ils ont j=0,1,2 ;
ce sont exactement les trois orbites retenues. L'identité F4.2–3 établit
leur valeur optimale commune. L'exclusion de tous les autres types prouve
donc la classification GLOBALE annoncée en section1.

La même description retrouve les cas n=5 et n=7 de la boucle treize,
avec respectivement une et deux orbites. Les quatre tailles n=5,7,9,11
étayent ainsi une conjecture structurale précise, qui autorise plusieurs
orbites et des cellules croisées nulles. Elles n'établissent pas cette
conjecture pour tout n. L'identité de valeur au sein de F4.1 est générale ;
son optimalité sur tous les calendriers ne l'est pas encore dans cette
preuve. La suite utile est d'exclure analytiquement toutes les autres
marges et couches, puis de montrer pourquoi AB=1,CD=0 domine les autres
multigraphes compatibles.

## 6. Reproduction et empreintes

Découverte flottante, dans deux processus séparés :

    python3 experiments/round14_search/explore.py 9
    python3 experiments/round14_search/explore.py 11

Vérification exacte sans relancer ces découvertes :

    python3 experiments/round14_search/certify.py

Régénération depuis les archives dans un autre répertoire :

    python3 experiments/round14_search/certify.py --build --output-dir /tmp/round14-certificate

Les sources et archives ont leurs empreintes dans
`experiments/round14_search/manifest.json`. Le certificat a SHA256

    17954d0ca596124661335dd7ab8ad7d64ea69ff595192effda6a2f611557ec02

Le solveur numérique est la dépendance figée
`experiments/round13_search/explore.py`, dont l'empreinte est incluse.
Le vérificateur exact n'en dépend pas. Aucun ancien fichier ni registre
central n'a été modifié par cette sous-tâche.
