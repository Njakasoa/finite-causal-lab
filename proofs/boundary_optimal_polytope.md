# Tous les optima du profil de bord m8,T3,r3

Boucle23. Complément au certificat AO.3, à profil fixé seulement. Même
contrat IG/CP, préparations et politiques arbitraires, encodeur/transducteur
communs, action avant observation, m états persistants et horloge externe.
Aucune constante globale sur les autres profils ni nouveauté établie.

## OP.1 — Le polytope exact des optima

Conserver les catégories, numéros d’orbites, potentiel rationnel h et énergie
E=213083/95243 d’AO.3. Alors l’ensemble de TOUS les optima dans le polytope
comprimé P est exactement

    P*={w>=0 : Aw=b, Q_w h=f}.                         (OP.1)

En effet, le dual global archivé donne, pour tout w∈P,

    E(w)>=2f·h−h'Q_w h>=E.

Si E(w)=E, les deux inégalités sont des égalités. Le potentiel h maximise
alors le quadratique définissant E(w), donc Q_w h=f. Réciproquement cette
équation donne E(w)=f·h=E, y compris en présence d’un noyau. Le raisonnement
s’entend sur le sous-espace des jauges ; les certificats vérifient ici
l’égalité dans toutes les coordonnées. OP.1 est un polytope rationnel.
Ce principe utilise la dualité classique du c-optimal design ; les supports
maximaux et polytopes optimaux sont aussi attribués dans literature/round23.md.

## OP.2 — Un trapèze rationnel

Poser x=w9, y=w14, puis

    t=30033/27409,
    u=1611388/1233405−t x,
    v=291389/411135+t y.

Tous les optima, et eux seuls, sont donnés par

    0<=y<=1/15,       0<=x<=1/9+y,                    (OP.2)

et les masses suivantes ; toutes les masses non listées sont nulles :

| Orbite | Masse |
|---|---|
| 0 | 7/45+x−y |
| 1 | 1/9−x+y |
| 2 | u+v−49/45 |
| 3 | 2/5 |
| 5 | 154/45−u−v |
| 8 | 4/15−x |
| 9 | x |
| 11 | 14/9−u |
| 12 | 98/45 |
| 13 | u |
| 14 | y |
| 15 | 1/15−y |
| 17 | 14/15−v |
| 19 | v |

Preuve exacte : les21programmes linéaires coordonnés donnent des bornes
primales/duales égales ; les seules coordonnées pouvant être positives
sont les14du tableau. Le système OP.1 restreint à ces coordonnées a rang12,
donc dimension affine2. Sa réduction rationnelle donne le tableau.
La positivité des coordonnées1,9,14,15 impose exactement OP.2.
Pour la réciproque, les quatre coins

    (0,0), (1/9,0), (8/45,1/15), (0,1/15)

ont toutes leurs masses non négatives et satisfont OP.1 par substitution
rationnelle. Toute combinaison convexe conserve ces propriétés. Les
paramètres étant récupérables par w9,w14, la représentation est injective.
Tous les autres coefficients du tableau sont strictement positifs aux
quatre coins, donc partout sur ce trapèze. Son intérieur donne le support
optimal maximal de14orbites. Ses quatre sommets et ses arêtes décrivent
les supports optimaux plus petits.

Les autres profils restent hors de cette classification. Les distributions
non symétrisées ne sont pas toutes décrites par ces masses : OP caractérise
les optima du problème comprimé, dont le minimum égale celui du problème
complet par symétrisation. Il ne classe pas chaque calendrier entier à q fini.

## OP.3 — Vérification

`experiments/round23/boundary_optima.json` contient les21bornes duales, un
point strictement positif sur le support maximal, le système affine et les
quatre sommets. Le vérificateur séparé reconstruit Q_w h=f, contrôle tous
les duaux, le rang et les intersections des contraintes en dimension2.
Quatre altérations sont rejetées. Le générateur utilise seulement Fraction
et le solveur linéaire rationnel déjà présent. L’argument universel sur ce
profil découle d’OP.1–2 ; aucune extrapolation d’un balayage numérique.
