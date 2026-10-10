# Audit primaire ciblé — variance et moyenne conditionnelle

10 octobre2026. La preuve VP classifie exactement un problème à profil fixé ;
elle ne modifie pas l'optimum global à trois états, où le profil nul est
admissible dans la classe impaire. Sa simplicité ne dispense pas d'attribution.

## Moyenne conditionnelle et ordre convexe

Lasse Leskelä et Matti Vihola, *Conditional convex orders and measurable
martingale couplings*, arXiv1404.0999v3,30octobre2015.
[Texte primaire](https://arxiv.org/pdf/1404.0999), introduction et théorèmes1.1–1.4,
pp1–3. Le théorème1.2 donne l'équivalence entre ordre convexe et existence
d'un couplage dont la moyenne conditionnelle est le premier vecteur.
Le texte attribue le résultat classique à Strassen et étend le cadre aux
noyaux et aux couplages conditionnels. Cela interdit de présenter l'équation
barycentrique VP.6 comme un concept nouveau.

Dans VP.6, B est doublement stochastique : sous la loi de masse B_ij/m,
Bv=−u signifie E[v(J)|I=i]=−u_i. L'ordre convexe des lois uniformes
empiriques de −u et v est donc nécessaire. Sans les contraintes de couche,
un couplage sur les valeurs peut être relevé uniformément sur les indices
répétés, donnant aussi la suffisance. Avec les degrés de chaque couche
imposés, cette seule condition ne remplace pas la faisabilité linéaire.
Cette comparaison est une déduction du labo ; VP.6 est prouvé directement.

## Accès et limites

Strassen1965, *The Existence of Probability Measures with Given Marginals*,
DOI10.1214/aoms/1177700153 : la page Project Euclid interrogée n'a livré
qu'un iframe. Le texte original n'a PAS été vérifié dans cette boucle ;
les théorèmes qui lui sont attribués sont lus dans Leskelä–Vihola.

La c-optimalité inverse reste attribuée à l'audit Sagnol des boucles16/19.
Les bornes de mode, le complément de Schur et la dérivation scalaire de VP
sont élémentaires et ne sont pas revendiqués comme outils nouveaux.
La recherche bornée ne prouve pas l'absence d'un énoncé couvrant VP ou un
futur exemple au profil minimal. Nouveauté et importance majeure ouvertes.

## Degrés entiers : antériorité directe de Gale

David Gale, *A theorem on flows in networks*, Pacific Journal of Mathematics
7(2),1957,1073–1082. [Texte primaire intégral](https://msp.org/pjm/1957/7-2/pjm-v7-n2-p04-p.pdf)
consulté le10octobre2026 : remarque d'intégralité p1078 ; problème des matrices
binaires à marges prescrites p1079 ; critère p1080 ; algorithme glouton et
preuve pp1081–1082. Le choix des plus grands résidus de CP.2 est une
spécialisation de cet algorithme, lorsque toutes les colonnes ont somme j.
Son existence et ce glouton ne sont donc PAS des nouveautés.

Déduction du labo : pour A colonnes de somme j, les contraintes de Gale
se réduisent à 0<=H_t<=A et somme H_t=jA. En effet, toute somme de z lignes
est <=min(zA,jA). Affecter ensuite indépendamment les labels de chaque mode
réalise les degrés de chaque couche centrale. CP applique cette construction
à IG : suppression du quantificateur de graine et période P_deg des degrés.
L'audit établit l'antériorité de l'outil ; il n'établit ni la nouveauté ni
l'importance de cette application au problème causal.
