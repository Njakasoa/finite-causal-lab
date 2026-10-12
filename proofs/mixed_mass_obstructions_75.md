# MM75 — six exclusions mixtes sous contrat

Le jalon porte sur les cartes126,127,128,129,216,217 et leurs deux signes.
Il conserve IG/CP/PB, T=3, huit populations entières strictement positives,
c=2l−r>0,h=2r−l>0, hard1000 strict, exactement une paire dure utilisable
et sept colonnes douces tendues pour le même dual. Les masses nulles,
matrices énergétiques singulières et contrastes indépendants a=z/X,b=u/X
sont admis. Un encodeur et un transducteur sont communs à toutes les
préparations et politiques adaptatives ; action avant observation,
label initial seul, m états persistants, horloge externe, aucune graine
persistante gratuite. Fixer m,T,r et la classeCP avant la limiteIG.

MX72 reconstruit quatorze numérateurs de masses avec dénominateurs
strictement positifs et deux équations nécessaires Ga=Gb=0. Sur chaque
simplexe de profils, MM75 exhibe un témoin

    P = −N_i + c Ga + d Gb > 0,

avec c,d rationnels constants. Toute réalisation stationnaire aurait
N_i≥0 et donc P≤0. La reconstruction porte sur le couplage effectif ;
l'existence d'un autre transport dans les sept cellules ne suffirait pas.
Aucun déterminant énergétique n'est inversé.

Pour216/217, t=ab et y/X=1. Tous les c,d sont nuls : une des trois masses
dures cube010,cube001,ligne21 serait négative. Les64simplexes couvrent
190080positions de coefficients,166320positives et134faces nulles
exclues par p,q,c,h>0. Il n'y a pas de colonne supplémentaire sur a=b.

Pour126..129, les marges et le dual imposent b≤a. Sur161simplexes les
certificats couvrent le carré angulaire entier ; sur trois autres,
a=u,b=uv couvre0<b<a<1. On substitue les gradients originaux, dont
l'annulation est préservée. On ne suppose pas la stricte positivité sur
v=1. Sur a=b, les unions à huit colonnes sont116 pour126/128 et117
pour127/129 ; DL65 les exclut séparément. Les164simplexes donnent
869880positions,768703positives et237faces nulles non physiques.

Les228simplexes totalisent1059960positions,935023positives et371faces
nulles. Sur chaque face physique, un coefficient positif a son support
dans cette face. Les bases angulaires sont positives dans le carré ouvert
utilisé. Les témoins sont donc stricts y compris aux bords de masses nulles.
Les domaines fermés sur-couvrent tous les profils physiques ; il ne s'agit
ni d'une grille ni d'une recherche bornée sur les populations.

Les preuves détaillées et listes rationnelles sont conservées dans
`experiments/round75_construct/mass_obstruction_216_217.md`,
`mass_obstruction_126_129.md` et les deux certificatsJSON de ce dossier.
La reconstruction indépendante de `experiments/round75_review` repart des
huit catégories, reconstruit domaines et duals, compare toutes les listes
et vérifie les inverses de base. L'exposition indépendante couvre28domaines
et196colonnes :192coûts stricts et quatre zéros diagonaux explicites.

Les conclusions sont locales à ce contrat. Elles ne se transmettent pas
automatiquement aux sous-supports dont des colonnes cessent d'être tendues.
Les158supports sans circuit, populations absentes et raccord global restent
ouverts. Borne universelle32 et degré maximal certifié6 inchangés ; aucune
formalisation compilée, priorité historique ou percée majeure établie.
