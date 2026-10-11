# SP51 — réduction stricte des supports à une seule paire dure

Travail local round51, base07b583d. Preuve analytique et contrôles rationnels
séparés ; contre-revue analytique root favorable, consignée dans
[la revue dédiée](../experiments/round51/sp51_root_review.md). Aucune exclusion
énergétique universelle, irrationalité, nouveauté historique ni formalisation
compilée annoncée. Dépendances : FD.2–5, HM.3 et ST.1–4.

## SP51.1 — Contrat et portée

Conserver IG/CP/PB : UN encodeur et transducteur communs à toutes les
préparations et politiques adaptatives ; action avant observation ; label
seulement initial ; m états persistants ; horloge externe ; aucune graine
persistante extérieure gratuite. Fixer m,T,r et une classe CP de q avant
la limite. Il ne s'agit pas d'un noyau optimal à q fini.

Supposer T=3,k=1,l=m−r,c=2l−r>0,h=2r−l>0, profil canonique A2/S1 et
huit populations positives. Soit un point-selle global invariant dont la
couche1 est strictement dure :

    x>max(z,u), z,u>0.

Les coordonnées FD sont A=(0,x,y,y+z), S=(0,u,0,w). ST.3 donne w>0.
Poser a=z/x,b=u/x,t=w/x ; alors 0<a,b<1,t>0.

On suppose exactement UNE paire de lignes dure utilisable, notée
(n,n+1)=(εh,εh+1) dans la ligne Lh. Le cube dur est le tétraèdre1000
ou1110 dont les quatre colonnes sont utilisables. Une colonne utilisable
reçoit une masse positive dans au moins un transport optimal à p fixé.
Les marges de chaque couche sont conservées séparément.

Les conclusions ci-dessous ne requièrent aucune égalité w=x et ne
prétendent pas qu'un des supports restants soit énergétiquement optimal.
L'hypothèse de point-selle n'est utilisée que pour ST.3 et ST.6.

## SP51.2 — Insertion dans les lignes et six motifs exacts

**Lemme d'insertion.** Dans une couche, supposer qu'une paire consécutive
(ε,ε+1) d'une ligne L est utilisable et que la marge de l'autre ligne
1−L est positive. Toute colonne TENDUE de cette autre ligne est alors
utilisable. Cette assertion ne demande pas un tétraèdre cube.

Choisir un transport optimal positif sur les deux colonnes de la paire,
et une colonne n de l'autre ligne de masse positive. Un tel transport
s'obtient par moyenne de transports témoins. Si n′ est une autre colonne
tendue de cette autre ligne, effectuer la variation de masses

    +d en(n′,1−L), −d en(n,1−L),
    +d(n′−n) en(ε,L), −d(n′−n) en(ε+1,L).

Elle conserve les masses des deux lignes et le moment total n. Les
marges cube sont inchangées. Toutes les masses déjà positives le restent
pour d>0 assez petit ; la nouvelle colonne reçoit d>0. Un dual optimal
est nul sur toute colonne utilisable et sur la colonne tendue considérée,
donc le coût de cette variation est nul. Le transport modifié est optimal.

Ce lemme s'applique simultanément à toutes les colonnes tendues : on peut
moyenner les transports construits. Avec les huit populations positives,
les deux marges de ligne sont positives dans chaque couche.

Dans la couche dure, la convexité stricte en n interdit trois colonnes
tendues dans une ligne ; toute paire tendue est consécutive. HM.3 et le
lemme d'insertion montrent que les seuls vrais motifs à UNE paire sont :

|Paire(εh,Lh)|Ligne L0|Ligne L1|Condition sur t|
|---|---|---|---|
|(0,0)|01|0|t>0|
|(0,1)|1|01|0<t<1|
|(1,0)|12|1|0<t<1|
|(1,1)|2|12|t>0|
|(1,0)|12|0|t>1|
|(0,1)|2|01|t>1|

En particulier, pour(εh,Lh)=(1,0) ou(0,1), t=1 expose la seconde
paireP10 et la rend forcément utilisable. Elle ne peut être écartée comme
« forcée nulle » sous ce contrat. Ce cas relève de TP50, pas de la branche
à une seule paire. Le tableau permet encore t=1 pour(0,0) et(1,1).

Les24 supports formés du tétraèdre dur, d'une paire et d'une colonne
arbitraire de l'autre ligne ont aussi le rang de marges complet6. Cette
vérification exacte est un contrôle supplémentaire ; la preuve d'insertion
précédente suffit et ne repose pas sur ce comptage.

## SP51.3 — Unicité de la fibre douce lorsqu'une liaison mixte existe

Dans la couche2 douce, les coordonnées cube sont(z,x,w), celles des
lignes(z,u). Son prix partagéπ2 vérifie, pour une fibre complète(J,K),

    π2=z(Jx+Kw),

et pour une paire douce(ε,ε+1) dans la ligne L,

    π2=z(y+uL+εz).

Une liaison mixte utilise précisément une telle fibre complète et une
telle paire, toutes deux utilisables. ST.6 donne K=1−Lh pour CHAQUE
liaison. Dès qu'une paire douce utilisable existe, toute fibre complète
utilisable peut former un circuit mixte avec elle. Toutes ces fibres ont
donc ce mêmeK. Puisque leur prixπ2 est commun et zx>0, elles ont aussi
le mêmeJ. Ainsi :

> S'il existe au moins une liaison mixte douce utilisable, il existe
> exactement UNE fibre complète douce utilisable. Toutes les liaisons
> partagent ses deux marques(J,K), avec K=1−Lh.

Cette assertion n'est pas étendue au cas SANS paire douce utilisable.
Dans ce cas ST.6 ne contraint pasK, et plusieurs fibres complètes peuvent
subsister dans le support cube.

Si deux liaisons mixtes distinctes existent, elles utilisent deux paires
douces différentes. Chaque ligne n'en contient au plus une. Les deux
lignes sont donc L0,L1. Soustraire les égalités de prix donne

    (ε0−ε1)z=u.

Comme z,u>0 et ε0,ε1∈{0,1}, nécessairement ε0=1,ε1=0 et u=z.
Les deux paires douces sont exactement12/L0 et01/L1. Réciproquement,
ces deux paires tendues ont le même prix lorsque u=z ; leur utilisabilité
requiert encore les marges et la positivité.

Ce résultat précise ST.7 : la possibilité algébrique x=u+z de cette
équation n'est PAS produite par deux liaisons simultanées, car leur prix
commun imposeΔJ=0. Une égalité accidentelle x=u+z au potentiel optimal
reste possible ; elle n'est ici ni exclue ni déduite du support.

## SP51.4 — Réduction exacte des collisions1000

Écrire qεL=−ab+bL+aε. Pour 0<a,b<1,

    q00=−ab ∈(−1,0),
    q01=b(1−a), q10=a(1−b), q11=a+b−ab ∈(0,1).

L'égalité entre le prix d'une fibre complète douce(J,K=1−Lh) et celui
d'une paire douce(ε,L) impose

    t=εh−J+qεL                  si Lh=0,
    t=J−εh−qεL                  si Lh=1.

Parmi les32 quadruplets(εh,Lh;J;ε,L), exactement16 donnent t>0 sur
tout le domaine ouvert0<a,b<1. Les16 autres donnent t<0 partout. Les
16 candidats positifs sont :

|Paire dure(εh,Lh)|J|Paires douces(ε,L) possibles|Intervalle de t|
|---|---|---|---|
|(0,0)|0|01,10,11|(0,1)|
|(1,0)|0|00|(0,1)|
|(1,0)|0|01,10,11|(1,2)|
|(1,0)|1|01,10,11|(0,1)|
|(0,1)|0|00|(0,1)|
|(0,1)|1|00|(1,2)|
|(0,1)|1|01,10,11|(0,1)|
|(1,1)|1|00|(0,1)|

Ici01 désigne(ε,L)=(0,1), etc. Ce tableau donne des conditions
NÉCESSAIRES de collision, pas la faisabilité de leurs marges ni leur
stationnarité. Il montre en particulier qu'une liaison mixte impose t≠1.

Si les deux paires douces sont utilisables, u=z donne a=b et leur prix
coïncide. Poser v=a(1−a)∈(0,1/4]. Il reste exactement quatre candidats :

|Paire dure|Fibre(J,K)|t|Motif de lignes dures|
|---|---|---|---|
|(0,0)|(0,1)|v|01;0|
|(1,0)|(0,1)|1+v|12;0|
|(1,0)|(1,1)|v|12;1|
|(0,1)|(1,0)|1−v|1;01|

Le rang de la quadrique dure devient au plus3 sur u=z : FD/AW donnent
alors conditionnellement des témoins dans un corps de degré≤4. Cela ne
prouve ni rationalité ni existence d'un optimum irrationnel.

## SP51.5 — Complément1110 et contrôles

La complémentation FORMELLE des marques conserve a,b,t et envoie

    Y=y/x ↦1+t−a−b−Y,
    (εh,Lh)↦(1−εh,1−Lh),
    (J,K)↦(1−J,1−K), (ε,L)↦(1−ε,1−L).

Elle transforme1000 en1110. Les16 collisions et quatre doubles collisions
sont transférées par cette identité complète des coûts et marges. Elle
n'affirme pas qu'une classe CP complémentaire des mêmes(m,r) soit réalisable.

Le lot experiments/round51_single_pair/ vérifie en arithmétique rationnelle
les24 rangs complets,24 directions d'insertion,64 équations de collision,
32 signes positifs et32 signes négatifs, huit candidats doubles, les
compléments et les coefficients multi-affines de signe. Les plages ouvertes
sont prouvées par les coefficients Bernstein de degré(1,1), pas par une grille.
Le contrôleur n'importe aucun constructeur ni vérificateur historique.

La rationalité générale, l'exclusion énergétique des six motifs et les
populations absentes demeurent ouvertes. Les résultats sont structurels.
