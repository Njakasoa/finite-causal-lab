# Boucle 11 — modèles de chemins et calendriers denses

10 octobre 2026. Deux vérifications distinctes complètent la preuve
analytique de `proofs/sparse_memory_threshold.md`. Les calculs restent
finis ; ils ne remplacent ni la forme normale ni le théorème spectral
primaire utilisé pour borner tous les transducteurs.

## Douze modèles rationnels : 278 lois complètes

Huit modèles sont des unions de chemins dans le régime T(n−m)<n ; quatre
sont des unions de cycles sur le bord T(n−m)=n. Chacun contient le canal
initial déterministe, toutes les lignes des noyaux joints, les partitions,
les succès par préparation et les empreintes des lois complètes.

| n | m | T | Composante maximale L ou bord | Succès certifié |
|---:|---:|---:|---:|---|
| 4 | 3 | 3 | 4 | 1/3 exact |
| 5 | 4 | 3 | 3 | approximant rationnel de (3−sqrt5)/2 |
| 8 | 6 | 3 | 4 | 1/3 exact |
| 10 | 7 | 3 | 10 | approximant rationnel de sigma_10 |
| 12 | 10 | 5 | 6 | approximant rationnel de sigma_6 |
| 6 | 5 | 4 | 3 | approximant rationnel de sigma_3 |
| 8 | 7 | 6 | 4 | 1/3 exact |
| 100 | 93 | 10 | 4 | 1/3 exact |
| 6 | 4 | 3 | bord | 1/4 exact |
| 8 | 6 | 4 | bord | 1/4 exact |
| 10 | 5 | 2 | bord | 1/4 exact |
| 12 | 8 | 3 | bord | 1/4 exact |

Ici sigma_L=1/[4cos²(pi/(L+2))]. Les approximants sont inférieurs à
sigma_L et à distance au plus 2^−80. Sur une chaîne, les probabilités
sont construites rationnellement par p_1=b, p_j=b/(1−p_(j−1)).
Les marges, la couleur de chaque paire et toutes les transitions sont
recalculées. Le simulateur n’utilise ni graine commune ni registre caché.

189 lois complètes de mots sont vérifiées, une pour chaque préparation
des douze modèles. Pour les onze modèles n<=12, 89 lois contrôlées sont
également recalculées avec la politique adaptative

    u_t=(t+sum_(j<t)(j+1)y_j) mod n, t indexé depuis zéro.

Leurs distances TV sont calculées par somme directe des différences de
masses et coïncident avec 1−R_i. Ces 89 lois ne constituent pas une
énumération de toutes les politiques ; la garantie uniforme relève de
la bijection causale prouvée. L’erreur du modèle n100,m93,T10 vaut
exactement 2/3. La nécessité de 93 états relève du théorème analytique.

## Encadrement de la première racine sans flottants

Poser F_0=F_1=1 et F_(j+1)=F_j−b F_(j−1). Les F_j sont les mineurs
dominants de I−sqrt(b) A, où A est l’adjacence du chemin à L+1 sommets.
Cette expression sert à la justification ; aucun sqrt flottant n’est calculé.
Si F_1,...,F_L>0 et F_(L+1)>=0, un complément de Schur donne une matrice
positive semi-définie, donc b<=sigma_L. Si un mineur dominant est <=0,
elle n’est pas définie positive, donc b>=sigma_L. Les deux tests encadrent
la **première** racine et évitent de supposer qu’un seul changement de signe
identifie la bonne racine d’un polynôme de degré supérieur à deux.

Le générateur emploie la récurrence. Le vérificateur utilise indépendamment
F_j(b)=sum_h (−1)^h binom(j−h,h)b^h. Il réutilise ensuite le vérificateur
antérieur des lois complètes, qui n’importe pas le générateur. Les lois
contrôlées sont calculées par récursion ; le générateur utilise une propagation
de dictionnaires. Relecture du code par three_round_construction : aucun
défaut de solidité identifié.

## Deux classifications finies dans le régime dense

À m2,T3,n5 et n7, les tenseurs entiers 2×2×2 de masse n représentent tous
les calendriers de forme normale, même avec blocs vides ou arêtes parallèles.
Les 792 et 3 432 tenseurs donnent 32 et 114 types sous 48 symétries.

Les témoins de succès 4322781189/72332302300 et 93242088/4139133965
dépassent respectivement 59/1000 et 9/400. Tous les 31 et 113 autres types
sont strictement exclus par des inégalités du dual entropique, calculées
par puissances entières de rationnels. Cela classe une unique orbite
optimale par instance, sans donner le succès optimal réel de cette orbite.
Le calendrier obtenu par répétition P,Q,P d’un optimum à deux tours est
exclu, même après réoptimisation des probabilités aux trois tours.

Voir `proofs/three_round_counterexample_notes.md` et les archives séparées
`experiments/round11_counterexamples/`. L’exploration flottante est conservée
avec son statut de découverte ; les vérifications exactes ne l’utilisent
pas. La régénération des certificats propose des poids à partir de cette
archive, puis vérifie toutes les exclusions. Elle ne relance pas le solveur.

## Commandes, mesures et empreintes

```bash
python3 -B -m experiments.round11.reproduce
python3 -B reproduce.py
```

La première commande régénère les deux certificats dans un répertoire
temporaire, compare leurs octets et lance les vérificateurs séparément.
Les fichiers d’origine ne sont pas réécrits. Chaque commande enfant est
bornée à 600 s ; un seul enfant de calcul à la fois. Python 3.12.3,
bibliothèque standard, aucune graine aléatoire ou dépendance nouvelle.

Génération des douze modèles : 0,034 s ; découverte dense archivée :
0,110 s ; reproduction indépendante initiale : 1,827 s. Les 16 nouveaux
tests passent en 1,617 s. Validation complète : **156 tests en 9,632 s,
reproduction totale 19,855 s**, journal `reports/round11_validation.log`.
Les tests incluent 14 altérations rejetées et deux contrôles complets.

SHA256 :

- Modèles, 459 298 octets :
  `3342c42aa1e9406a59ff93e2b1571cca0f5053ba4e4b73a276e901e47e7d114a`.
- Exclusions, 50 622 octets :
  `8016428e49935e389c14b0538d1bd88d76e8478ff308e8b5ca7d46ca434a3a11`.

Versions, commandes et empreintes des sources et archives figurent dans
`reproduction.json`. La première création du manifeste indique
provenance_checked=false ; la validation complète ultérieure contrôle
ses empreintes avant et après la régénération. Les temps sont des mesures,
pas des bornes de complexité. Aucune formalisation compilée.
