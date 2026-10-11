# Découverte flottante57

Les sorties de ce dossier ne sont PAS des certificats mathématiques.
Optimisation jointe des deux couches, jauges pondérées physiques, LP flottant
et recherche linéaire bornée. Les écarts numériques légèrement négatifs
sont des erreurs de tolérance, pas des preuves d'optimalité.

scan.json :160profils distincts, limite atteinte à m13,66,545s. Les cinq
nonscalar_*.json sont des candidats de couches rares, sans exactification.
scan_initial_metadata_error.json conserve la sortie dont le champ m était
écrasé par une multiplicité locale ; general_optimize.py corrige ce nom.
Les énergies et calculs étaient indépendants de ce champ de sortie.

result.json a conduit au certificat rationnel SO57 indépendant. Les deux
profils ciblés m31/m37 et les quatre profils T5 m16/r10 ne montrent qu'une
forme numériquement scalaire. Aucune exhaustivité sur profils ou noyaux,
aucun degré algébrique déduit de ces essais.

Paramètres et sorties complets conservés ; commandes dans round57/commands.json.
Chaque expérience porte son propre plafond sous600s.
