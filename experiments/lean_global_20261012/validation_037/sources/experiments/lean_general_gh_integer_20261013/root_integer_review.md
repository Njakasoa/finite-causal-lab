# Revue interne du critère GH.5 tensoriel

13 octobre 2026. Revue par l'assembleur, distincte des contre-revues des
modules et du prochain rejeu global.

Le domaine naturel préexistant est défini par la seule masse mq+r. Le
nouveau module de domaine borne chaque cellule par cette masse, injecte
les tables dans un espace fini et construit un vrai minimiseur. Le cast
réel préserve masse et marges, donc chaque concurrent entier appartient
au vrai domaine relaxé.

Le sens nécessaire utilise la classification G031 sans supposer ses
conclusions. Un état haut et un état bas existent puisque 0<r<m ; leurs
degrés naturels de la couche k sont égaux aux fractions GH. Les
dénominateurs Tr et T(m-r) sont positifs, ce qui impose les divisibilités.
Les conditions de la couche supérieure découlent des marges totales.

Le sens suffisant choisit des groupes hauts, obtient les degrés naturels
exacts depuis les divisibilités, prouve leurs bornes, sommes par mode et
moment haut, puis invoque le vrai `GeneralCP.central_realizable_iff`.
Deux tenseurs naturels sont effectivement produits. Leur somme a la
masse requise et son cast satisfait toutes les conditions GH, donc sa
vraie norme atteint la valeur relaxée par G031. Le raccord du minimum
entier emploie l'atteinte sur tout le domaine naturel, et non une
recherche bornée ; il donne l'écart strict en cas d'obstruction.

Les cas d'une couche vide, d'un degré haut nul et d'un degré bas nul ne
sont pas exclus. Aucune division par b ou k n'intervient. La construction
Lean utilise le théorème CP exact de réalisation de marges ; aucun
algorithme cyclique extrait n'est revendiqué. FCL-062 complet reste
ouvert en raison de sa portée opérationnelle générale. Les résultats
PB, FCL-061 et D6 gelés restent préservés ; nouveauté non établie.
