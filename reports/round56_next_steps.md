# Après EF56 — stationnarité avant degré algébrique

Le support à utiliser pour la suite est celui de
experiments/round56_exposure_search/verification.json, PAS CR55.
Il porte des marges CP m9T4r5q6mod40 et un dual strict de couche2.
Le potentiel quadratique construit sert à exposer la face, pas à résoudre
l'équation énergétique. Aucun degré>6 n'est établi.

Prochaine cible : résoudre ou exclure le point-selle global sur cette face.
Il faut optimiser simultanément les deux couches, avec jauges pondérées
physiques, et imposer L_B h=delta. Un potentiel optimal candidat doit serrer
les supports utilisés dans les DEUX couches. La couche3 uniforme complète
les marges mais ne doit pas être supposée optimale pour ce potentiel.

Une découverte numérique par minimisation convexe de delta^t L_B^{-1}delta
peut guider les supports ; elle doit conserver marges et contrôle de
l'estimabilité. Ensuite seulement : reconstruction algébrique, toutes les
inégalités duales, signe des poids, degré de la valeur et transfert IG/PB.
Si le profil fixé échoue, varier les profils CP ou la face sans annoncer
une impossibilité générale. L'objectif de portée majeure reste ouvert.

Claude56 : prompt préparé localement, envoi initial rejeté par contrôle
automatique et accord explicite demandé. Aucun processus n'a été lancé.
Si l'accord arrive, exécuter une seule fois via le lanceur préparé sans
limite de durée, en conservant cette revue comme pièce indépendante.

Un premier diagnostic FLOTTANT a déjà testé le segment EF56 avec la base
LP de couche3 choisie au potentiel exposant. Le minimum sur ce segment est
à s=−7/40 ; au potentiel énergétique obtenu, les améliorations LP estimées
sont1,4188788293 et0,2258738220 dans les deux couches. Cette complétion
n'est donc pas un candidat numérique global. Ce diagnostic ne balaie
ni les autres supports de couche3 ni les autres profils CP. Résultat conservé
dans experiments/round56_stationarity/result.json, aucune exclusion analytique.
