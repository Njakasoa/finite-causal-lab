# Revue du diagnostic algébrique root — favorable

Revue de experiments/round51/exact_rejection.py et de son certificat.
Le profil(l,r,a,b,s)=(5,8,3,1,1) est entier formel ; aucune réalisation
par une classeIG n'est importée. La conclusion est le rejet d'un candidat,
pas une impossibilité générale ni un optimum irrationnel.

Les marges affines dures et les six masses douces sont exactes. En couche1,
ν=29/20−θ ; les lignes ont masses3/10+θ,9/20−θ et1/4.
Les masses cube sont(19/20+θ,1/4−θ,4/5−θ,θ). Le cube et les lignes
ont respectivement masses2 et1 et toutes les marges prescrites.
En couche2, les masses cube3/10,1/2,6/5 et lignes1/10,2/5,1/2
vérifient aussi les six marges.

La formule deM etb est conforme au quotient énergétiqueTP39. La variation
enθ donne bienN'D−ND'=2t1[x(y−x)+zu] au niveau des numérateurs.
Les déterminants et la suite deSturm sont calculés enFraction. L'intervalle
(23447860959/10^11,23447860961/10^11) contient exactement une racine,
D>0 et les poids durs ainsi que les contrastes et dominances annoncées y
sont strictement positifs. Le solveur du dual doux sur ses six colonnes de
rang6 reconstruit un dual unique ; une marge strictement négative sur tout
l'intervalle exclut ce candidat comme optimum du transport complet.

Le code a été rejoué en conservant sa source et en redirigeant seulement
HERE vers le sous-dossier localrejection_replay/. Tous les champs
scientifiques coïncident avec le certificat root ; seule la durée change.
C'est une revue analytique et un rejeu, pas un vérificateur indépendant
nouvellement implémenté. Les autres racines, profils et classes restent ouverts.
