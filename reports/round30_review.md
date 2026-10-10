# Revue30 — valeur exacte en taille binaire

Base4b17cc4, objectif majeur actif. Délégation équilibrée : Sol6.1Max et
ClaudeOpus5.5High, un appel1800s, achevé588,954s. Aucun autre agent lancé.

## BX : résultat principal relu

Root a établi et Sol a contre-relu une chaîne algorithmique théorique qui
calcule E_IG et C_IG exactement en temps polynomial dans la taille BINAIRE
complète de m,T,r,q. Sortie : polynôme minimal et intervalle isolant.
Le résultat UD antérieur était polynomial en T numérique ; BX supprime
cette dépendance grâce à un oracle entier convexe en dimension fixée.

Points contrôlés au texte primaire et dans la preuve :
1. Le coût de séparation (c·p)²−c·lambda est convexe en c ; les comptes
   entiers ont une taille logarithmique en T. KP2000 s'applique.
2. Le LP dual est bien décrit même en présence de linéalité. La tangente
   BX.3 rend chaque second membre déjà tendu, si un primal est récupéré.
3. L'hypographe possède un centre et une boule intérieure explicites.
   GLS donne une approximation en temps polynomial en la précision binaire.
4. BPR borne la hauteur des polynômes indépendamment du nombre de contraintes ;
   la QE n'est pas exécutée. KLL utilise degré ET hauteur prouvés a priori.
5. La sortie est la valeur ; un calendrier à q fini ou un développement des
   probabilités de chaque cellule aurait une autre taille de sortie.

Aucun moteur KP, ellipsoïde, QE ou KLL n'est implémenté. Les contrôles finis
ne sont pas la preuve de complexité. Les constantes absolues peuvent être
énormes. Le théorème permet de décider la rationalité de chaque instance,
mais ne démontre pas la rationalité universelle. Nouveauté historique et
importance majeure externe non établies ; outils classiques attribués dans
literature/round30.md. Aucune formalisation compilée.

## Contrôles root

Quatre paramètres,16évaluations exactes de transports,1480coûts orbitaux,
216528identités tangentielles,64coupes de supergradient. Deux horizons de
40et100bits ont des minima de séparation certifiés par une identité de
carré, sans liste d'orbites. Treize mutations rejetées. Le vérificateur
reconstruit les petits ensembles d'orbites indépendamment du constructeur
et ne charge aucun solveur. Python standard, Fraction uniquement.

## Claude : pistes conditionnelles corrigées

K/Q/LB/SW sont retenus sous inversibilité de l'optimum restreint, contraste
de même signe et bases tendues selon l'énoncé. Root et Sol ont écarté deux
surinterprétations : SW est suffisant, pas nécessaire pour détecter une
sortie ; H+ ne se transfère pas automatiquement de l'optimum global au
restreint. La localisation générale et l'existence d'une sortie restent
ouvertes. Réponse brute et assessment.md sont toutes deux conservées.
Aucun rapprochement Monge non audité n'est utilisé dans les preuves.

## Sol : faces centrales et degré conditionnel

La preuve CM et son checker ont été relus par root. Les deux couches
centrales possèdent24circuits :16factorisés,8de rang4 irréductibles.
Les identités des colonnes absentes imposent x≥max(z,u) ou z≥max(x,w)
à une forme irréductible active, sous contrastes positifs. Choisir les
hyperplans rationnels actifs laisse au plus UNE quadrique de rang≤4.
La réduction concerne toutes les différences de la face, par génération
du noyau des marges par les circuits, pas seulement une base arbitraire.

Un minimax projeté sur cet espace rationnel donne une famille de matrices
A+theta Q sur un intervalle rationnel. Après quotient du noyau commun,
l'intérieur est défini positif ; les extrémités singulières finies donnent
des valeurs rationnelles. Le complément de Schur de taille≤4 donne une
dérivée de degré≤6. Ainsi la valeur centrale monotone est de degré≤6.
Les hypothèses de localisation et de monotonie restent explicites. Aucune
irrationalité ni localisation générale n'est conclue. Aucun solveur général
pour cette réduction n'est implémenté. Corollaire analytique relu par root.

Deux contrôles globaux exacts : m7T3r3q5mod18, E88/49,C14256/823543 ;
m11T3r4q26mod42, E320/121,C282240/19487171. Les couplages ont13et16orbites
positives, sont connexes et leurs potentiels scalaires sont uniques sur U.
Sur les vraies marges m7, une arête centrale7orbites à quadrique de rang4
appartient à la face de transport active au vrai optimum. Un autre potentiel
l'expose strictement avec14projections distinctes ; ce dernier n'est pas
le potentiel énergétique optimal. Les deux énergies restent rationnelles.

Le checker indépendant couvre56inégalités et1176cellules étiquetées ;
14mutations sont rejetées, dont populations canoniques et contrastes altérés.
Deux découvertes seulement, archivées séparément des certificats Fraction.
Un essai d'exposition incomplet est décrit avec sa limite dans runs.md.
