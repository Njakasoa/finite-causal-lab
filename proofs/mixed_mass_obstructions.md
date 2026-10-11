# MM74 — obstructions de marges et de masse pour les cartes mixtes

Statut : preuve analytique et certificats rationnels vérifiés, avec reconstruction
arithmétique indépendante et contrelecture analytique favorables. Aucune
formalisation compilée ni priorité historique nouvelle revendiquée.

## Contrat et portée

Conserver IG/CP/PB : un encodeur et un transducteur communs pour toutes les
préparations et politiques adaptatives, action avant observation, label initial
seulement, m états persistants, horloge externe, aucune graine persistante
gratuite. Fixer m,T=3,r et la classe CP avant la limite IG. Les transports
limites ne sont pas présentés comme des noyaux optimaux à taille finie.

Les huit populations entières sont strictement positives, c=2l−r>0 et
h=2r−l>0. Le support hard1000 est strict avec exactement une paire dure
utilisable. Les sept colonnes d’une carte douce sont tendues pour un même
dual. Les masses peuvent être nulles et la matrice énergétique singulière.
Aucune égalité n’est transmise à un sous-support dont les sept colonnes
cesseraient d’être tendues. Les deux angles a=z/X et b=u/X sont indépendants.

Les paramètres de populations sont α=a0/l, ρ=b0/r, p=1/l, q=1/r et s=±1,
avec αS=α−sp et ρS=ρ+sq. Les coordonnées sont
A=(0,X,y,y+z), S=(0,u,0,w), X>max(z,u)>0, w>0, t=w/X.
La reconstruction énergétique MX72 et sa positivité B>0 sont conservées.

## Dix branches signées impossibles par les seules marges

Les covecteurs de huit catégories dans
experiments/round74_analytic/margin_certificate.json donnent une combinaison
à coefficients non négatifs des quatorze masses égale aux quantités suivantes.

| Branche | Combinaison égale à |
|---|---|
|49−, 51−|−6q|
|109+|−2p−4q|
|145−|−6p−8q|
|165−|−2p−8q|
|189−, 191−, 193−, 207−, 209−|−2q|

Chaque membre droit est strictement négatif puisque p,q>0. Par exemple,
pour145−, en notant h les masses dures et v les masses douces,

    2h_cube010 + 2h_line01 + 2v_cube010 + 7v_cube011 + 2v_line00
        = −6p−8q < 0.

Ces identités sont reconstruites directement depuis les incidences des huit
catégories et les marges ; elles n’utilisent ni énergie ni intégralité au-delà
de p,q>0. Elles rendent explicites des conséquences des données SC51 déjà
archivées. Elles ne constituent pas un nouveau catalogue ni une nouveauté
externe établie. Un seul signe fermé ne ferme pas une étiquette entière.

Le raccord global des colonnes tendues au support effectif est celui de MX72.
Les éventuelles lignes supplémentaires sur a=b gardent des poids non négatifs
pour les témoins concernés, sauf109+. Pour109+, la ligne10 ajoutée aurait
poids−1 : on n’applique donc pas le témoin à cette union. Son support est
l’union116, déjà exclue séparément par DL65 sous le même contrat. Aucune
masse additionnelle n’est silencieusement supprimée.

## Cartes144 et145 : contradiction de masse au stationnaire

Pour ces deux cartes, la paire dure est(0,1), la fibre douce(1,0) et la
paire douce(0,0). Le circuit donne exactement t=1+ab et y/X=1, donc t>1.
Cette paire douce ne crée aucune ligne additionnelle sur a=b ; le raccord
MX72 donne le contenu effectif du support à sept cellules.

Avec les notations MX72,

    A=V·Mhat·V, B=C·V, Ga=2B_a A−B A_a, Gb=2B_b A−B A_b,
    Js=3(p+q)(2p−q)>0, Dsoft=a Js B>0,
    N00=Dsoft(1−αS)−Ns.

N00 est le numérateur de la masse douce ligne00. La stationnarité complète
impose Ga=Gb=0 et la non-négativité des masses impose N00≥0. Ces conditions
restent nécessaires quand cette masse s’annule ; aucun inverse de Mhat
n’intervient.

Le certificat utilise, sur chaque simplexe de profils,

    P=−N00+c Ga+d Gb.

Pour144+ et145+, c=d=0. Pour144−, les multiplicateurs sont des entiers
constants par simplexe, donnés dans certificate.json. Ils ne dépendent pas
d’un point choisi sur une grille.

| Branche | Simplexes de profils | Degrés angulaires |
|---|---:|---|
|144−|27|(3,3)|
|144+|28|(2,2)|
|145+|35|(2,2)|

Les domaines fermés contiennent tous les profils entiers physiques : bornes
issues des huit populations et projections complètes des intervalles de
masses. Leur énumération rationnelle de sommets et leur triangulation sont
reconstruites indépendamment. Les deux angles parcourent tout(0,1)².

Les 329 670 positions de coefficients Bernstein sont non négatives, dont
310 915 positives. Les 79 faces sans coefficient positif sont entièrement
contenues dans p=0, q=0, 2q−p=0 ou 2p−q=0. Elles sont exclues par le contrat
physique strict. Les bases angulaires sont toutes positives dans le carré
ouvert. Il en résulte P>0 pour chaque profil physique, y compris aux
frontières de masses nulles. La conversion inverse retrouve les polynômes
avant transformation.

Au stationnaire, P=−N00≤0 : contradiction. Cette preuve exclut144−,144+
et145+. Avec l’obstruction marginale145−, les deux étiquettes144 et145 sont
fermées pour les deux signes, sous le contrat énoncé.

## Limites et vérifications

Les recherches de multiplicateurs étaient bornées ; les certificats trouvés
et vérifiés couvrent leurs domaines entiers. Un coefficient négatif rencontré
pendant la découverte est un échec de certificat, pas un contre-exemple
physique. Toutes ces tentatives sont conservées dans le lot constructeur.

Le témoin48− du lot analytique montre que quatre intervalles extrémaux de
compagnons, traités séparément, peuvent satisfaire les quatre équations CO
sans donner de masses communes ni de stationnarité complète. Il ne réfute
aucune conjecture sur les optima.

Après les deux exclusions, restent28 étiquettes mixtes,24 hors H0∪H1,
avec quatre compatibles113,161,164,165 sans existence ou optimalité prouvée.
Restent47 obligations signées, dont40 hors H0∪H1.
Neuf des dix obstructions signées concernent les étiquettes encore ouvertes.
Les 158 supports sans circuit, populations absentes et raccord global restent
ouverts. Borne universelle32 et degré maximal certifié6 inchangés. Une
percée majeure externe n’est pas établie par ce jalon.

Le raccord indépendant reconstruit42 domaines de duals et294 colonnes hors
support, diagonales incluses. Seize corruptions ciblées sont rejetées, dont
la suppression d’un multiplicateur nécessaire avec une empreinte polynomiale
cohérente. Le rejeu global recalcule les listes rationnelles complètes ; les
empreintes ne remplacent pas ces calculs. Voir experiments/round74/reproduce.py
et experiments/round74_review/audit.md.
