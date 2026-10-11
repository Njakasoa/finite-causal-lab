# Revue40 — exclusions par intervalles et supports

## Résultats et limites

EG40 prouve λ<1/4 sur le support extrême hautπ2λ du motif1000/P10.
Avec ST, ce support est exclu pourν≤λ, collision comprise et sans
omettre D=0. Le support complémentaire1110 hérite du résultat.
L'ordreλ<ν reste ouvert sousλ<1/4.

CL40.3 exclut le support doux contenu dansp10/A>B lorsqueu≤z,
pour les deux signes et les deux triangles, ainsi que son complémentp01
dans1110. ST imposeλ>1/3 ; Pcrit>0 sur(1/3,1/2), puisNU−NX>0
sur[1/2,1). SiD=0, l'adjugée forceNX=NU=N=Pcrit=0, en contradiction
avec l'un des signes stricts. La collisionu=z n'est couverte que lorsque
ses nouvelles cellules ont une masse nulle.

Dans le catalogue de240cas signés hors collision, le suivi par inclusion
des colonnes donne100exclusions affines,40supplémentairesTP39,
8supplémentairesEG40 et20supplémentairesCL40. Il reste72cas signés,
soit36après complément. Ce comptage ne classe pas toutes les selles :
il exclut des supports et ne résout pas les collisions actives restantes.
La rationalité centrale générale reste ouverte.

## Séparation des preuves et calculs

La preuve analytique utilise l'ordre des actions et observations, les
préparations et mémoires du problème canonique inchangés. Les matrices
sont reconstruites indépendamment par différences de paires et par le
modèle extérieur gelé39. Les identités de CL40.1–2 restituent les huit
masses dures et toutes les équations stationnaires, sousD>0,NX>0.

Le lot central contrôle112identités génériques et144reconstructions
rationnelles finies. Les secondes ne remplacent pas les premières.
Les certificats CL40 contiennent1508220coefficients critiques et47520
coefficients de gap, sur36simplexes. Les facteurs retirés sont positifs
pour les vrais paramètres et les changements de base sont inversés
exactement. Les faces nulles sont toutes surp=0,q=0,2p=q ou2q=p,
exclues par les tailles finies et c,h>0. Le bordλ=1/2 est contrôlé.

Root reconstruit les six relaxations nécessaires et leurs38simplexes,
avec énumération complète des sommets et chaînes orientées indépendantes
du triangulateur. Root contrôle aussi le gap CL40 par la conversion
combinatoire directe et une autre énumération de toutes les31faces.
Pour EG40,2640coefficients sont reconstruits par cette même formule
directe, avec stricte positivité aux sommets de taille finie.
L'arithmétique polynomiale rationnelle reste partagée ; il ne s'agit pas
de deux bibliothèques algébriques indépendantes ni de formalisation Lean.

## Revue Claude et essais négatifs

Répartition de la délégation : un Sol6.1Max et un ClaudeOpus5.5High.
Claude a reçu une tâche mathématique autonome, sans document joint ;
un seul appel, plafond1800s, succès en1032,679s, sans relance.
La réponse brute et ses empreintes sont conservées.

Claude n'a pas démontré l'exclusionπ0/p00. Root corrigeω=0 surπ0,
rejette l'équivalence des singularités4×4 et2×2, et distingue unicité
conditionnelle et existence. Les formes corrigéesR2 etR4 passent100
identités polynomiales génériques. Le signe aux extrémités proposé par
Claude et la branche singulière4×4 restent ouverts.

Les échecs Bernstein sur[0,1], les correcteurs constants critiques ou
de masses, les domaines et les paramètres sont archivés. Aucun échec
de cette méthode ne constitue une réfutation du signe recherché. Les27
points et15racines algébriques du diagnostic extrême n'établissent
aucune conclusion universelle et ne sont pas présumés réalisables IG.

## Reproduction et portée historique

La commande de reproduction globale relance tous les contrôles exacts
et les tests du dépôt ; chaque domaine lourd est séparé sous600s. Aucun
appel de modèle ni recherche exploratoire n'est rejoué. Les empreintes
couvrent preuves, programmes, certificats, échecs et réponse Claude.
La validation40 est ciblée :415tests, nouveaux contrôles root, baseline
centrale et quatre domaines, exécutés via les nouvelles expressions du
lanceur global. Les anciens fichiers scientifiques restent inchangés ;
leur dernière validation intégrale est celle du jalon39. Les résultats
effectifs sont dans `reports/round40_validation.json` et `.log`.

Les outils classiques restent attribués dans l'audit primaire39 ; aucun
nouveau texte primaire n'est déclaré audité. Priorité historique,
irrationalité IG, rationalité centrale générale et portée majeure externe
non établies. Ce jalon constitue un progrès de branche ; l'objectif
majeur reste actif.
