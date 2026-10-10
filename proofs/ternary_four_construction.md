# Trois états, quatre tours : témoins exacts et récupération entière

10 octobre 2026, boucle dix-huit, base b666860. Construction analytique et
contrôles rationnels exacts. Cette note donne les majorants réalisateurs ;
une minoration universelle doit être ajoutée pour conclure à l'optimalité.
Aucune priorité, expertise externe ou formalisation compilée n'est revendiquée.

## 1. Contrat et paramètres

On conserve le contrat robuste d'IG : UN encodeur et UN transducteur pour
TOUTES les préparations et politiques adaptatives, interface i+u modulo n,
action avant observation, trois états persistants avant et après émission,
temps externe, aucune graine commune ou mémoire persistante extérieure.
La forme normale fournit un tenseur entier A sur {0,1,2}^4 de masse n=3q+1.
Son succès optimisé est nu(A)^(-4), son erreur TV robuste vaut un moins ce
succès. Les noyaux optimaux peuvent être réels ; des approximants rationnels
existent. Les poids tensoriels rationnels ci-dessous ne sont pas, à eux seuls,
des noyaux opérationnels ou des probabilités optimisées à q fini.

L'état 2 est haut, les états 0 et 1 sont bas. E_j est l'ensemble des mots
contenant j occurrences de 2. Dans le régime stabilisé de GH et IG,

    k=1, a(q)=2q−2, b(q)=q+3, c=4/15,
    d*^(1)(q)=(3(q−1)/4,3(q−1)/4,(q−1)/2) dans chaque mode.

Le profil centré est delta=d^(1)(A)−d*^(1)(q). Le polytope P impose à
chaque mode les degrés (3/4,3/4,1/2) sur E_1 et (1/4,1/4,1/2) sur E_2.
Ainsi B dans P a masse 2 sur E_1, masse 1 sur E_2 et toutes ses marges
totales égales à 1. L'espace tangent U impose somme nulle dans chaque mode.

Pour tout B dans P et tout x,

    (L_B x)_v=4x_v−sum_(e contenant v) B_e S_e(x),
    S_e(x)=sum_(v dans e) x_v.

Cette identité vient des marges totales égales à 1. Si delta dans U et
L_B delta=ell delta avec ell>0, delta annule le noyau et IG.6 donne

    Phi(B,delta)=c²||delta||²/(6ell).                    (TC.1)

## 2. Classe q≡3 modulo 4

Prendre dans chacun des quatre modes

    delta=(1/2,−1/2,0),     ||delta||²=2.

Sur E_1, retenir les mots où S_e(delta)=±1/2 ; sur E_2, ceux où
S_e(delta)=0. Affecter poids 1/12 à chacun des mots retenus.

Dans E_1, on choisit le mode haut de quatre façons. Parmi les huit choix
des trois états bas, exclure les deux choix constants ; il reste six mots
pour chaque position haute, donc 24 cellules et masse 2. Dans E_2, on
choisit la paire haute de six façons puis les deux états bas doivent être
différents ; cela donne 12 cellules et masse 1.

À état bas fixé d'un mode, neuf cellules de E_1 et trois de E_2 sont
retenues. À état haut fixé, six cellules sont retenues dans chaque couche.
Les degrés sont donc exactement ceux de P. Les sommes de cellule ont loi
non normalisée :

| Couche | Somme S_e(delta) | Masse |
| --- | ---: | ---: |
| 1 | −1/2 | 1 |
| 1 | 1/2 | 1 |
| 2 | 0 | 1 |

Fixer un sommet bas de valeur 1/2. Pour chaque position haute différente,
les trois choix restants des deux autres bas donnent sommes 1/2,1/2,−1/2.
La somme pondérée S_e sur les cellules contenant ce sommet vaut donc
3(1/2)/12=1/8. Pour un sommet bas de valeur −1/2, elle vaut −1/8 par
échange des deux bas ; pour un sommet haut elle vaut 0. En couche 2,
elle vaut toujours 0. Ainsi, pour chaque sommet v,

    sum_(e contenant v) B_e S_e(delta)=delta_v/4,
    L_B delta=(15/4)delta.                              (TC.2)

TC.1 donne exactement

    Phi(B,delta)=64/10125.                              (TC.3)

## 3. Classes q paires

Pour q≡0 modulo 4, prendre

    modes 0,1 : delta_A=(−1/4,−1/4,1/2),
    modes 2,3 : delta_B=(3/4,−1/4,−1/2),
    ||delta||²=5/2.

Pour q≡2, prendre le profil opposé. Le même B sert dans les deux classes.

Soient u le nombre d'états hauts dans les modes 0,1 et v le nombre
d'occurrences de l'état 0 dans les modes 2,3. Une orbite est ici définie
par la couche j et le couple (u,v). La symétrie permute les deux modes
dans chaque groupe et échange indépendamment les deux états bas dans
les modes 0,1. Elle est transitive sur chacune des orbites utilisées.
Distribuer uniformément les masses suivantes dans leurs cellules :

| Couche | (u,v) | Nombre de cellules | Masse de l'orbite | Poids par cellule |
| --- | --- | ---: | ---: | ---: |
| 1 | (0,1) | 8 | 1 | 1/8 |
| 1 | (1,0) | 4 | 1/2 | 1/8 |
| 1 | (1,1) | 8 | 1/2 | 1/16 |
| 2 | (1,0) | 8 | 1/2 | 1/16 |
| 2 | (1,1) | 8 | 1/2 | 1/16 |

Pour une orbite de couche j et de masse w, les degrés d'un mode du
premier groupe sont

    haut : wu/2 ; chaque bas : w(1−u/2)/2.

Dans le second groupe, ils sont

    état 0 : wv/2 ; haut : w(j−u)/2 ; état 1 : w(2−j+u−v)/2.

La somme sur les orbites donne (3/4,3/4,1/2) dans la couche 1 et
(1/4,1/4,1/2) dans la couche 2, dans chaque mode. Donc B appartient à P.

Sur une cellule de couche j,

    S_e(delta)=u+v−1−j/4.

Les lois de ces sommes sont exactement

| Couche | Somme S_e(delta) | Masse |
| --- | ---: | ---: |
| 1 | −1/4 | 3/2 |
| 1 | 3/4 | 1/2 |
| 2 | −1/2 | 1/2 |
| 2 | 1/2 | 1/2 |

Pour contrôler l'équation propre complète, noter
R_j(v)=sum_(e dans E_j contenant v) B_e S_e(delta). Le comptage dans
les cinq orbites donne la table suivante ; A désigne les modes 0,1,
B les modes 2,3.

| Type de sommet | delta_v | R_1(v) | R_2(v) | R_1(v)+R_2(v) |
| --- | ---: | ---: | ---: | ---: |
| A, état 0 ou 1 | −1/4 | −1/16 | 0 | −1/16 |
| A, état 2 | 1/2 | 1/8 | 0 | 1/8 |
| B, état 0 | 3/4 | 1/16 | 1/8 | 3/16 |
| B, état 1 | −1/4 | 1/16 | −1/8 | −1/16 |
| B, état 2 | −1/2 | −1/8 | 0 | −1/8 |

La dernière colonne vaut delta_v/4 dans chacun des douze sommets ; par
linéarité, cela reste vrai pour le profil opposé. Par conséquent

    L_B delta=(15/4)delta,
    Phi(B,delta)=16/2025.                               (TC.4)

Le contrôle de cette équation est distinct du contrôle des lois de sommes.
La seule minimalité d'une variance ne permettrait pas de conclure TC.4.

## 4. Graines entières dans les quatre classes

Un ensemble haut H_c pour chaque colonne c fixe les positions de l'état 2.
Pour chaque mode t, l'affectation des deux états bas dans les colonnes où
t n'est pas haut est indépendante des autres modes. Si a_t de ces places
doivent prendre l'état 0 et les autres l'état 1, il suffit d'affecter 0 aux
a_t premières places. Cela réalise tout couple de degrés bas non négatifs
ayant la bonne somme ; il n'y a aucune contrainte de couplage entre ces choix.

Les ensembles hauts et les degrés de l'état 0 ci-dessous donnent des
graines A^(s) aux paramètres q_s=1,2,3,4. Les répétitions sont conservées :
par exemple 01,01 désigne deux colonnes distinctes.

| q_s | Colonnes hautes de couche 1 | Degrés de 0 en couche 1 | Colonnes hautes de couche 2 | Degrés de 0 en couche 2 |
| ---: | --- | --- | --- | --- |
| 1 | aucune | (0,0,0,0) | 01,12,23,03 | (1,1,1,1) |
| 2 | 2,3 | (1,1,0,0) | 01,01,02,13,23 | (1,1,2,2) |
| 3 | 0,1,2,3 | (2,2,2,2) | 01,02,03,12,13,23 | (1,1,1,1) |
| 4 | 0,0,1,1,2,3 | (2,2,3,3) | 02,02,03,12,13,13,23 | (2,2,1,1) |

Leurs degrés de couche 1, dans l'ordre des trois états de chaque mode,
sont

    q_1=1 : (0,0,0) dans chaque mode ;
    q_2=2 : (1,1,0),(1,1,0),(0,1,1),(0,1,1) ;
    q_3=3 : (2,1,1) dans chaque mode ;
    q_0=4 : (2,2,2),(2,2,2),(3,2,1),(3,2,1).

Les degrés de couche 2 sont leurs compléments à (q_s,q_s,q_s+1).
Les masses sont bien 2q_s−2 et q_s+3. La soustraction des degrés GH
donne respectivement delta=0, le profil opposé du §3, celui du §2 et
celui du §3. Toutes les cellules et multiplicités sont explicitement
archivées dans `experiments/round18_construction/certificate.json`.

Le petit paramètre q=1 ne sert ici que de graine combinatoire. La preuve
asymptotique utilise le régime stabilisé, par exemple q>=5 pour cette classe.

## 5. Incrément entier de période 4

Construire H avec huit colonnes de couche 1 : chaque singleton haut
0,1,2,3 est répété deux fois. Dans chaque mode, les six places basses
sont partagées en trois états 0 et trois états 1. Ajouter quatre colonnes
de couche 2, de paires hautes 01,12,23,03. Dans chaque mode, partager
les deux places basses en un état 0 et un état 1. Alors

    d^(1)(H)=(3,3,2), d^(2)(H)=(1,1,2) dans chaque mode,
    marges(H)=(4,4,4), masses de couches(H)=(8,4).       (TC.5)

Donc A^(s)+jH, j entier non négatif, est un calendrier entier aux
paramètres q=q_s+4j, au profil centré exactement conservé. Cette famille
prouve la réalisabilité du profil dans toute la classe ; aucune
optimalité spectrale n'est attribuée à cette famille particulière.

Pour la condition q_0>=2mT=24 d'IG, relever les quatre graines aux
paramètres 25,26,27,24 au moyen de H. Toute phase modulo 48 compatible
avec la classe modulo 4 possède également une graine relevée.

La période du témoin symétrique uniforme B0 d'IG est ici 48 : il a poids
1/16 sur les 32 cellules de E_1 et 1/24 sur les 24 cellules de E_2.
L'existence de H donne une récupération sur la période 4 sans supposer
que la période suffisante 48 d'IG soit minimale.

Dans la classe q≡1, delta=0. Les graines et H ont donc exactement les
degrés GH. Dès q>=5 dans cette classe, le critère d'égalité GH donne
M_q=lambda_q ; sa constante asymptotique vaut 0.

## 6. Récupération régularisée sur toute la classe modulo 4

Fixer s dans {0,2,3}, le profil delta construit et le tenseur limite B du
§2 ou du §3. Pour epsilon rationnel fixé, 0<epsilon<1, poser

    B_epsilon=(1−epsilon)B+epsilon B0.

Il appartient à P et est strictement positif sur E_1 union E_2. Son
graphe est connexe, donc IG.15 s'applique. Choisir un entier D multiple
de 4 tel que D B_epsilon soit entier. Pour TOUT q≡s modulo 4 avec
q>=q_s, la division euclidienne écrit de façon unique

    q−q_s=jD+4t, j>=0, 0<=t<D/4.

Définir

    A_q=A^(s)+tH+jD B_epsilon.                         (TC.6)

Chaque terme est entier et non négatif. TC.5 et les degrés de P montrent
que A_q a exactement les marges (q,q,q+1), les bonnes masses par couche
et le même profil delta. Pour epsilon FIXE, t est borné, donc
A_q=q B_epsilon+O(1). IG.15 donne sur TOUTE la classe modulo 4

    q³(nu(A_q)−lambda_q) → Phi(B_epsilon,delta).        (TC.7)

IG.17 donne Phi(B_epsilon,delta)<=Phi(B,delta)/(1−epsilon). Prendre
d'abord q→infini à epsilon fixé, puis epsilon→0, donne

    limsup_(q→infini, q≡3 mod4) q³(M_q−lambda_q)<=64/10125,
    limsup_(q→infini, q≡0 ou2 mod4) q³(M_q−lambda_q)<=16/2025. (TC.8)

La construction ne repose ni sur un arrondi des cellules de qB, ni sur
la saturation d'un semi-groupe, ni sur un échange des deux limites.
Les B particuliers des §2–3 ont également un graphe connexe, ce que
contrôle l'archive ; la régularisation ci-dessus permet néanmoins
d'utiliser directement la version dense prouvée dans IG.

## 7. Vérification et portée

Le constructeur standard `experiments/round18_construction/build.py`
utilise uniquement des fractions exactes et un seul processus, avec
alarme à 590 secondes. Il vérifie les quatre graines, H, les marges par
couche et chaque coordonnée de L_B delta=(15/4)delta. Il archive neuf
régularisations, epsilon=1/2,1/5,1/17 dans chacune des trois classes,
avec D=96,240,816, et contrôle les 2592 calendriers correspondant à
tous les restes t et à j=0,1,3. Ces contrôles finis ne remplacent pas
TC.6–8, qui portent sur tous les entiers de chaque classe.

La sélection antérieure par calcul flottant demeure une découverte.
Les identités et les réalisations de cette note ont une preuve analytique
et un contrôle rationnel séparables de cette découverte. Il reste à
associer TC.8 à une minoration universelle pour exclure tous les profils
concurrents et conclure aux constantes optimales. Cette note ne calcule
ni les optima à q fini, ni tous les calendriers optimaux, ni les noyaux
optimisés. L'antériorité et l'importance scientifique relèvent d'un audit
des textes primaires ; aucune nouveauté n'est déduite de ce calcul.
