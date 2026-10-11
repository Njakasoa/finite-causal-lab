# Revue39 — catalogue des phases et obstruction du prix cube

Base locale40addfc. Revue analytique root et Sol6.1Max ; revue exploratoire
ClaudeOpus5.5High, un appel de703,709s avec délai1800s. Aucun appel externe
n'est relancé par les reproductions. Les quatre contrôles indépendants
de domaine passent, avec44 mutations rejetées ; le bilan de la validation
intégrale est conservé séparément dans round39_validation.json/log.

## Résultat et portée

TP39 classe analytiquement les120 phases douces hors collision u=z lorsque
le support dur est1000/P10 ou1110/P10, avec x=w>max(z,u)>0. Les matrices
affines sont contrôlées indépendamment :72 rang5,48 rang6,8 noyaux de
dimension1. Les égalités de marges et les colonnes forcées nulles sont
conservées. Un catalogue de supports n'est pas une classification des
optima. Les dix profils analysés restent une vérification finie.

La nouvelle obstruction vise le support doux de l'événement π=λ=z/x,
pour tous les paramètres entiers à huit catégories positives, T3,k1,c,h>0.
Elle inclut u=z : à ce prix les seuils de lignes qui fusionnent sont
inactifs. Elle conserve les égalités du motif dur. Par inclusion de supports, elle
couvre aussi les deux intervalles voisins : p00<π<min(p10,p01) en1000,
et max(p10,p01)<π<p11 en1110. Cela représente24 phases du catalogue.
Aux événements bornes, seules les masses nulles des colonnes supplémentaires
permettent cette inclusion. Les autres supports et les branches à une seule
paire dure restent ouverts.

Le raccord singulier a été relu séparément : pour un vrai couplage,
K est semi-définie positive. Si D=0 et la stationnarité des amplitudes
est satisfaite, adj(K)d=0 implique NX=NU=N=0, puis Pcrit=0. La combinaison
certifiée serait nulle, contradiction. Pour D>0, la stationnarité et x>u
la rendent non positive. Ainsi l'obstruction peut conserver des colonnes
forcées nulles sans supposer leur utilisabilité ni inverser une matrice
singulière. Les huit catégories restent strictement positives.

## Chaîne de vérification

Les70 implications rationnelles de Farkas couvrent les paramètres par
quatre polytopes compacts. Le contrôle géométrique indépendant reconstruit
leurs sommets et vérifie81 simplexes,328 faces et627 chaînes orientées.
Il n'importe pas le triangulateur du constructeur.

Sur chaque simplex, un κ rationnel non négatif combine le polynôme
critique et Dd0(NU−NX). Après division exacte par p+q, la base Bernstein
a degré17 en paramètres et8 en λ. Les81 cartes représentent4363065
coefficients. Le critère de stricte positivité utilise une tranche pure
de chaque sommet fini ; il vaut aussi aux frontières des polytopes.
Le contrôleur reconstruit la matrice depuis les différences de paires
dans chaque cellule et contrôle28 identités polynomiales générales.
Il régénère les coefficients, leurs signes et les transformations inverses.
L'arithmétique polynomiale et le changement de base restent partagés :
il ne s'agit pas de deux bibliothèques algébriques indépendantes.

Les audits finis supplémentaires vérifient50 réductions contre le modèle
gelé38,99 compléments,342 reconstructions et240 cas de relaxation affine
(100 exclusions Farkas,140 points réels). Aucun point de relaxation n'est
présumé réaliser une classe CP ou un point-selle IG.

## Échecs et limites

Le signe NU−NX seul est réfuté par un témoin rationnel conservé, sans
stationnarité en λ. La première élimination affine a expiré après470s ;
la version supprimant les inégalités dominées termine en5,269s. Un degré
λ6 incorrect pour la combinaison a été rejeté par l'identité inverse.
Les essais de certificats sur les événements de ligne échouent, y compris
avec quatre multiplicateurs : un coefficient négatif a quatre correcteurs
nuls. Ces échecs de méthodes ne prouvent aucune existence de selle.

Claude fournit des identités locales auditées, sans exclusion globale.
Les inférences « bord ⇒ sommet de couplage ⇒ rationalité » et l'équivalence
entre ordre strict des contrastes et dureté active sont rejetées.

Les scripts de reproduction sont partitionnés : une commande par domaine,
chaque expérience sous600s, un seul enfant de calcul à la fois. Le temps
agrégé peut dépasser dix minutes. Les empreintes couvrent les sources,
certificats, échecs et entrées autorisées de Claude. Aucun appel de modèle
ni recherche exploratoire n'est rejoué.

Rationalité centrale générale, optimum IG irrationnel, priorité historique
et portée majeure externe non établis. Aucune formalisation compilée.
Ce tour constitue un progrès de branche ; l'objectif majeur reste actif.
