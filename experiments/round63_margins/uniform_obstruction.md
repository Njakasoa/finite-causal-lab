# PC63.218–219 — obstruction uniforme des deux cartes pure cube

Statut : preuve analytique et certificat rationnel exact ; contre-revue
analytique root favorable et transformations polynomiales indépendantes
favorables. Aucune formalisation compilée ou nouveauté historique
n'est revendiquée.

## 1. Contrat et énoncé

Conserver IG/CP/PB : un encodeur et un transducteur communs aux préparations et
politiques adaptatives, action avant observation, label initial seulement,
m états persistants, horloge externe et aucune graine persistante extérieure
gratuite. Fixer m,T=3,r et la classe CP avant la limite de taille. Les couplages
étudiés sont des incidences limites avec marges séparées par couche ; ce ne sont
pas directement des noyaux à taille finie.

Poser l=m−r, c=2l−r>0, h=2r−l>0. Le profil A2/S1 a populations entières

    A=(l−a0,a0,r−b0,b0),
    S=(l−a0+s,a0−s,r−b0−s,b0+s),  s∈{−1,1},

toutes strictement positives. Poser p=1/l,q=1/r,α=a0/l,ρ=b0/r,
αS=α−sp et ρS=ρ+sq. Les lettres a,b ci-dessous désignent uniquement les
ratios de potentiels z/X,u/X, jamais les nombres a0,b0.

Supposer que le potentiel invariant brut vaut

    A:(0,X,y,y+z),  S:(0,u,0,X),
    0<z,u<X,  y=2X−zu/X.

La couche dure a sur-support cube100,010,001,011 et lignes20,11,21. La
couche douce a lignes00,01 et l'un des deux sur-supports cube suivants :

| Carte SC51 | Cubes doux |
|---|---|
|218|001,010,100,101,110|
|219|001,010,011,101,110|

**Théorème conditionné aux cartes.** Aucun point-selle énergétique global
canonique ne satisfait ces hypothèses, pour aucun des deux signes. Les masses
des cellules peuvent s'annuler, dans les deux couches. L'exclusion vaut ainsi
pour les sous-supports qui conservent les égalités de potentiel indiquées.
Elle ne suppose pas les sept colonnes douces toutes utilisables et conserve
les éventuels Laplaciens singuliers.

L'énoncé ne constitue pas une classification de toutes les faces T=3. La
couverture générale des optima par H0∪H1 reste une question distincte. Le cas79
est traité par PC62.79 ; le présent certificat n'exclut pas la carte78.

## 2. Domaine fermé nécessaire des profils

Diviser les masses de couche1 par c/3 et celles de couche2 par h/3. Avec
C0=2−2ρ−2αS, q00=C0+θ et ν=4α−q00, la solution générale des marges
dures est

| Cellule |100|010|001|011|20|11|21|
|---|---|---|---|---|---|---|---|
| Masse |q00|2ρ−θ|2αS−θ|θ|1−ρS|2−ν|ν−2+ρS|

Les quatre combinaisons de masses non négatives ci-dessous imposent

    cube100+ligne21       =4α+ρS−2≥0,
    cube011+ligne21       =4α+2αS+2ρ+ρS−4≥0,
    (cube010+ligne11)/2   =2−2α−αS≥0,
    (cube001+ligne11)/2   =2−2α−ρ≥0.                 (1)

Les solutions générales douces, avec la liberté φ conservée, sont

| Carte |001|010|100 ou011|101|110|00|01|
|---|---|---|---|---|---|---|---|
|218|2−2α−4ρ+φ|2α−φ|2−2α−2ρS|−2+2α+4ρ+2ρS−φ|φ|1−αS|αS|
|219|2−2α−4ρ+φ|2−2ρS−φ|−2+2α+2ρS|4ρ−φ|φ|1−αS|αS|

Pour218, les masses cube100, cube001+cube010 et cube101+cube110 donnent

    α+ρS≤1, ρ≤1/2, α+2ρ+ρS≥1.                    (2a)

Pour219, cube011 et cube001+cube010 donnent

    α+ρS≥1, α+2ρ+ρS≤2, donc ρ≤1/2.               (2b)

Il suffit que ces inégalités soient nécessaires ; aucune équivalence
supplémentaire de faisabilité n'est présupposée. Elles sont aussi compatibles
avec l'élimination exacte des masses archivée en62.

La positivité entière des populations impose

| s | Bornes nécessaires |
|---|---|
|+1|α≥2p,1−α≥p,ρ≥q,1−ρ≥2q|
|−1|α≥p,1−α≥2p,ρ≥2q,1−ρ≥q|

Ajouter p≥0,q≥0,2p−q≥0,2q−p≥0, puis(1) et(2). On obtient quatre
polytopes rationnels fermés P_index,s dans R⁴, d'ordre(α,ρ,p,q).
Ils contiennent tous les profils physiques des cartes. Les bornes de
populations donnent 0≤α,ρ≤1 et 0≤p,q≤1/3 : les domaines sont bornés.
Les vrais profils satisfont en outre

    p>0, q>0, 2p−q>0, 2q−p>0.                     (3)

Aucune congruence CP n'est utilisée ; le domaine certifié est plus large que
les classes réellement réalisables.

## 3. Borne stationnaire du singleton bas

CO.2 donne X≤1/2 à un point-selle global. La preuve détaillée ST63 figure
dans singleton_bound.md. Dans les cubes durs, la somme des deux compagnons A
est y+X,y+z,y,y+z, donc son étendue vaut X. Dans les lignes douces00,01,
cette somme vaut constamment2y. Avec ΔR=R1−R0, la pente dure S bas étant
2c/(3l), CO.1 donne

    2u=1+[2c/(3l)]ΔR_hard,  ΔR_hard≥−X,
    u≥1/2−cX/(3l).

Par conséquent b=u/X≥(p+q)/(3q). Puisque b<1 et2q−p>0, il existe
t∈[0,1) tel que

    b=[p+q+(2q−p)t]/(3q).                          (4)

Cette condition n'utilise ni la positivité de toutes les masses ni une
hypothèse d'inversion du Laplacien. Les deux populations S bas positives
suffisent à définir les conditionnelles.

## 4. Équation tangentielle sans inversion

Poser a=z/X∈(0,1), b=u/X∈(0,1), Y=2−ab et V=(1,Y,a,b,1). Avec la
matrice physique projetée M et la charge b5 de CH.4/FD, définir

    Ahat=9pq(p+q)VᵀM(θ=φ=0)V,
    Bhat=3pq b5ᵀV,
    Ga=2 Bhat_a Ahat−Bhat Ahat_a.                  (5)

Les formules exactes des moments sont celles de universal_polynomial.py,
gelé en62. check.py les reconstruit à nouveau, coefficient par coefficient,
depuis les huit catégories et les marges de chaque carte. Les deux variations
de masse θ,φ s'annulent identiquement sur la surface V, donc aussi après
dérivation par a. Les libertés restent présentes dans le couplage ; mettre
θ=φ=0 dans le moment ne choisit pas des masses physiques particulières.

De M(XV)=b5, prendre les produits avec V et V_a pour obtenir

    X Ahat=3(p+q)Bhat,  X Ahat_a=6(p+q)Bhat_a.

D'où XGa=0 et Ga=0, car X>0. Aucun déterminant, Ahat, Bhat ou masse
n'est inversé. La stationnarité complète implique donc cette équation même
dans les cas singuliers.

## 5. Certificat de positivité sur le domaine continu

Substituer(4) dans Ga et multiplier par(3q)³>0. Le polynôme résultant
P_index,s(α,ρ,p,q,a,t) a degré total10 dans les quatre paramètres de profil,
et degrés1 et3 dans a,t. Le fichier stronger_bound.py construit exactement
ce polynôme ; aucune évaluation sur une grille de profils ne remplace une
identité polynomiale.

Les quatre polytopes sont couverts par des simplexes rationnels. coverage.py
vérifie indépendamment tous leurs sommets par intersection des quadruplets
de contraintes, toutes leurs facettes et les chaînes de bords orientées,
récursivement jusqu'aux sommets. Les simplexes ont une orientation positive
dans leur espace affine et leurs frontières intérieures s'annulent. Chaque
facette convexe est couverte récursivement avec multiplicité1 ; cela certifie
la couverture du domaine, sans trous. Le constructeur de triangulation de62
n'est pas importé par ce contrôle indépendant.

Sur chaque simplexe, utiliser les cinq coordonnées barycentriques λ_i et
la base de Bernstein simpliciale de degré10, puis les bases d'intervalle de
degrés1 et3 dans a,t. Le calcul exact donne

| Carte,s | Sommets | Simplexes | Coefficients >0 | Coefficients =0 |
|---|---:|---:|---:|---:|
|218,−1|21|35|233408|46872|
|218,+1|15|18|98280|45864|
|219,−1|5|1|2240|5768|
|219,+1|20|29|212688|19544|

Soit664664coefficients, tous non négatifs. Les coefficients, échelles
positives, empreintes et ancres de stricte positivité sont reproductibles par
check.py ; verification.json conserve leurs comptes et empreintes.

Pour rendre la stricte positivité valable même aux marges de masse, le
contrôleur inspecte les31sous-faces non vides de chacun des83simplexes.
Sur une face, deux possibilités sont vérifiées exactement :

1. Une contrainte de(3) y est identiquement nulle : cette face ne contient
   aucun profil physique.
2. Un coefficient strictement positif a un support barycentrique inclus dans
   cette face et un indice de Bernstein t égal à0.

Pour un point physique, considérer la plus petite face du simplexe qui le
contient : ses coordonnées barycentriques sont toutes strictement positives.
La seconde possibilité fournit une base simpliciale strictement positive.
Les deux bases d'indice a sont strictement positives puisque0<a<1 ; la
base d'indice t=0 vaut(1−t)³>0, y compris àt=0. Ainsi P_index,s>0 sur
tout le domaine physique, y compris les frontières de marges. Il s'ensuit
Ga>0, en contradiction avec(5).

La conversion est auditée par reconstruction inverse de la totalité des
coefficients de puissance, par différences finies. Le contrôle root séparé
reconstruit aussi indépendamment la substitution(4) et la substitution affine
monomiale, puis la conversion inverse sur les83simplexes. Ces vérifications
sont des identités exactes de polynômes, pas des tests flottants de signe.

## 6. Portée

Ce résultat ferme218 et219, chacun pour s=−1 et s=+1, avec masses nulles
admises. Il s'ajoute à79 en62. Il ne ferme pas à lui seul78 ni la branche
générale à une paire dure. Il ne démontre pas H0∪H1 pour tout T ou même
pour tout T=3 ; un tel raccord nécessiterait la couverture complète des cartes
pertinentes. La borne générale établie de degré32 n'est pas remplacée ici.
Il ne donne aucun énoncé sur la mémoire d'un transducteur à taille finie.
