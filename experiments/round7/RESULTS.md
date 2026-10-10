# Frontière entière à trois états et deux tours

Le calcul exact couvre **toutes** les matrices entières non négatives 3×3
de somme n, pour n=7,…,12 : **288 925 matrices**, sans retirer les lignes ou
colonnes vides. La grandeur minimisée est λ=||A||₂². Le succès robuste associé
est 1/λ, en utilisant la réduction analytique de
`proofs/robust_two_round_spectrum.md` : un encodeur informé à trois états,
un seul jeu de noyaux commun à toutes les préparations, deux émissions,
horloge externe et aucune graine extérieure persistante.

| n | Matrices couvertes | λ minimal exact | Types minimaux | Matrices minimales |
|---:|---:|---|---:|---:|
| 7 | 6 435 | plus grande racine de z³−11z²+33z−16 | 1 | 36 |
| 8 | 12 870 | 4+2√3 | 2 | 27 |
| 9 | 24 310 | 9 | 5 | 55 |
| 10 | 43 758 | (17+√33)/2 | 1 | 18 |
| 11 | 75 582 | plus grande racine de z³−19z²+73z−16 | 1 | 36 |
| 12 | 125 970 | 16 | 9 | 120 |

« Type » signifie modulo permutations des lignes, permutations des colonnes
et transposition. Toutes les matrices représentantes et leurs multiplicités
figurent dans `certificate.json` ; aucune longue liste de matrices exclues
n'est archivée.

À n=7, le représentant minimal est `[[0,0,2],[0,1,1],[2,1,0]]`,
avec λ≈5,7187096904. Les **36 matrices binaires** de somme 7 sont aussi
énumérées séparément. Leur minimum vaut **3+2√2≈5,8284271247**, atteint
par 18 matrices d'un seul type, `[[0,1,1],[1,0,1],[1,1,1]]`.
Les intervalles rationnels sont disjoints : les multiarêtes améliorent donc
strictement le minimum, indépendamment de l'arrondi décimal.

À n=8, les deux types sont `[[0,1,1],[1,0,2],[1,2,0]]` et
`[[0,1,1],[1,1,1],[1,1,1]]`. La classe multiple et la classe simple
ont ici le même optimum.

## Ce que le vérificateur prouve

Le générateur utilise des compositions faibles récursives. Le vérificateur
indépendant utilise les huit séparateurs parmi n+8 positions : c'est une
bijection avec les neuf entrées non négatives de somme n. Il contrôle le
compte total C(n+8,8), les classes minimales et leurs multiplicités.

Pour chaque matrice, il calcule G=AᵀA et les sept mineurs principaux de
pI−dG, où p/d est un séparateur rationnel. Tous ces mineurs non négatifs
équivalent à la positivité semi-définie. Un mineur négatif prouve donc
λ_max(G)>p/d. Les compteurs du premier mineur négatif sont recalculés.
Les séparateurs sont 29/5,15/2,9,57/5,13791/1000,16 respectivement.

Les matrices qui passent sont exactement les types archivés. Leur polynôme
caractéristique est recalculé en entiers. La division polynomiale exacte,
un encadrement rationnel de largeur au plus 2^−80, les signes aux bornes,
la monotonie du polynôme au-dessus de la borne basse et un second contrôle
de positivité identifient leur même plus grande valeur propre. Pour les
valeurs 9 et 16, positivité et annulation du déterminant suffisent.
Le contrôle de canonicalisation trie les lignes après chaque permutation
des colonnes, avec et sans transposition ; le générateur utilise explicitement
toutes les permutations. Ainsi la couverture et la classification ne reposent
ni sur une tolérance flottante ni sur un filtre de marges équilibrées.

Cette chaîne constitue une **vérification exacte finie** de l'optimisation
matricielle. Son interprétation comme optimum de tous les simulateurs repose
sur le théorème analytique cité. Elle n'est pas une formalisation compilée de
ce théorème, et n'établit aucune nouveauté bibliographique.

## Témoins opérationnels rationnels

`operational_certificate.json` contient trois modèles : n7 multiple,
n8 simple et n8 multiple. Le vérificateur séparé recalcule **23 lois
conditionnelles complètes**, encodeur et transitions compris.
Les succès minimaux valent respectivement `1000000000/5718709703` et
`732050807/5464101614` pour les deux modèles n8. Ce sont des témoins
rationnels proches des optima algébriques ; ils ne sont pas présentés comme
réalisations exactes de probabilités irrationnelles.

## Extension de découverte conservée

L'extension a énuméré numériquement toutes les 203 490 matrices pour n13
et les 319 770 matrices pour n14, en 4,026 secondes. Elle conserve :

| n | Minimum approximatif | Types candidats |
|---:|---:|---|
| 13 | 19,0521848345 | `[[0,1,3],[1,1,2],[3,2,0]]` |
| 14 | 22,1046863561 | `[[0,2,2],[2,0,3],[2,3,0]]` ; `[[0,2,2],[2,1,2],[2,2,1]]` |

À n13, le polynôme candidat est z³−29z²+190z−9 et l'orbite a 36
matrices. À n14, le facteur candidat est z²−25z+64 et chaque orbite a
18 matrices. Aucun certificat exhaustif fini n'est archivé pour ces deux
cas. Leurs valeurs sont désormais couvertes par la preuve analytique pour
tout n de `proofs/integer_matrix_extrema.md`. La liste des types reste une
découverte numérique, sauf l'unicité analytique de n13 dans la famille
cubique. Le calcul flottant seul ne suffit pas à établir ces conclusions.

## Commandes, temps et reproduction

```bash
python3 -B -m experiments.round7.reproduce
python3 -B certificates/integer_matrix_spectrum.py experiments/round7/certificate.json
python3 -B -m experiments.round7.audit
```

La reproduction régénère les certificats dans un répertoire temporaire,
compare leurs octets aux archives, puis appelle les vérificateurs séparés.
Elle vérifie les empreintes attendues du manifeste ; elle ne modifie aucun
fichier archivé. L'option explicite `--report PATH` permet de créer le manifeste
initial. Les versions figurent dans ce manifeste, jamais dans le certificat
mathématique déterministe. Les découvertes et leurs temps sont seulement
contrôlés par empreinte, sans réexécuter l'exploration flottante.

Un seul travailleur, aucune graine aléatoire, aucun solveur ou bibliothèque
externe. Première découverte n7…12 : 2,196 s. Deuxième calcul : 8,597 s,
dont génération exacte 2,084 s, vérification indépendante 2,487 s et extension
n13/n14 4,026 s. Les journaux `calculation2.json`, `audit_results.json` et
`reproduction.json` conservent les mesures. L'audit rejette treize altérations
et contrôle les 6 435 compositions distinctes de n7 en 0,262 s.
Chaque calcul est borné à 600 secondes ; la limite du laboratoire est
quatre processus de calcul concurrents au plus. Cette boucle n'en utilise
qu'un à la fois.
