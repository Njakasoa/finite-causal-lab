# Tentative d’obstruction à AC : contrôle positif m=3,T=5

10 octobre 2026, boucle dix-neuf. Preuve analytique locale, construction
rationnelle et vérification exacte distincte. Aucune formalisation compilée,
aucune nouveauté ni percée majeure établie. L’audit primaire n’est pas effectué
dans ce lot. Cette cible ne constitue pas un contre-exemple : les deux
conditions d’égalité d’AC y sont simultanément réalisables au profil minimal.

## 1. Contrat et paramètres

Reprendre IG : UN encodeur et UN transducteur pour TOUTES les préparations
et politiques adaptatives ; label i lu uniquement à l’initialisation ; action
u avant observation i+u modulo n ; trois états persistants avant et après
émission ; horloge externe ; aucune graine persistante extérieure. Fixer T=5
et n=3q+1. M_q est le minimum entier de la norme l5, lambda_q la relaxation
GH à marges entières ; le succès optimisé est M_q^(−5). Les tenseurs limites
rationnels ne sont pas à eux seuls des noyaux opérationnels optimaux.

Les états 0,1 sont bas et 2 haut. E_j contient les mots ayant j hauts. Pour
q≥4, GH est stabilisé avec k=1,h=2,c=5/24 et

    a(q)=q−3, b(q)=2q+4,
    d*^(1)(q)=(2(q−3)/5,2(q−3)/5,(q−3)/5) par mode.

P fixe dans chaque mode les degrés (2/5,2/5,1/5) en couche1 et
(3/5,3/5,4/5) en couche2. Ses masses sont1 et2 ; ses marges totales
valent1. Le profil delta=d^(1)(A)−d*^(1)(q) a somme nulle par mode et
somme globale haute nulle. Noter N=||delta||² et t=(q−3) modulo5. Pour B∈P,

    S_e=Σ_(v dans e)delta_v, R_v=Σ_(e contenant v)B_e S_e,
    (L_B delta)_v=5delta_v−R_v.

Les témoins construits ont R=delta/5, donc L_B delta=(24/5)delta.

## 2. Minimum arithmétique de tous les profils

Si t=1, écrire delta_bas=z−2/5 et delta_haut=w−1/5, avec entiers z,w.
Alors z0+z1+w=1 par mode et Σw=1 globalement. L’identité exacte

    N=16/5+Σ_(toutes les coordonnées entières) j(j−1)

donne N≥16/5 sans borne préalable sur les entiers. Égalité impose j∈{0,1}
partout. À symétries près, un mode A a delta_A=(−2/5,−2/5,4/5), et quatre
modes B ont delta_B=(3/5,−2/5,−1/5).

Si t=2, écrire delta_bas=z−4/5 et delta_haut=w−2/5. Cette fois
z0+z1+w=2 par mode et Σw=2 ; l’identité est

    N=14/5+Σ_(toutes les coordonnées entières) j(j−1)≥14/5.

À égalité, deux modes A ont delta_A=(1/5,−4/5,3/5), et trois modes B ont
delta_B=(1/5,1/5,−2/5). Tous les profils minimaux sont équivalents à ceux
décrits, par permutation des modes et échanges des deux bas. Les classes
t=4 et3 possèdent respectivement les profils opposés des classes t=1 et2 ;
la négation transforme aussi toutes les contraintes centrées.

Les fractions des sommes GH sur une cellule sont celles de9(q−3)/5 en
couche1 et8(q−3)/5 en couche2. AC fournit donc :

| t | N_min | D | 5−D/N_min |
| --- | ---: | ---: | ---: |
| 1 ou4 | 16/5 | 16/25 | 24/5 |
| 2 ou3 | 14/5 | 14/25 | 24/5 |

On a5N_min>2D : le minorant AC est strictement croissant pour tous les
N≥N_min. Une atteinte au minimum suffit donc à couvrir TOUS les profils.
Le §5 établit séparément la réalisabilité entière de ces minima.

## 3. Classe t=1 : réduction complète et témoin

Placer A en position0, B en positions1 à4. Noter i l’indicateur que A est
haut, p le nombre d’états0 parmi B et j la couche. La symétrie permute les
quatre B et échange les deux bas de A. Les orbites sont caractérisées par
(j,i,p), et S_e=−2+i+p+j/5. Le support adjacent exige i+p∈{1,2}.

Dans chaque couche, ordonner les quatre orbites (i,p) comme
(0,1),(0,2),(1,0),(1,1). Après moyenne par cette symétrie, TOUTES les
solutions des contraintes de degrés ont les masses

    couche1 : (d,4/5−d,1/5−d,d),    0≤d≤1/5 ;
    couche2 : (h,6/5−h,4/5−h,h),    0≤h≤4/5.

L’identité au sommet haut A impose R_AH=d+h−16/25=4/25, donc d+h=4/5.
Pour les sommets B de type0 et haut, respectivement,

    R_B0=8/25−(d+h)/4, R_BH=4/25−(d+h)/4.

Ils valent delta_v/5 dès que d+h=4/5 ; les autres sommets suivent par
symétrie et somme nulle dans chaque mode. Il existe tout un segment de
solutions. Choisir d=0,h=4/5 donne les cinq orbites positives suivantes,
avec poids uniforme dans chaque orbite :

| j | i | p | Cellules | Masse | Poids par cellule | S_e |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 0 | 2 | 24 | 4/5 | 1/30 | 1/5 |
| 1 | 1 | 0 | 1 | 1/5 | 1/5 | −4/5 |
| 2 | 0 | 1 | 24 | 4/5 | 1/30 | −3/5 |
| 2 | 0 | 2 | 12 | 2/5 | 1/30 | 2/5 |
| 2 | 1 | 1 | 12 | 4/5 | 1/15 | 2/5 |

Une orbite de masse x contribue aux degrés : haut A : xi ; chaque bas A :
x(1−i)/2 ; haut B : x(j−i)/4 ; état0 B : xp/4 ; état1 B :
x(4−j+i−p)/4. Le nombre de cellules est
2^(1−i)·binom(4,j−i)·binom(4−j+i,p). On retrouve les degrés de P et :

| Sommet | delta_v | R_1(v) | R_2(v) | Total |
| --- | ---: | ---: | ---: | ---: |
| A bas, l’un ou l’autre | −2/5 | 2/25 | −4/25 | −2/25 |
| A haut | 4/5 | −4/25 | 8/25 | 4/25 |
| B état0 | 3/5 | 2/25 | 1/25 | 3/25 |
| B état1 | −2/5 | −3/25 | 1/25 | −2/25 |
| B haut | −1/5 | 1/25 | −2/25 | −1/25 |

Les lois de sommes sont (−4/5:1/5,1/5:4/5) en couche1 et
(−3/5:4/5,2/5:6/5) en couche2. Leurs moyennes sont nulles et la variance
totale est16/25. Les deux conditions AC sont réalisées simultanément.

## 4. Classe t=2 : témoin unique après symétrisation

Placer les deux A en positions0,1 et les trois B en positions2 à4. Noter
u le nombre de hauts parmi A et v le nombre d’états1 parmi A. La symétrie
permute les A, permute les B et échange les deux bas de chaque B.
Alors S_e=1+u−v−3j/5. Le support adjacent exige u−v∈{−1,0} si j=1,
et u−v∈{0,1} si j=2. Il reste précisément trois orbites par couche :

| j | u | v | Cellules | Masse | Poids par cellule | S_e |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 0 | 0 | 12 | 1/5 | 1/60 | 2/5 |
| 1 | 0 | 1 | 24 | 2/5 | 1/60 | −3/5 |
| 1 | 1 | 1 | 16 | 2/5 | 1/40 | 2/5 |
| 2 | 0 | 0 | 6 | 2/5 | 1/15 | −1/5 |
| 2 | 1 | 0 | 24 | 2/5 | 1/60 | 4/5 |
| 2 | 1 | 1 | 24 | 6/5 | 1/20 | −1/5 |

Une orbite de masse x contribue aux degrés A : haut xu/2, état1 xv/2,
état0 x(2−u−v)/2. Dans un mode B : haut x(j−u)/3 et chaque bas
x(3−j+u)/6. Les contraintes de degrés imposent les masses de la table :
en couche1, la masse de(1,1) est2/5 puis celle de(0,1) est2/5 ; en
couche2, celle de(1,1) est6/5 puis celle de(1,0) est2/5. L’identité
propre est vérifiée dans toutes les coordonnées :

| Sommet | delta_v | R_1(v) | R_2(v) | Total |
| --- | ---: | ---: | ---: | ---: |
| A état0 | 1/5 | −1/25 | 2/25 | 1/25 |
| A état1 | −4/5 | −1/25 | −3/25 | −4/25 |
| A haut | 3/5 | 2/25 | 1/25 | 3/25 |
| B bas, l’un ou l’autre | 1/5 | 2/75 | 1/75 | 1/25 |
| B haut | −2/5 | −4/75 | −2/75 | −2/25 |

Les lois sont(−3/5:2/5,2/5:3/5) en couche1 et
(−1/5:8/5,4/5:2/5) en couche2 ; variance totale14/25. Nier delta et
conserver B traite t=3,4 avec les lois symétriques.

## 5. Graines et incrément5

Les graines aux paramètres q=3,4,5,6,7 ont les degrés de couche1 suivants :

| q | t | Degrés de couche1 par type de mode | Degrés hauts de couche2 |
| --- | ---: | --- | --- |
| 3 | 0 | cinq fois(0,0,0) | (4,4,4,4,4) |
| 4 | 1 | une fois(0,0,1), quatre fois(1,0,0) | (4,5,5,5,5) |
| 5 | 2 | deux fois(1,0,1), trois fois(1,1,0) | (5,5,6,6,6) |
| 6 | 3 | deux fois(1,2,0), trois fois(1,1,1) | (7,7,6,6,6) |
| 7 | 4 | une fois(2,2,0), quatre fois(1,2,1) | (8,7,7,7,7) |

q=3 est une graine combinatoire sur la frontière de stabilisation. Pour
réaliser chaque ligne, créer les singletons hauts de couche1 avec ces
multiplicités. Les degrés hauts de couche2 ont somme paire et maximum au
plus la moitié de cette somme ; ils sont donc réalisables par un multigraphe
sans boucle. Choisir les deux degrés restants les plus grands, les diminuer
de1 et répéter. La condition se conserve : les deux degrés choisis diminuent
et un troisième ne pouvait valoir la moitié de l’ancienne somme. Ces arêtes
fournissent les paires hautes. Ensuite, dans chaque mode et chaque couche,
affecter indépendamment l’état0 au nombre requis de places non hautes puis
l’état1 aux autres. Les degrés de couche2 sont les compléments à(q,q,q+1).
Tous les degrés requis sont non négatifs et leurs sommes sont correctes.
Le constructeur archive les cellules, multiplicités et ensembles hauts.

Pour H, prendre les cinq singletons hauts en couche1 et les dix paires de
K5 en couche2. Dans chaque mode, répartir les quatre places basses de
couche1 en deux0 et deux1, et les six places basses de couche2 en trois0 et
trois1. Alors

    d^(1)(H)=(2,2,1), d^(2)(H)=(3,3,4),
    marges(H)=(5,5,5), masses(H)=(5,10).

A_seed+jH réalise le même profil à q=q_seed+5j. Chaque classe modulo80
compatible avec ce résidu modulo5 possède donc aussi une graine, relevable
au-delà de2mT=30.

## 6. Récupération et conséquence pour l’écart entier

B0 a poids1/80 sur les80 cellules de E_1 et1/40 sur les80 cellules de E_2 ;
sa période suffisante IG est80. Fixer epsilon rationnel dans(0,1) et poser
B_epsilon=(1−epsilon)B+epsilon B0. Choisir D multiple de5 tel que
D B_epsilon soit entier. Pour TOUT q de la classe, écrire
q−q_seed=jD+5z avec0≤z<D/5, puis définir

    A_q=A_seed+zH+jD B_epsilon.

Les degrés et marges sont exactement corrects et A_q/q→B_epsilon. La
récupération connectée IG fournit la limite d’énergie à epsilon FIXE,
puis IG.17 permet epsilon↓0. Aucune famille sur une face singulière n’est
supposée optimale et aucun échange de limites n’est utilisé.

AC est atteinte et son minorant croît au-delà de N_min ; IG donne donc :

| t=(q−3) modulo5 | limite de q³(M_q−lambda_q) |
| --- | ---: |
| 0 | 0 |
| 1 ou4 | 25/5184 |
| 2 ou3 | 175/41472 |

La formule non nulle est c²N_min/(6·24/5). Si t=0, les graines relevées
ont les degrés GH entiers ; le critère d’égalité GH s’applique dans le
régime stabilisé. Les coefficients de déficit relatif de succès à l’échelle
q⁴ et absolu à l’échelle q⁹ sont cinq fois ces constantes. Aucune valeur
exacte générale à q fini ni classification des calendriers finis ne suit.

## 7. Tentative et contrôles exacts

L’hypothèse d’incompatibilité est réfutée par les témoins : la première
réduction donne le segment d+h=4/5 ; la seconde donne un tenseur invariant
unique satisfaisant déjà l’équation propre. Aucun solveur, flottant ou
argument d’infaisabilité numérique n’est employé. L’échec de cette tentative
sur m3,T5 ne concerne aucun autre paramètre.

Un candidat négatif est également conservé : dans la famille du §3, choisir
d=1/5,h=4/5. Toutes les marges, les sommes adjacentes et la variance16/25
restent correctes, mais d+h=1. Au sommet haut A, R_AH=9/25 au lieu de4/25 ;
le résidu (L_B−24/5)delta y vaut−1/5. Ce contrôle montre sur la même cible
pourquoi le seul contrôle de variance ne suffit pas. Il ne réfute pas
l’existence d’un autre B optimal pour ce profil.

`experiments/round19_obstruction/build.py` et `verify.py` emploient seulement
la bibliothèque standard et `fractions.Fraction`. Le second ne charge pas
le premier : il calcule l’action du Laplacien par les différences entre
toutes les paires de sommets d’une cellule, puis contrôle les15 coordonnées
propres dans chacune des4 classes. Il recalcule également lois de sommes,
variances, énergies,5 graines et H.

```bash
python3 experiments/round19_obstruction/build.py
python3 experiments/round19_obstruction/verify.py
```

Premier résultat : PASS, 4 témoins, 60 coordonnées propres, 358 cellules
dominantes archivées, 5 graines et 67 cellules de graines, 15 cellules dans H.
Le candidat à variance minimale mais identité propre fausse est contrôlé
séparément, puis injecté à la place d’un témoin valide pour vérifier son rejet.
Un seul processus de calcul simultané ; alarme590 secondes par commande.
Paramètres et éliminations conservés dans le certificat. Empreintes et
contrôles de corruption conservés dans le manifeste et le rapport du lot.
