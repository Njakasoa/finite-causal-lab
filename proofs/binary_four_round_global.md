# Deux états et quatre tours : optimum entier pour tout nombre de préparations

10 octobre 2026, boucle quatorze. Preuve analytique assemblée à partir
de trois lemmes relus indépendamment et des petits témoins exacts ci-dessous.
Les énumérations finies sont des contrôles supplémentaires ; la preuve
pour tout n n'en dépend pas. Aucune formalisation compilée ni priorité établie.

## 1. Contrat et résultat global

Une source préparée en i parmi n labels répond i+u modulo n à chacun
des quatre tours. L'action u précède l'observation. Un seul encodeur E
lit i et transmet un état parmi deux ; un seul transducteur Q sert
TOUTES les préparations p et TOUTES les politiques adaptatives. Le temps
est externe, deux états sont comptés avant et après émission, et aucun
label, historique ou aléa partagé ne persiste hors de cette mémoire.
Ignorer la première action dans la convention historique conserve la valeur.

La forme normale robuste donne quatre partitions et un tenseur entier
A de format 2×2×2×2, masse n. Avec la norme multilinéaire l4 de GH.1,
le meilleur succès du calendrier est nu(A)^(-4). L'erreur TV minimax
du transcript complet vaut un moins le succès. Toutes les assertions
d'optimalité ci-dessous portent sur tous les noyaux via cette réduction.

**Théorème FG.1.** Pour n=2q+1, q>=1, TOUS les calendriers optimaux,
après orientation des marges (q,q+1) et permutation des quatre modes,
ont exactement les cellules suivantes, les autres étant nulles :

    A_{01}=1,
    A_{02}=A_{13}=u, A_{03}=A_{12}=v,
    A_{023}=A_{123}=1,
    u,v>=0 entiers, u+v=q−1.                            (FG.1)

Une cellule est notée par l'ensemble de ses coordonnées hautes.
En particulier A_{23}=0. Tous les partages u,v ont exactement la même
norme. Modulo les permutations des tours et échanges d'états, ils donnent
exactement floor((q−1)/2)+1 orbites distinctes, représentées par
0<=u<=v. L'unicité de calendrier rencontrée à trois tours ne persiste donc pas.

Pour q>=2, poser h=q−1 et N(y)=h+2y−h y⁴. Soit rho>1 l'unique racine
de N sur (1,+infini). Il existe une unique solution y dans (1,rho) de

    N(y)^4(h+y)=y^8(h+2y+y^5).                          (FG.2)

Avec x=N(y)/y⁴>0, le succès optimal exact est

    s=1/[(x+h)(h+y)(h+2y)(x+h+y)].                     (FG.3)

Pour n=3, il vaut (9−sqrt(17))/32. Pour n=2q pair, q>=1,
il vaut q^(-4), et tous les calendriers minimaux ont leurs huit marges
égales à q. Pour n<=2, la source est reproduite exactement.

Les noyaux optimaux réels sont explicites : poids x pour l'unique label
de cellule01, poids1 pour chacun des 2h labels croisés, poids y pour
les deux labels triples, puis normalisation dans chaque bloc. E utilise
la première colonne du calendrier ; la sortie proposée détermine le
bloc suivant. Des poids rationnels positifs approchent l'optimum sans
qu'une atteinte rationnelle générale soit supposée. Les probabilités
ne sont pas assimilées à des états supplémentaires de mémoire.

## 2. Trois étapes de la preuve et leur portée

Le théorème FB.1 de `binary_four_round_balance.md` force les marges
q,q+1 pour TOUS les minimiseurs. Il compare un majorant explicite de
Collatz à une borne l4/l(4/3) de toute marge déséquilibrée. Il traite
q=1 séparément et ne suppose aucun support particulier des concurrents.

La proposition FL.1 de `binary_four_round_independent_notes.md` exclut
ensuite toutes les cellules hors des couches2/3 lorsque q>=4. Son
candidat contient h0=floor((q−1)/3) copies de K4 parmi les paires.
Ce candidat auxiliaire n'a pas à être optimal. La concavité quantitative
borne son écart à la relaxation par

    (10201/25600)(z−1)² < (2/5)(z−1)²,

tandis qu'une cellule entière extérieure coûte strictement plus que
(2/5)(z−1)². La preuve et ses constantes sont indépendantes de la
classification finale. Les trois petits q sont traités en section3.

Enfin `binary_four_round_construction.md` minimise exactement sur
TOUS les tenseurs entiers à marges q/q+1 et couches2/3. La masse des
triples est nécessairement2. Deux triples distincts donnent un paramètre
supplémentaire w=A_{23}>=0 ; au quotient positif, son coefficient est
(r−s)². Il est strictement sous-optimal de prendre w>0. Le partage
des arêtes croisées est sans effet sur la norme par symétrie et concavité.
Deux triples identiques sont strictement exclus par moyenne avec une
transposition, puis incompatibilité des équations stationnaires.

Cela établit FG.1 et le nombre d'orbites sans hypothèse d'unicité.
La même preuve calcule FG.2–3 et construit les noyaux. L'unicité de la
racine FG.2 sur (1,rho) est élémentaire : son membre gauche décroît et
son membre droit croît, avec des signes opposés aux extrémités. Les
cas q=1 et n pair sont également démontrés dans les fichiers compagnons.

## 3. Exclusion analytique des couches pour q=1,2,3

### 3.1 Borne universelle à partir d'une valeur rationnelle z

Après équilibre et orientation des marges, toute masse de couche N_j
vérifie sum_j N_j=2q+1 et sum_j jN_j=4(q+1). Pour CHAQUE z>1,
la droite passant par (2,z²) et (3,z³) est inférieure aux autres z^j.
Les défauts en j=0,1,4 sont respectivement

    (z−1)²(2z+1), z(z−1)², z²(z−1)².

Le minimum est z(z−1)². Une cellule entière extérieure donne donc

    nu(A)>=C_q(z)
      =[(2q−1)z²+2z³+z(z−1)²]/(1+z⁴).                (FG.4)

Cette minoration vaut pour toute valeur z>1 choisie, sans devoir résoudre
la relaxation ou certifier une racine. Elle couvre chaque tenseur entier
à marges équilibrées et à support extérieur.

### 3.2 Trois témoins explicites

Utiliser FG.1 avec u=0,v=q−1. Donner les poids entiers X,C,Y aux
labels spécial, croisés et triples. La table ci-dessous fournit les
trois produits de mots constants distincts, ou deux quand q=1 :

| q | X,C,Y | Produit spécial | Produit croisé | Produit triple | Seuil t |
|---:|---|---|---|---|---|
| 1 | 16,1,25 | 256/1681 | absent | 25/164 | 3/20 |
| 2 | 28,29,33 | 153664/6579225 | 707281/30215700 | 131769/5595500 | 233/10000 |
| 3 | 66,67,73 | 131769/20702500 | 20151121/3164616000 | 28398241/4430462400 | 1591/250000 |

Les fractions résultent directement de la normalisation des poids dans
chaque bloc ; tous les blocs sont non vides. Les produits croisés
p_num*t_den−p_den*t_num sont respectivement

    q1 : 77, 8 ;
    q2 : 3680575, 32551900, 13938500 ;
    q3 : 4572500, 2876194000, 50694571600.

Ils sont tous strictement positifs. Les trois modèles réalisent donc
un succès strictement supérieur au seuil t indiqué, pour tous les labels.

Les valeurs rationnelles de FG.4 sont

| q | z | C_q(z) | t_num*C_num⁴−t_den*C_den⁴ |
|---:|---|---|---:|
| 1 | 6/5 | 3090/1921 | 1141068068380 |
| 2 | 10/9 | 42390/16561 | 109748683535120000 |
| 3 | 14/13 | 237146/66977 | 1049874622473669820896 |

Chaque entier de la dernière colonne est positif, donc t*C_q(z)^4>1.
Tout concurrent à cellule extérieure a un succès au plus C_q(z)^(-4)<t,
strictement inférieur au témoin. Les trois petits cas sont ainsi exclus
par des fractions explicites et des produits entiers, sans énumération.

## 4. Assemblage, validations distinctes et limite scientifique

FB.1, FL.1 et la section3 imposent, pour chaque q>=1, les marges q/q+1
et les couches2/3 à tout minimiseur. La classification de construction
donne exactement FG.1, puis FG.2–3. Les domaines entiers étant finis,
un minimum existe. Les noyaux positifs construits réalisent le succès
calculé ; le transfert robuste garantit le même résultat contre toutes
les préparations et politiques admissibles. Cela achève la preuve globale.

Les recherches finies n5/n7 précédentes et n9/n11 de cette boucle sont
des vérifications supplémentaires. Leurs exclusions rationnelles classent
ces cas sans faire appel à la découverte flottante, mais ne sont pas
des prémisses de FG.1. Les petits témoins ci-dessus restent autonomes.

L'audit `../literature/round14.md` attribue les outils de stabilité AM–GM
et les transformations spectrales connues. Il n'a pas identifié de
passage couvrant cet optimum entier précis ; cela n'établit ni priorité
ni importance majeure. Le théorème concerne quatre tours et deux états,
pas l'ensemble des classes obstructives de GH à tout horizon.
