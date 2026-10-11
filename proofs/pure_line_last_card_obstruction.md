# PL71 — exclusion de la dernière carte pure ligne114−

Statut : preuve analytique contre-relue favorablement et certificats
rationnels exacts. Avis et contrôles consignés dans reports/round71_review.md.
Aucune formalisation compilée ni priorité historique annoncée.

## Énoncé et portée

Sous IG/CP/PB,T=3,huit populations entières strictement positives,
c=2l−r>0,h=2r−l>0,hard1000 strict et exactement une paire dure
utilisable, aucun point-selle énergétique global ne peut avoir l'une des
neuf cartes pures ligne54,55,56,57,114,115,166,194,195, avec ses sept
colonnes douces tendues pour un même dual. Masses nulles et matrices
énergétiques singulières sont admises.

La présente preuve exclut le dernier cas114− laissé par PL66–PL70.
Elle ne se transmet pas à un sous-support où une colonne cesse d'être
tendue. Les42cartes mixtes,158sans circuit,populations absentes et raccord
global restent des obligations distinctes. H0∪H1 demeure ouvert ; borne
universelle32 et degré maximal certifié6 inchangés. Il s'agit d'un progrès
uniforme interne, sans percée majeure externe établie.

Conserver un encodeur/transducteur commun pour toutes les préparations
et politiques adaptatives, action avant observation, label initial seulement,
m états persistants, horloge externe et aucune graine persistante gratuite.
Fixer m,T,r et la classe CP avant la limite IG. Les couplages limites ne
sont pas des noyaux optimaux à taille finie. La coordonnéeq=1/r ci-dessous
est distincte du paramètre de taille IG.

## Réduction entière et domaines fermés

PL66–PL70 laissent seulement114−,hard10,t>1,l≠r. La preuve
pure_line_integer_profile_reduction.md et son certificat26cellules ferment
A=a0≥2 ainsi que A=1,k=r−b0=1 ou4. Il ne reste que

    A=1, k∈{2,3}, α=p, ρ=1−kq,
    z=p/q=r/l, q>0, a∈[1/2,1), t>1.                 (PL71.4)

La variablez est ici le rapport de tailles, distinct de l'ancien contraste
égal àaX. Les marges70 donnent

    z≥(3k+1)/8, z<2, (4k−2z)q≤1.

Les populations entières avec A=1 donnent l≥3, donc p=zq≤1/3 et
3zq≤1. Les trois domaines fermés suivants couvrent tous les profils de
(PL71.4), en conservant éventuellement des points supplémentaires :

| k | Intervalle z | L(z) | Substitution q |
|---|---|---|---|
|2|[7/8,8/5]|8−2z|v/L(z),0≤v≤1|
|2|[8/5,2]|3z|v/L(z),0≤v≤1|
|3|[5/4,2]|12−2z|v/L(z),0≤v≤1|

Pour k=2, les bornes8−2z et3z se croisent exactement en z=8/5.
La première domine sur le premier segment, la seconde sur le second.
Ainsi q≤min(1/(8−2z),1/(3z)) y est couvert. Les segments se recouvrent
sur leur frontière, sans trou. Pour k=3, conserver seulement la borne
12−2z élargit le domaine et reste suffisant. Dans les trois domaines,
L(z)>0, y compris aux extrémités. Les frontières q=0 etz=2 appartiennent
à la fermeture mais ne sont pas des profils physiques.

## Trois identités nécessaires sans division par une pente

Conserver la normalisation matricielle de PL68/PL69 et écrire

    angular=A0+A1t, radial=R0+R1t, N_h=N0+N1t,
    T0=1+a−a²,
    E=A0R1−A1R0,
    Fexp=A0+A1T0,
    Fθ=A1N0−N1A0.

Les sources sont reconstruites depuis les supports et les moments
catégoriels, avec leurs masses distinctes. Elles ne remplacent pas ces
masses par des poids égaux. Les identités polynomiales sont

    E=R1*angular−A1*radial,
    Fexp=angular+A1*(T0−t),
    Fθ=A1*N_h−N1*angular.                           (PL71.5)

À un candidat stationnaire, angular=radial=0. L'exposition faible de114
impose η≥max(1,t), avec η=1+a(1−a)=T0 en hard10 ; donc t≤T0.
La masse dure θ=hardcube011 satisfait N_h=HCθ≥0, avec H,C>0.

Après avoir prouvé A1>0, les identités(PL71.5) imposent alors

    E=0, Fexp≥0, Fθ≥0.                             (PL71.6)

Aucune division par A1,N1 ou un déterminant n'est nécessaire. La stricte
positivité de θ n'est pas requise. Les autres signes de masses et CO
pourraient renforcer ces conditions mais ne sont pas utilisés dans les
trois séparateurs ci-dessous.

## Certificat strict d'exposition et de masse dure

Après α=p=zq,ρ=1−kq, les divisions monomiales suivantes sont exactes,
vérifiées par multiplication retour :

| Source P | eP : facteur q retiré | dP : puissance de L |
|---|---|---|
|A1|4|3|
|E|9|5|
|Fexp|5|2|
|Fθ|9|4|

Définir le polynôme transformé

    P_hat=L(z)^dP * [P/q^eP](z,q=v/L(z),a).

Les degrés enq de chaque quotient sont au plusdP, donc cette expression
est polynomiale. À tout profil physique, les facteurs retirés ou ajoutés
sont strictement positifs. Leurs puissances peuvent différer selon la
source : seules les conséquences de signe(PL71.6) sont utilisées.

Poser z=low+(high−low)x et a=(1+τ)/2, avec x,v,τ∈[0,1]. Sur chaque
boîte, le certificat canonique experiments/round71_construct/certificate.json
prouve A1_hat>0 et

    S_hat=E_hat−μ*Fexp_hat−ν*Fθ_hat>0,              (PL71.7)

avec les témoins rationnels suivants :

| Domaine | μ | ν | Minimum Bernstein de A1_hat | Minimum Bernstein de S_hat |
|---|---|---|---|---|
|k2,z≤8/5|10000|1|274640625/16384|3109507365234375/134217728|
|k2,z≥8/5|0|1|380215296/15625|478304758923264/1953125|
|k3|0|7|10185615/64|391891537125/2048|

Chacun des six polynômes possède390coefficients tensoriels Bernstein
strictement positifs, aux degrés communs(12,5,4). Les2340coefficients
stricts prouvent la positivité sur les boîtes fermées entières, sans
découpage des tailles ni grille d'angles. Les conversions sont inversées
coefficient par coefficient par des contrôleurs distincts.

À un candidat supposé, (PL71.6) etμ,ν≥0 imposent S_hat≤0, contredisant
(PL71.7). Les masses nulles et les matrices singulières restent incluses.
L'exposition n'intervient dans le séparateur que sur la première boîte,
puisqueμ=0 dans les deux autres. Ceci exclut A=1,k2/3, puis toute114−
par la réduction entière. Avec PL66–PL70, les neuf cartes pures ligne
sont donc exclues sous le contrat de l'énoncé.

## Audits et limites

Le certificat26cellules et les trois boîtes sont contrôlés séparément.
La contre-vérification indépendante doit reconstruire le résultant, les
normalisations, les couvertures, les coefficients et leurs identités
inverses ; elle compare les empreintes rationnelles aux sorties racines.
Une revue analytique distincte vérifie(PL71.5), les facteurs positifs et
les domaines. Aucune formalisation compilée n'est revendiquée.

Le changement de signe réel de Q114,− constaté au jalon70 est conservé,
y compris les deux profils CP intérieurs. Il ne contredit pas(PL71.7) :
les nouveaux séparateurs utilisent θ≥0 et l'exposition en plus du
résultant. Les anciens échecs de subdivisions et les nouveaux essais de
combinaisons insuffisantes restent archivés ; aucun échec de recherche
bornée n'est interprété comme preuve générale.

La reparamétrisation normale NR71 et ses46identités contrôlées sont un
outil séparé, sans rôle nécessaire dans cette preuve finale plus courte.
Aucun nouvel audit primaire de priorité n'est effectué ici ; nouveauté
historique et percée majeure externe restent non établies. Claude
Opus5.5High/timeout3600s attend toujours l'autorisation précise du prompt68
déjà demandée après rejet automatique ; aucun nouvel appel Claude.
