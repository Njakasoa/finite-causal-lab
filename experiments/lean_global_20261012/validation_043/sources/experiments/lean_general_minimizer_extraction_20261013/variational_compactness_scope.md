# Compacité et énergie IG étendue

L'ensemble `ghIGLimitFeasible` est fermé : toutes ses contraintes sont des inégalités fermées ou des égalités de sommes finies continues. La masse m et la non-négativité placent chaque cellule dans [0,m], d'où la compacité. Aucune cellule strictement positive n'est nécessaire.

Pour chaque direction physique fixée, l'objectif est continu conjointement en B et δ. Son supremum EReal sur tous les potentiels centrés est donc semi-continu inférieurement, y compris à +∞. Sur une fibre faisable non vide, ce supremum atteint son minimum étendu. Cette étape seule ne garantit pas la finitude ; un vrai candidat faisable d'énergie majorée par un réel L donne un minimum atteint entre0 etL. Le terminal de classe produit ce candidat depuis les vrais minimiseurs, sans l'ajouter aux prémisses du résultat global.

Deux tentatives conservées : erreur d'application de l'API `LowerSemicontinuousOn.exists_isMinOn`, puis compilation rc0 avec journal vide et source inchangée. La correction utilise la semi-continuité sur l'ensemble comme dernier argument de cette API. Aucun nouvel axiome mathématique, pseudo-inverse ou hypothèse de rang/connexité.
