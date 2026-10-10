# Audit primaire32 — rationalité et certificats quadratiques

11 octobre2026. Audit borné, aucune nouveauté historique établie.

## Texte effectivement consulté

Bienstock, Del Pia, Hildebrand, *Complexity, Exactness, and Rationality in
Polynomial Optimization*, PDF auteur,17pages :
https://optimization-online.org/wp-content/uploads/2020/11/8105.pdf
Lecture ciblée : introduction pp1–3, théorème1 et preuve pp4–5,
proposition1 et preuve pp6–7. Pas de déclaration de lecture intégrale.

Le texte distingue certificats rationnels exacts et approximativement
réalisables. Son introduction rappelle le résultat de Vavasis sur une
inégalité quadratique et des contraintes linéaires ; elle signale que
plusieurs contraintes quadratiques peuvent ne permettre que des solutions
irrationnelles. Le théorème1 concerne un minimum local unique d'une somme
de cubiques séparées, sous valeur rationnelle. La proposition1 construit
un point rationnel presque réalisable dans un polytope borné, avec une
borne de taille. Elle ne donne pas une solution exactement optimale pour
notre problème. Ces hypothèses diffèrent de celles de RC.

## Source inaccessible

Vavasis, *Quadratic programming is in NP*, Information Processing Letters
36(2),1990,73–77, DOI10.1016/0020-0190(90)90100-C :
https://www.sciencedirect.com/science/article/abs/pii/002001909090100C
Ouverture403 le11octobre2026. Texte primaire non vérifié ; le rappel par
Bienstock et al. n'est pas présenté comme une lecture de Vavasis. Les
extraits de moteur et résumés tiers ne servent pas de preuve.

## Comparaison avec le jalon

RC ne déduit pas la rationalité de la seule rationalité des coefficients.
Sa condition supplémentaire est la factorisation rationnelle des écarts
quadratiques sur la face active, produite ici par les trois catégories
répétées et le singleton. La densité dans l'espace critique conserve la
région active locale. Nous n'avons pas trouvé dans les passages lus cet
énoncé précis, ce qui ne prouve aucune priorité.

Les outils de RC (selle, linéarité des marges, espaces affines rationnels)
sont élémentaires ou classiques. OH utilise congruences, parité et CRT ;
ID utilise une direction positive affine et un certificat primal-dual.
Aucune de ces méthodes générales n'est revendiquée nouvelle. Les familles
spécifiques et leur intérêt externe exigent encore un audit des textes
proches ; les accès incomplets des boucles antérieures restent incomplets.
Ni formalisation compilée ni algorithme de rationalité universelle fourni.
