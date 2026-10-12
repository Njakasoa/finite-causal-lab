# Contre-revue du témoin SDP3 de la racine

Lecture seule des données et de `proofs/sdp_genericity_guards.md`, sans
modifier la preuve ni exécuter son vérificateur. Cette note conserve la
contre-revue analytique transmise à la racine pendant le jalon76. Aucun
lien causal IG/CP/PB ni audit primaire nouveau n'en découle.

Avec A2=(E12+E21)/2−E33, le produit trace donne bien X12−X33.
Y=C−uA1−vA2 et l'objectif dual maxu sont corrects. Les deux pointsSlater
et leurs mineurs sont corrects. X11=0 force la première ligne nulle, puis
X33=0 et la troisième ligne nulle : le primal possède l'unique optimum
diag(0,1,0). Au dual, u=0 force v=0 par le mineur −v²/4 ; son optimum est
uniquement diag(1,0,0). Les rangs optimaux1+1<3 réfutent la complémentarité
stricte malgré l'unicité et Slater des deux côtés.

La droite KKT complexe X(t) avec X23=X32=t et les autres coordonnées
celles de diag(0,1,0) vérifie XY=0. Son mineur principal(2,3) vaut−t²,
donc aucun t réel nonnul ne donne une matrice PSD. Le garde-fou
« unicité réelle ne garantit pas dimension complexe zéro » est ainsi
correct. Aucun défaut relevé dans ce périmètre. Cette note ne prétend pas
vérifier l'attribution primaire NRS ni une nouveauté historique.
