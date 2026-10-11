# Contre-revue root de la reconstruction Sol

La reconstruction independent.py part des populations physiques (6,6,18,2,4,2,8,2)
et des potentiels de catégories corrigés par les moyennes et beta(H−5/8).
Elle n'importe ni build_exact.py ni algebra.json de root. Son algèbre de
polynômes et de corps quotient est également séparée.

Lecture de check.py : les masses d'orbites sont divisées par le nombre exact
de cellules étiquetées, avec facteur2 seulement si les catégories A diffèrent.
Les boucles parcourent les16³ triples puis retiennent les couches1 et2 :
2880 cellules admissibles. Les96 degrés de couche et48 équations L_Bp=delta
sont vérifiés séparément, ainsi que le dual du carré complet. La positivité
et l'arbre couvrant rendent le noyau constant et éliminent une ambiguïté
possible entre positivité du quotient5×5 et du Laplacien entier.

La construction CP place un type spécial par cellule (haut couche1, bas
couche2) ; ses listes ont longueurs exactes et reproduisent chaque degré.
La graine q97 et l'incrément45 couvrent tous les quotients assez grands de
la classe7mod45. IG initialement modulo2700 se transfère par union finie
à45 après PB. Aucune extrapolation d'une seule sous-suite n'est utilisée.

L'irréductibilité de theta ne suffit pas pour l'énergie : le rang6 de ses
puissances est contrôlé séparément. Les polynômes d'énergie des deux
programmes coïncident. La conséquence sur les couplages rationnels utilise
la résolution d'un système rationnel estimable et reste valable au cas
singulier. Aucun transfert à un noyau optimal à q fini.

Relecture des sections3–5 de PB et5–8 d'IG : convexité des populations,
dilation avec retour exact, minoration Taylor et récupération régularisée
sont les dépendances analytiques. Aucune nouvelle preuve mécanisée de ces
théorèmes n'est annoncée par le contrôle D6. Aucun obstacle détecté dans
ce raccord ciblé ; les audits historiques complets restent les références.
