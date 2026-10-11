# Raccord T3 aux deux alignements — bilan borné61

Base dbe782d. Revue analytique des preuves internes FD, TP50, LC50,
HM, ST, SP51 et CK51. La couverture universelle reste ouverte ; aucun
contre-exemple énergétique nouveau n'est établi. Cette note ne modifie
ni FD ni la borne universelle DG54 de32.

## Contrat et quantificateur

Conserver IG/CP/PB : un encodeur et transducteur pour toutes préparations
et politiques, action avant observation, label initial seulement, m états
persistants, horloge externe et aucune graine persistante gratuite. Fixer
m,T,r et la classe CP avant q→∞. Les marges de chaque couche restent
séparées ; aucun noyau optimal à q fini n'est construit.

La question porte sur l'EXISTENCE d'un potentiel global optimal dans
H0∪H1, pour un profil canonique à huit catégories positives. En coordonnées
des variations,

    A=(0,x,y,y+z), S=(0,u,0,w),
    H0 : y=0, H1 : Y=y−x+u+z−w=0.

Les coordonnées énergétiques s'obtiennent par projection dans U∩ζ⊥,
avec ζ bas=−r, haut=l. Cette projection conserve les quatre contrastes,
y et Y. Un potentiel optimal hors des deux plans ne réfute pas à lui
seul la question existentielle : il faut exclure tout autre potentiel
aligné, par exemple en prouvant l'unicité à l'aide d'un primal connexe.

## Ce que la classification ferme réellement

Avec huit catégories présentes, les cas T3 extrêmes k=0 ou2 sont absents
(une fraction de marquage vaut0). La frontière h=0 de IT possède déjà le
témoin scalaire, donc aligné. Si rfH est entier, PB a des modes tous
identiques ; leur symétrisation fournit un potentiel commun et y=Y=0.
Le régime distinct A2/S1 restant est celui de FD : k=1, c=2l−r>0,
h=2r−l>0, rfH non entier.

FD classe115circuits par couche et réduit l'image des variations à une
quadrique de rang≤4 après restrictions rationnelles. Cela fournit un
degré≤6. Ni sa conclusion de rationalité sous FD.1, ni sa réduction à
une quadrique n'imposent y=0 ouY=0.

Si une quadrique irréductible survit en couche1, sa branche stricte est
x>max(z,u), z,u>0. ST impose w>0 ; la couche2 ne peut simultanément
être strictement dure. TP50 ferme entièrement la branche à DEUX paires
dures, y compris la collision u=z traitée par LC50 et les autres cartes
énumérées dans TP50. Les théorèmes LC50 et les cartes stationnaires
CH/MS/TP ne s'étendent pas à une seule paire par omission de lignes.
Les restrictions w=x et les quatre lignes P10 y sont des hypothèses.

Pour une seule paire utilisable, SP51 conserve six motifs de lignes et
SC51 une sur-couverture combinatoire de222supports doux. Après les deux
cas purs cube renvoyés à TP50, les familles sont :

| Famille douce | Nombre de sur-supports | Restriction de circuit |
|---|---:|---|
| Noyau nul, cinq ou six colonnes |158| Aucune |
| Une fibre et une paire |42| y+εz+Lu=Jx+Kw |
| Deux paires, sans fibre complète |9| u=z |
| Une fibre et deux paires |7| u=z et y+z=Jx+Kw |
| Deux fibres, sans paire |4| w=x |

Ces nombres ne comptent PAS des faces physiques réalisables. Les ordres
SC51 peuvent être impossibles ; des colonnes sont parfois forcées nulles.
Une restriction exige que toutes ses colonnes soient tendues sous un
même dual. Elle ne se transfère pas automatiquement à un sous-support.

L'audit Fraction des espaces linéaires CK51 trouve exactement deux
sur-supports dont les restrictions impliquent directement un alignement :
index113 donne H0 et index161 donne H1. Les40autres mixtes et les
familles pure ligne/double/pure cube ne sont pas alignées par leur seul
espace de restrictions. Ce constat ne décide pas leurs équations
énergétiques, ni les relations accidentelles entre paramètres.

Il reste également une obligation distincte pour les faces sans circuit
irréductible survivant : FD leur fournit des témoins rationnels, pas
nécessairement alignés. Exclure les seules cartes irréductibles ne
suffirait donc pas à conclure à toute la couverture T3.

## Les quatre cartes pures cube sont une cible précise

Normaliser a=z/x, b=u/x, t=w/x, avec0<a,b<1 et t>0. Pour le motif
dur1000 et la paire(εh,Lh), ST donne

    y/x=εh+Lh t−ab,
    Y/x=εh−1+(Lh−1)t+a+b−ab.

D'où, sans stationnarité nouvelle :

| Paire dure | Alignement éventuellement possible |
|---|---|
|00| Aucun : y/x=−ab<0, Y/x=−t−(1−a)(1−b)<0 |
|11| Aucun : y/x=1+t−ab>0, Y/x=a+b−ab>0 |
|10| H1 seulement, à t=a+b−ab∈(0,1) |
|01| H0 seulement, à t=ab∈(0,1) |

Pour1110, le complément formel des marques envoie y sur−Y et Y sur−y,
en conservant les contrastes. Il transporte ces conclusions sans prétendre
réaliser une classe CP complémentaire. Le miroir des types échange les
couches et envoie aussi(y,Y) sur(−y,−Y).

Les quatre sur-supports CK51 restants sont exactement :

| Indices SC51 | Paire1000 | Lignes dures | Lignes douces |
|---|---|---|---|
|78,79|00|00,10,01|20,21|
|218,219|11|20,11,21|00,01|

Le circuit doux impose t=1. Ces cartes sont donc toutes hors deH0∪H1.
PC52 les avait laissées explicitement ouvertes : son modèle préserve les
libertés dureθ et douceφ, sans obstruction universelle ni selle certifiée.
Elles ne sont pas des cas TP50 : leur unique paire dure est00ou11,
précisément celles qui peuvent garder t=1 sans seconde paire utilisable.

Un renforcement nécessaire simple de ST est disponible. Dans leur couche2,
un singleton S bas est accompagné de deux A hauts tous marqués (78/79)
ou tous non marqués (218/219). La somme des autres potentiels est donc
constante, et sa différence conditionnelle vaut0. En couche1, cette somme
a une étendue au plus x+z. Avec uL,1=2c/(3l), CO.1 donne

    u≥1/2−c(x+z)/(3l).

Cette inégalité ne contredit pas à elle seule0<z,u<x≤1/2. Aucune exclusion
de ces quatre cartes n'est revendiquée dans61 ; leur étude est séparée
dans le futur dossier round62_pure_cube.

## Critères exacts à utiliser pour la suite

Pour un profil et une direction rationnelle v∈U∩ζ⊥ FIXÉS, reconstruire
les deux faces complètes F_j(v). Le système

    β_j∈F_j(v), r>0, L_β v=rδ

est un problème linéaire rationnel. Il est nécessaire ET suffisant pour
l'existence d'une selle au potentiel v/r sur ce rayon : la face garantit
le transport optimal et l'équation garantit la stationnarité complète.
Un certificat de Farkas peut rejeter tout le rayon. Les seuls intervalles
par contraste de R61 sont un test nécessaire plus simple, qui perd des
corrélations ; une intersection non vide ne suffit pas.

Pour les quatre cartes pures cube, une étude uniforme doit conserver les
deux paramètres de massesθ,φ, toutes les équations L_Bp=δ, les coûts
réduits complets et les marges canoniques entières réalisables AR52.
On peut imposer w=x puis la quadrique dure, sans poser u=z. Une masse nulle
du primal stationnaire ne permet pas de supprimer arbitrairement une
colonne utilisable de la face de transport : l'usabilité et la réalisation
stationnaire sont des conditions distinctes. Une éventuelle selle hors des
plans devra encore avoir son unicité contrôlée pour réfuter la question
existentielle.

Le critère du rectangle tendu du tour60 reste suffisant localement, mais
aucun résultat FD/TP/LC ne force aujourd'hui la présence d'un tel rectangle
dans chaque face énergétique T3. Ni une grille, ni une borne algébrique,
ni l'exposition seule ne remplissent cette obligation.
