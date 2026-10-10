# Résultats exacts

Passage final : PASS en2,134878360s, Python standard/Fraction.
Entrée : full_circuits.json, SHA256
cdaa7704bf97c84c552791d5127428832afb48d635495937a49f33907a4ee4fd.

| Quantité | Par couche | Total |
|---|---:|---:|
| Colonnes |14|28|
| Rang des marges |6|—|
| Supports de taille1à7 parcourus |9907|19814|
| Supports écartés par un circuit strictement plus petit |5817|11634|
| Réductions rationnelles |4090|8180|
| Circuits minimaux |115|230|
| Cube / lignes / mixtes arête / mixtes tétraèdre |20/11/24/60|40/22/48/120|
| Rangs de moments1/2/3/4 |2/45/8/60|4/90/16/120|
| Tailles de support3/4/5/6 |2/45/8/60|4/90/16/120|
| Tétraèdres de parité D=±2 |12|24|

Seize mutations sont rejetées, dont l'omission exacte des12circuits de
parité d'une couche reproduisant le faux compte103. Le premier harnais
avait une mutation identique au bon label family ; code et échec conservés.

Exposition : dix motifs D≠0, seuls1000et1110 compatibles avec seuils
croissants pour x,z,u>0. Leurs coûts complémentaires imposent
x≥max(z,u). Les cinq-circuits forcent xz=xu=zu=0. La convexité d'une
ligne exclut(0,2) si x>0. Toutes les formules mixtes et la substitution
de couche2 sont contrôlées coefficient par coefficient.

Relecture analytique intégrale de FD favorable : support dur, traitement
des catégories absentes, égalité du problème projeté par point-selle,
noyau commun rationnel et passage Schur/dérivée au degré≤6. Le calcul
fini ne constitue pas une formalisation compilée de cette preuve.
Pas de classe IG nouvelle, pas de grille, aucun fichier gelé modifié.
