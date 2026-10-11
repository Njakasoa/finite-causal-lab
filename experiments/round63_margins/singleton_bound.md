# ST63 — borne renforcée du singleton bas

Statut : dérivation analytique contre-relue favorablement par root ; le signe
de CO.1 est explicité ci-dessous. Aucun énoncé de couverture générale des
optima n'est utilisé.

Conserver le contrat IG/CP/PB : un encodeur et un transducteur communs aux
préparations et aux politiques adaptatives, action avant observation, label
initial seulement, m états persistants, horloge externe et aucune graine
persistante extérieure gratuite. Fixer m,T=3,r et la classe CP avant la limite
de taille. Les objets ci-dessous sont des couplages limites à marges séparées
par couche, et non directement des noyaux à taille finie.

Poser l=m−r, c=2l−r>0, h=2r−l>0, p=1/l et q=1/r. Le groupe A comprend
deux modes identiques, S est le singleton. Les huit populations sont positives.
Dans les jauges brutes A=(0,X,y,y+z), S=(0,u,0,X), supposer

    0<z<X, 0<u<X, X≤1/2.

La couche dure est supportée dans les quatre cubes100,010,001,011 et les
lignes00,10,01 (paire00) ou20,11,21 (paire11). La couche douce est supportée
dans des cubes et les lignes20,21 (paire00), ou00,01 (paire11).
Les masses nulles sont admises. Le lemme est conditionné à ces supports ; il
ne réclame pas que toutes leurs colonnes soient utilisables ou de masse positive.

Considérer les autres potentiels dans une cellule contenant S bas. Dans les
quatre cubes durs, leurs sommes sont respectivement

    y+X, y+z, y, y+z.

Leur intervalle exact est [y,y+X], d'étendue X. Les lignes dures contiennent
S haut et ne contribuent donc pas à cette conditionnelle. Pour chaque catégorie
S bas, marquée ou non, sa moyenne conditionnelle dure appartient à cet intervalle.
Ainsi ΔR_hard=R1,hard−R0,hard≥−X. La positivité des deux populations S bas
assure que les deux moyennes sont définies, même si certaines cellules ont une
masse nulle.

Dans la couche douce, S bas apparaît seulement sur les deux lignes indiquées.
Les deux A sont hauts ; le nombre de marques A vaut constamment2 pour les
lignes20,21, ou0 pour les lignes00,01. La somme des autres potentiels est donc
constamment2(y+z), ou2y, indépendamment de la marque S. D'où ΔR_soft=0.

La pente dure de S bas est f=2c/(3l) : les cubes ont masse normalisée2
et la pente complémentaire est h/(3l). Leur somme vaut1, car2c+h=3l.
CO.1, avec ΔR=R1−R0, donne

    2u=1+f ΔR_hard+(1−f)ΔR_soft ≥1−2cX/(3l).

Le signe équivalent est **1=2u−f ΔR_hard**, et non1=2u+f ΔR_hard.
La borne CO.2 X≤1/2 implique alors, pour b=u/X,

    b≥1/(2X)−c/(3l)≥1−c/(3l)=(p+q)/(3q).          (ST63)

Comme2q−p>0 et b<1, cette borne donne la paramétrisation nécessaire

    b=[p+q+(2q−p)t]/(3q),  0≤t<1.

Les facteurs3q sont strictement positifs. Cette paramétrisation conserve les
frontières de marges et n'utilise ni inversion de matrice ni positivité de
toutes les masses du sur-support. Elle s'applique aux quatre cartes pures
cube78,79,218,219 sous leurs hypothèses de potentiel et de point-selle.
