# Exposition, CO et obligations des neuf cartes pures ligne

Statut : dérivation analytique et vérification rationnelle indépendantes,
contre-revue root favorable avant gel. Aucun alignement universel annoncé.

## Contrat et prix commun

Conserver IG/CP/PB : un même encodeur/transducteur pour toutes les préparations
et politiques adaptatives, action avant observation, label initial seulement,
m états persistants, horloge externe et aucune graine persistante gratuite.
Fixer m,T=3,r et la classe CP avant la limite de taille. On étudie des
couplages limites, jamais l'optimalité d'un noyau à taille finie.

Supposer huit populations positives, hard1000 strict, exactement une paire
dure utilisable. Les quatre colonnes du tétraèdre dur sont utilisables.
Les sept colonnes de la carte douce considérée sont tendues pour un même
dual ; leurs masses peuvent s'annuler. En particulier les deux paires douces
12/L0 et01/L1 sont tendues, donc u=z. Poser

    A=(0,X,y,y+z), S=(0,u,0,w),
    a=z/X=u/X∈(0,1), t=w/X>0, d=a(1−a),
    y/X=εh+Lh*t−a², η=y/X+a=εh+Lh*t+d.

Le prix partagé des lignes est π=z(y+z), doncπ/(zX)=η. Un cube doux
(I,J,K) de marque I=1 peut être tendu seulement si J+Kt≤η ; pour I=0,
il fautη≤J+Kt. Les neuf triplets cubes donnent les conditions suivantes.
Dans le tableau,η>0 suit déjà de la quadrique dure.

| Cartes | Cubes doux | Conditions faibles d'exposition |
|---|---|---|
|54|010,100,101|t≤η≤1|
|55|010,011,101|t≤η≤1|
|56|001,010,100|η≤min(1,t)|
|57|001,010,011|η≤min(1,t)|
|114|100,101,110|η≥max(1,t)|
|115|011,101,110|max(1,t)≤η≤1+t|
|166|101,110,111|η≥1+t|
|194|001,100,110|1≤η≤t|
|195|001,011,110|1≤η≤t|

Ces comparaisons, conjointes à SP51, donnent les contextes réellement
possibles ci-dessous. La comparaison t=1 est interdite pour hard01/10,
où elle rend la seconde paire dure utilisable ; elle reste admise pour00/11.

| Cartes | Contextes durs avant CO |
|---|---|
|54/55|00 avect≤d ;01 avect≤1−d<1|
|56/57|00 avect≥d|
|114|01 avect≥1−d ;10 avect≤1+d ;11 avect>0|
|115|01 avect≥1−d ;10 avecd≤t≤1+d|
|166|10 avect≤d<1 ;11 avect>0|
|194/195|10 avect≥1+d>1|

Les t=1 admis pour00/11 ne sont pas perdus par la normalisation informatique
order=0, qui signifie seulement que les lignes dures ne dépendent pas de t.
Les contextes faibles supplémentaires du sur-catalogue SC51 ne constituent
pas des réalisations effectives.

## Bornes CO sans positivité de toutes les masses

CO.1 utilise ΔR=R1−R0 et donne2g=1+Σ_j slope_j ΔR_j. Les catégories
sont positives, donc les moyennes existent, même si certaines cellules ont
masse nulle. CO.2 donne X,w≤1/2.

Pour S bas, les compagnons durs ont valeurs y+X,y+z,y,y+z, d'étendue X.
Les compagnons doux sont2y+nz : n∈{1,2} pour le singleton non marqué,
n∈{0,1} pour le marqué. DoncΔR_hard≥−X etΔR_soft≥−2z. Avec
f=2c/(3l)∈(0,1), on obtient

    X[2a(2−f)+f]≥1, a≥1/2,
    t≤a(2−f)+f/2=2a+f(1/2−a)≤2a.              (CO66)

La deuxième ligne utilise w=tX≤1/2 ; elle vaut pour les neuf cartes.
Elle ne remplace pas les équations complètes de stationnarité.

Pour S haut, les compagnons durs sont nX. Dans hard00,01 avect<1,
10 avect<1 et11, leurs différences conditionnelles sont au moins−X.
Les compagnons cubes doux, après soustraction de y, sont IaX+JX :

| Cartes | Valeurs, divisées par X | Borne ΔR_soft/X |
|---|---|---|
|54/55|a,1|≥−(1−a)|
|56|0,a,1|≥−1|
|57|0,1|≥−1|
|166|a,1+a|≥−1|
|194|0,a,1+a|∈[−1−a,−a]|
|195|0,1,1+a|∈[−1−a,−a]|

Avecβ1=c/(3r),β2=2h/(3r),β1+β2=1, ceci impose t≥1/2 pour56/57/166.
Pour54/55, la borne plus forte estt≥1/2+β2*a/2.
Par conséquent54/55 hard00 et166 hard10 sont exclus : leur exposition
demande t≤d≤1/4. Ces exclusions valent pour les deux signes et les masses
nulles. Pour194/195 hard10,t>1, ΔR_hard/X∈[−2,−1], d'où

    1/[2t+2β1+(1+a)β2]≤X≤1/[2t+β1+aβ2].

Enfin194/195 vérifientt≥1+d. CO66 implique alorsa>(√5−1)/2>8/13 :
en a=(√5−1)/2, le terme f(1/2−a)<0 rend t≤2a impossible.
Ce renforcement n'est pas nécessaire aux certificats sur demi-droite.

## Marges faibles et stationnarité

model.py reconstruit les matrices catégorielles5×5 et les deux solutions
affines de marges par RREF. Les seconds membres sont

    hard : (2,1,4α,2ρ,ρS,2αS),
    soft : (2,1,2α,2ρS,αS,4ρ),
    αS=α−sp, ρS=ρ+sq, p=1/l, q=1/r.

Chaque couche a une direction libre. Leurs formes VᵀDV s'annulent
identiquement pourV=(1,εh+Lh*t−a²,a,a,t), sans fixer t. Avec la matrice
normalisée à l'échelle9pq(p+q), A=VᵀM0V etB=3pq*b5ᵀV, la stationnarité
complète implique

    XA=3(p+q)B, XA_a=6(p+q)B_a, XA_t=6(p+q)B_t,
    Ga=2B_a*A−B*A_a=0, Gt=2B_t*A−B*A_t=0.

Aucune division parA,B ni déterminant. Les38 contextes signés reconstruits
concordent exactement avec le modèle root. Gt est affine en t. La matrice
peut être singulière ; le certificat utilise seulement ces conditions
nécessaires du point-selle.

## Obligations encore ouvertes

Après les exclusions166/194/195 et57−, restent54,55,56±,57+,114,115.
Les étiquettes compatibles avec un alignement ne sont pas des cartes déjà
alignées. Pour54/55 hard01, H0 exige encore t=a². Pour114/115 hard01,
la condition d'expositiont≥1−d>a² exclutH0 ; H1 est aussi impossible dans
ce contexte. Leur seul contexte compatible est hard10,t<1, oùH1 exige
encore t=2a−a². Les contextes t>1 et114 hard11 sont hors H0/H1. Les
contextes restants gardent une variable t libre.

Une colonne retirée qui cesse d'être tendue peut faire disparaître un
circuit. Aucune égalité ni exclusion d'un sur-support ne se transmet par
simple inclusion. La couverture H0∪H1, les cartes mixtes et sans circuit,
ainsi que les populations absentes, ne sont pas résolues ici. La borne
universelle32 reste inchangée ; aucun degré nouveau ni priorité historique.
