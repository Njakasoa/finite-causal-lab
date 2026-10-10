# Évaluation de Claude30

Appel unique terminé en588,954064810001s sur plafond1800s, succès,
modèle servi claude-opus-5-5 attesté par modelUsage. Seulement tâche et
les deux documents autorisés, sans outils externes. Coût CLI estimatif,
aucune facturation vérifiée. La reproduction ne rappelle jamais Claude.

Root et Sol ont relu K, Q, LB et SW. Aucun théorème général de localisation
ni contre-exemple global n'est obtenu. Les hypothèses sont indispensables :
optimum RESTREINT existant avec L inversible sur U, faisabilité de V,
contrastes de même signe pour LB, et bases accessibles tendues. La monotonie
connue pour un optimum GLOBAL ne se transfère pas automatiquement au restreint.

Résultats retenus :
- K : au potentiel de l'optimum restreint inversible, l'optimalité globale
  équivaut à l'optimalité du transport linéaire avec coûts (c·p)².
- Q : identité du cube, par expansion du carré et annulation modulaire.
- LB : si chaque cellule extérieure possède une base accessible de V
  tendue comme décrite, Q rend ses coûts réduits nonnégatifs. Des produits
  de contrastes strictement positifs excluent ces cellules de tout optimum.
- SW : échange à deux cellules de même couche et même mode/type, variation
  de coût2c(c−Delta). Un signe strictement négatif certifie une sortie.

Corrections de portée à la réponse brute conservée : « Seul SW décide ce
cas » est trop fort. SW est SUFFISANT pour détecter une sortie ; l'absence
d'échange améliorant à deux cellules n'exclut pas un cycle plus long.
Le « seul mécanisme » de déséquilibre de squelette n'est retenu que comme
obstruction à la preuve PAR Q, sous H+ et existence des bases décrites.
Lorsque mu est entier, I contient un seul niveau ; le théorème LB à deux
niveaux ne s'applique pas. Le couple numérique proposé0,4/0,2 n'est pas
certifié réalisable IG et ne sert pas d'exemple. L'explication Monge reste
non auditée. Aucun calcul de ces critères sur une nouvelle instance n'est
prétendu. Leur relecture est analytique interne, pas une formalisation.

Ces outils conditionnels sont enregistrés avec leurs limites, sans
transformer une piste de recherche en localisation générale ni en nouveauté.
