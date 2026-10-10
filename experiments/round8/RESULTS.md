# Quatre états, deux tours : couverture entière n9, n10 et n11

Le certificat prouve le minimum de λ=||A||₂² sur **toutes les matrices
entières non négatives 4×4** de somme n, pour les trois valeurs ci-dessous.
L'interprétation comme succès robuste 1/λ utilise la réduction analytique
de `proofs/robust_two_round_spectrum.md` : un encodeur informé à quatre états,
un même simulateur pour toutes les préparations, deux émissions, horloge
externe et absence de graine extérieure persistante.

| n | λ minimal exact | Types modulo permutations et transposition | Matrices minimales |
|---:|---|---:|---:|
| 9 | (7+√13)/2 ≈ 5,302775637732 | 1 | 96 |
| 10 | (9+√17)/2 ≈ 6,561552812809 | 3 | 648 |
| 11 | plus grande racine de z⁴−15z³+61z²−39z+1 ≈ 7,907484396345 | 1 | 576 |

Pour n9 et n10, le quotient équilibré réel admet déjà une réalisation
entière équitable. Ces instances ne nécessitent donc pas l'énumération pour
leur valeur optimale dès que la borne analytique correspondante est établie.
Le certificat apporte une classification complète des types et un contrôle
indépendant de la couverture. Pour n11, le type minimal est

```text
0 0 1 1
0 0 1 2
1 1 1 0
1 2 0 0
```

Cette matrice est symétrique ; son polynôme caractéristique propre est
z⁴−z³−7z²+5z+1. Le certificat utilise celui de son Gram indiqué dans la
table. Les matrices représentantes n9/n10 et toutes les multiplicités sont
archivées dans `certificate.json`.

## Pourquoi les marges équilibrées suffisent ici

Le calcul ne les suppose pas sans justification. Pour d le vecteur des
sommes de lignes, `||A||₂² >= (d₁²+…+d₄²)/4` ; la même inégalité vaut
pour les colonnes. Le vérificateur énumère **tous** les vecteurs d'entiers
non négatifs de somme n, par trois séparateurs dans n+3 positions. Parmi
ceux qui ne sont pas une permutation des marges équilibrées, il recalcule
le minimum exact de cette borne :

| n | Marges équilibrées fixées | Borne pour une marge déséquilibrée | Séparateur rationnel |
|---:|---|---:|---:|
| 9 | (3,2,2,2) | 23/4 | 27/5 |
| 10 | (3,3,2,2) | 7 | 33/5 |
| 11 | (3,3,3,2) | 33/4 | 791/100 |

Chaque optimum est encadré en rationnels **strictement sous** le séparateur,
lui-même strictement sous la borne de variance. Toute marge déséquilibrée
est donc exclue, y compris les lignes ou colonnes nulles. Cette exclusion
ne se déduit pas de la seule existence d'un optimum équilibré.

## Décompte exhaustif sans parcourir des millions de matrices

Pour un vecteur de lignes d fixé, le nombre de matrices vaut
`prod_i C(d_i+3,3)`. Le vérificateur additionne cette quantité sur les
vecteurs de lignes exclus. Les tables ayant les deux marges équilibrées
sont énumérées à marges fixées puis multipliées par `C(4,r)²`, où
`n=4q+r` : chaque choix des positions hautes dans les lignes et les colonnes
est en bijection avec les tables fixées par permutations indépendantes.
Le reliquat est exactement l'ensemble ayant les lignes équilibrées et les
colonnes déséquilibrées.

| n | Domaine entier | Lignes exclues | Colonnes exclues après lignes équilibrées | Deux marges équilibrées | Tables effectivement énumérées |
|---:|---:|---:|---:|---:|---:|
| 9 | 1 307 504 | 1 227 504 | 73 664 | 6 336 | 396 |
| 10 | 3 268 760 | 3 028 760 | 217 464 | 22 536 | 626 |
| 11 | 7 726 160 | 7 406 160 | 302 704 | 17 296 | 1 081 |

Au total, **12 302 424 matrices sont couvertes**, avec **2 103 tables
effectivement énumérées**. Il ne s'agit pas de prétendre avoir parcouru les
12 millions de matrices une par une.

Le générateur énumère les vecteurs de lignes admissibles successivement.
Le vérificateur indépendant remplit cellule par cellule le coin 3×3,
la dernière ligne et la dernière colonne étant forcées. Pour chaque table,
il calcule les **15 mineurs principaux** de pI−dAᵀA. Un mineur négatif
prouve que λ dépasse le séparateur p/d. Toutes les tables qui passent
correspondent exactement aux types archivés.

Les racines sont isolées à 80 bits par rationnels. Le vérificateur contrôle
les signes aux bornes, la positivité des dérivées au-dessus de la borne
basse, les polynômes caractéristiques et leurs facteurs répétés. Après
retrait de toutes les copies du facteur minimal, les coefficients positifs
du polynôme restant translaté à la borne basse excluent toute autre racine
plus grande. Cela inclut les matrices minimales non connexes de n10.

## Validation, reproduction et limites

```bash
python3 -B -m experiments.round8.reproduce
python3 -B certificates/four_state_spectrum.py experiments/round8/certificate.json
python3 -B -m experiments.round8.audit
```

La reproduction génère un fichier temporaire, compare ses octets à l'archive
puis exécute le vérificateur sans importer le générateur ni `src`. Elle
contrôle les empreintes attendues du manifeste et n'écrase aucun fichier.
L'option explicite `--report PATH` est réservée à la création du manifeste.
Les versions et temps figurent hors du certificat déterministe.

Découverte flottante : 0,115 s. Première génération exacte : 0,329 s ;
vérification indépendante : 0,309 s. Un travailleur, aucune graine aléatoire,
Python standard uniquement ; chaque calcul est borné à 600 secondes.
Le journal de découverte conserve également les premières valeurs suivantes
(5,469335…,6,640023…,7,916381…) : celles-ci sont des observations numériques,
pas des valeurs secondaires certifiées.

L'audit local rejette dix-sept altérations du certificat d'énumération et
contrôle l'absence de doublons parmi les 2 103 tables. Son journal est
`audit_results.json` ; aucun fichier de test préexistant n'est modifié.

## Construction d'arrondi en dimension variable

`gap_certificate.json` et le vérificateur indépendant
`certificates/rounded_spectral_gap.py` contrôlent les cinq constructions de
`proofs/integer_gap_asymptotics.md`, sans énumérer les matrices concurrentes.
Les trois paramètres sont m,q,r avec n=mq+r.

| (m,q,r) | n | Variance des colonnes eta(l−eta)/l | ||E||∞ exact | Borne universelle sur le gap de normes |
|---|---:|---:|---:|---:|
| (5,21,2) | 107 | 2/3 | 16/9 | 1/19404 |
| (7,28,3) | 199 | 3/4 | 39/8 | 1/43904 |
| (7,29,5) | 208 | 6/5 | 176/25 | 1/50460 |
| (10,40,4) | 404 | 4/3 | 25/9 | 1/128000 |
| (6,24,3) | 147 | 0 | 4/3 | 1/27648 ; gap effectivement nul |

Le vérificateur recalcule l'arrondi cyclique X, les sommes de colonnes,
la correction `Y=floor(u)J+diag(F−c−l floor(u))`, la symétrie et les marges.
Il contrôle les sommes nulles de chaque ligne et chaque bloc de E, puis
la variance exacte, la norme infinie et un majorant rationnel du résidu.
La racine positive lambda de la relaxation et le rapport des coordonnées
du vecteur de Perron sont encadrés par rationnels à 80 bits.

En plus de ces identités, une vérification spectrale **directe** contrôle
les mineurs dominants de `(lambda_basse+1/[4q²(q−2m)])I−C`. Ils sont
strictement positifs pour les cinq matrices. Le critère de Sylvester prouve
donc la borne finie sur leur norme, sans solveur flottant ni dépendance
algorithmique envers l'argument de perturbation. Les bornes rationnelles
de succès relatif et absolu sont également recalculées. Dans le dernier
cas, eta=0 et le résidu nul donnent un vecteur propre strictement positif
pour lambda : la matrice atteint exactement la relaxation, même si E≠0.

Ces cinq instances vérifient les constructions et les bornes finies IG.1–3.
La validité universelle et les limites asymptotiques IG.7 restent des
preuves analytiques distinctes ; elles ne sont pas inférées de ces exemples.
Le compteur `verified_rounded_gap_instances=5` reste séparé des trois optima
matriciels et des témoins opérationnels. Aucun noyau de transducteur nouveau
n'est inclus ici. Construction et vérification initiales : 0,008 s.

Les optima matriciels sont exacts sur le domaine annoncé. Leur portée
opérationnelle dépend de la preuve analytique citée ; cette vérification
n'est pas une formalisation compilée. Aucun nouveau modèle opérationnel
n'est ajouté au compteur des témoins. Aucune nouveauté scientifique n'est
déduite de ces instances ou d'une absence d'antécédent identifié.
