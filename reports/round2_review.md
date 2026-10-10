# Revue contradictoire — deuxième boucle

10 octobre 2026. Revue interne entre agents de la même session, sans expertise
externe ni formalisation compilée. L'objectif demandé de percée majeure reste
actif ; aucun critère de succès n'est remplacé par le seul nombre de tests.

## Décision scientifique

L'audit a identifié l'antécédent de la région diagonale à un composant dans
Kubjas–Rosen (Th.4.1), puis Kahle–Kubjas–Kummer–Rosen. Le résultat du premier
jalon est conservé comme oracle. La même cible C3 est approfondie vers plusieurs
états et la différence entre une mémoire fixe et une mémoire mise à jour.

Le résultat actuel dépasse un exemple numérique : une transformation prouvée
domine chaque masse diagonale de tout transducteur borné en états ; une autre
traite tous les mélanges statiques ; enfin une optimisation analytique résout
la famille uniforme n=m+1 pour tous m,T. L'audit a trouvé des antécédents proches
de partitionnement de mémoire, qui doivent être cités. Il n'a pas identifié
le même énoncé quantitatif dans son périmètre borné. Cela justifie une
**contribution candidate**, sans certifier la nouveauté ni l'importance majeure.

## Chaîne de preuve vérifiée

1. Pour une cible diagonale, TV dépend uniquement des masses des mots constants.
   La redirection arrière peut donc choisir un état suivant par label, sans
   diminuer aucune masse utile. L'élagage des émissions hors bloc ne retire
   aucune contribution diagonale. Les noyaux inaccessibles restent normalisés.
2. Pour les mélanges de produits, Hölder puis un arrondi de chaque vecteur de
   contributions vers un axe donnent des supports disjoints au même budget.
   La renormalisation augmente les masses utiles sans ajouter de composante.
   La preuve couvre les facteurs dépendant du temps et les composantes nulles.
3. L'optimum statique uniforme n'impose pas de conserver tous les labels :
   n=4,m=2,T=2 réfute une répartition naïve en deux paires équiprobables.
4. Le sac à dos de l'initialisation possède un optimum avec au plus un label
   partiellement couvert. Il ne rend pas convexe le problème HMM global.
5. Pour n=m+1, le recouvrement optimal dépasse m/n. Il a donc m labels pleins
   et un partiel. Deux pleins dans un même bloc coûteraient plus que toute la
   masse initiale disponible. Chaque ambiguïté relie le partiel à un plein.
6. La perspective concave de `log(1-exp(-x))`, composée avec `log(1+u)`,
   justifie l'équilibrage des nombres d'occurrences. Les comptes nuls sont
   traités par prolongement fermé ; aucune dépense positive n'y aide.
7. Les conditions du maximum intérieur donnent une unique équation scalaire
   monotone. Elles déterminent le maximum global, car tout maximum est intérieur
   et satisfait ce système unique. Les cas m=1 et T=2 recoupent les contrôles.
8. L'action constante donne la borne minimax inférieure contrôlée. Une bijection
   causale donne un seul simulateur atteignant la borne pour toute politique
   déterministe ; la convexité traite les politiques randomisées indépendantes.

Le coordinateur et l'agent de contre-exemples ont relu séparément la domination,
le cas exact n=3,m=2,T=3 et l'extension n=m+1. L'agent de calcul a trouvé les
témoins numériquement avant de reconstruire leurs noyaux rationnels. L'agent
d'antériorité a comparé les objets et conventions à des textes primaires.
Ces rôles distincts ne constituent pas une validation externe indépendante.

## Certificats et limites de leur interprétation

Le témoin simple a erreur exactement 47/144 ; une comparaison de cubes
rationnels prouve qu'il bat l'optimum statique. Un autre témoin approche la
constante `(13 sqrt(13)-41)/18`. Les vérificateurs recomposent les probabilités
par chemins cachés, sans importer le noyau générateur. Pour la version contrôlée,
ils calculent séparément le minimum et le maximum sur les arbres de politiques
déterministes : l'égalité vérifie la constance annoncée dans ces instances.

Les tests adversariaux rejettent notamment une instance manquante, une fausse
valeur adaptative, une intervention cyclique altérée, une borne de racine
invalide, une masse négative et un flottant dans le certificat exact.
La reproduction compare les octets régénérés aux archives.

Les recherches avec redémarrages fixés et coordonnées optimisées ne fournissent
pas de preuve globale. Les valeurs algébriques optimales ne sont pas des
paramètres rationnels exécutés. Une borne par intervalles sur une racine ne
formalise pas les lemmes d'optimalité. Les résultats arbitraires n,m, les
modèles stationnaires, les coûts de compteur et les cibles non diagonales
ne sont pas résolus par cette boucle.

## Prochain test scientifique

L'examen de n=m+2 a prolongé le résultat : un label peut être ignoré et toute
collision entre deux labels pleins épuiserait encore le budget initial.
La structure en étoile reste donc optimale avec un budget de deux dans le
simplexe des u. Le coordinateur a relu ce corollaire, et le témoin n=4,m=2,T=3
de TV17/36 est vérifié à la fois par le noyau et par le calcul séparé des
chemins. Voir `proofs/round3_notes.md`. Cette extension n'a pas reçu un nouvel
audit bibliographique complet.

La frontière suivante est n=m+3 : deux labels pleins peuvent partager un bloc
sans épuiser le budget. Il faut chercher et certifier le premier échec de la
structure en étoile, puis déterminer si une caractérisation plus générale
donne l'optimum. L'échec d'une étape de preuve ne suffit pas à réfuter la
formule ; le cas T=2 le montre explicitement dans les notes.

## Validation intégrée finale

`python3 reproduce.py` a terminé avec PASS : 46 tests, 14 cas du premier jalon,
9 cas de la deuxième boucle et un témoin à quatre symboles, plus les 256 paires
de tables initiales. Temps total : 2,926 secondes ; tests : 1,592 seconde.
Toutes les archives se régénèrent à l'identique ; le manifeste de provenance
de la deuxième boucle est vérifié. Aucun fichier de certificat ou manifeste
n'est réécrit par défaut. Le journal complet est `round2_validation.log`.
