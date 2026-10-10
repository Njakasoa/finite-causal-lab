# Partitions successives — quatrième boucle

10 octobre 2026. Python 3.12.3, bibliothèque standard, un processus de calcul.
Ces fichiers traitent les **témoins réalisables** et une recherche numérique
bornée. Le certificat global par dualité d'entropie est développé séparément
dans `entropy_certificate.py` et `certificates/diagonal_capacity.py`.

## Interface et classes

La source choisit un label X uniforme parmi n symboles et émet X pendant T
tours. Une préparation, une action triviale 0 choisie avant chaque observation,
deux états internes pour Q, état initial 0 fixé, horloge externe. Le premier
noyau tire conjointement le premier label et l'état ; aucun historique ou
aléa persistant supplémentaire n'est accessible au simulateur.

Une partition de labels en deux blocs est donnée à chaque coupure. Après
l'émission i au tour t, le simulateur rejoint le bloc de i à cette coupure.
Au tour suivant il émet dans son bloc avec les probabilités indiquées. Les
labels inutilisés ont une probabilité d'émission nulle. Les partitions fixes
et variables sont toutes deux autorisées.

Pour des émissions fixées, posons c_i le produit des probabilités d'émission
de i après le premier tour. La masse diagonale vaut alpha_i c_i. L'optimisation
initiale est le sac à dos fractionnaire
`max sum_i min(1/n, alpha_i*c_i)`, avec alpha>=0 et somme alpha=1.
Le générateur résout ce LP exactement par ordre décroissant des c_i. Le
vérificateur énumère indépendamment ses sommets : des labels saturés et au
plus un label partiel. Cette vérification ne résout pas l'optimisation des c_i.

## Recherche bornée

```bash
PYTHONPATH=src python3 -m experiments.round4.search_partitions --seconds 90 --restarts 4
```

Les partitions discrètes ont été énumérées exactement, modulo renommage des
labels, des blocs et permutation des coupures. Les deux derniers changements
préservent les produits diagonaux. Au moins deux blocs non vides suffisent :
une partition à un bloc peut être raffinée sans diminuer ses masses diagonales.
Chaque orbit reçoit quatre départs (un uniforme, trois aléatoires). Les
transferts de masse entre deux coordonnées utilisent une grille puis une
recherche locale ; il n'y a aucune hypothèse de convexité ou de succès global.

| n | T | Graine | Orbits / suites brutes | Temps s | Meilleure TV trouvée |
|---|---|---|---|---:|---:|
| 5 | 3 | 20261453 | 15 / 284 | 0,147 | 0,544681791881… |
| 6 | 3 | 20261463 | 27 / 1245 | 0,376 | 7/12 |
| 5 | 4 | 20261454 | 37 / 3746 | 0,622 | 0,590367197536… |

Les témoins à quatre labels affichés par la recherche ont exactement une
masse initiale nulle et des émissions nulles pour ce label. Ils se réduisent
donc aux étoiles à trois labels. Aucun témoin meilleur que l'étoile prolongée
n'a été trouvé. Les différences de l'ordre de 1e-13 entre représentations ne
constituent pas un gain. **Aucune optimalité globale ne découle de cet échec.**

Tous les paramètres sont rationalisés, puis les lois vérifiées par la DP
exacte du noyau. `verify_search.py` recalcule les chemins cachés, les blocs,
les produits diagonaux, le LP initial et la TV sans importer le noyau ou le
générateur. Les grands rationnels et les résultats de chaque orbit restent
dans `partition_search_results.json`.

Deux témoins à petits dénominateurs facilitent une inspection manuelle :

| n,T | Probabilités pleines | Distribution initiale (rare, plein, plein) | TV exacte |
|---|---|---|---|
| 5,3 | 67/120 à chaque ambiguïté | (19/67,24/67,24/67) | 525509/964800 |
| 5,4 | 2/3 aux deux premières, 3/5 à la troisième | (13/60,9/20,1/3) | 797/1350 |

`simple_stars_certificate.json` archive ces noyaux complets. Ils donnent des
bornes supérieures réalisables, pas une preuve que les biais choisis sont
optimaux.

## Coût de trois masses égales

Pour trois labels actifs, m=2 et T=3, la partition fixe uniforme donne le
coût `sum_i 1/c_i = 9`. Les partitions croisées donnent un témoin de coût
7,729031537981422… ; sa rationalisation exacte est archivée. Un témoin plus
simple avec biais plein t=3/7 donne `2/t+1/(1-t)^2=371/48 < 9`.
Ce sont des bornes **supérieures** de coût. Une borne inférieure universelle
requiert l'argument analytique ou le certificat dual développé séparément.

## Cycle rationnel à n=12,T=4

Les trois partitions sont `{0,1}|{2}`, `{1,2}|{0}`, `{2,0}|{1}`.
Chaque bloc émet uniformément et alpha=(1/3,1/3,1/3). Chaque label actif est
dans une paire deux fois et singleton une fois. Ses coefficient et masse
diagonale valent donc 1/4 et 1/12. Les neuf autres masses sont nulles.
Le recouvrement est exactement 1/4 et la TV exactement **3/4**.

`cycle12_certificate.json` archive le noyau complet. Le vérificateur
`verify_cycle12.py` réénumère tous les chemins cachés pour chaque mot constant
et valide toutes les métadonnées de partition. Il confirme le coût `12` et
l'arithmétique du coût statique `1+2^4=17`. La preuve que ce témoin est
globalement optimal et la comparaison universelle avec les mélanges statiques
sont des étapes analytiques distinctes ; ce vérificateur ne les revendique pas.

## Reproduction et limites

```bash
PYTHONPATH=src python3 -m experiments.round4.reproduce
```

Cette commande vérifie les empreintes attendues dans `reproduction.json`,
régénère les trois certificats déterministes dans un dossier temporaire,
compare leurs octets aux archives, puis lance les vérificateurs indépendants.
Elle ne réécrit aucun fichier suivi. Les temps de recherche flottante ne sont
pas reproductibles octet pour octet ; leurs paramètres rationnels archivés
sont vérifiés directement. Chaque sous-processus est limité à 600 secondes.
La création explicite d'un nouveau manifeste utilise `--report PATH`.

Des altérations de la TV et des probabilités d'émission ont été rejetées.
Aucune formalisation compilée ni nouveauté scientifique n'est établie par
ces calculs. Les graines, versions, temps, commandes et empreintes restent
dans les fichiers JSON de cette boucle.

## Quatre constructions de capacité, sans matrices denses

Le complément `capacity_examples.json` archive les quatre calendriers cycliques
de `proofs/entropy_capacity.md`. Seuls les labels utiles et les émissions
positives sont stockés : le plus grand alphabet n=540 n'entraîne aucune
matrice de 540 états ou énumération de 540^6 transcripts.

| K | m | Coupures N | n | Support complet de Q | TV exacte | Coût statique |
|---:|---:|---:|---:|---:|---|---:|
| 4 | 3 | 2 | 8 | 8 | 1/2 | 10 |
| 3 | 2 | 3 | 12 | 13 | 3/4 | 17 |
| 6 | 4 | 3 | 24 | 24 | 3/4 | 34 |
| 5 | 2 | 5 | 540 | 557 | 107/108 | 793 |

La préparation initiale est fixée, le premier noyau émet uniformément un des K
labels et rejoint son bloc. Les N noyaux suivants émettent uniformément dans
le bloc courant et mettent à jour l'état à partir de la partition suivante.
Toutes les lignes, y compris celles qui pourraient être inaccessibles, sont
normalisées. L'horloge est externe, les états persistants sont exactement les
m identifiants de blocs et il n'y a aucune graine corrélée gratuite.

```bash
python3 -B certificates/cyclic_capacity.py experiments/round4/capacity_examples.json
```

Le vérificateur ne dépend ni du noyau ni du générateur. Il parcourt les chemins
clairsemés pour reconstruire toute la loi des mots, additionne directement
la différence L1 contre les n mots constants de la source, contrôle chaque
masse diagonale 1/n et l'empreinte de la loi complète. Il vérifie aussi
`K | N*r*(q+1)`, les comptes de grands blocs et
`n = A = K*q^(N-D)*(q+1)^D`, avec `D=N*r*(q+1)/K`.
L'optimalité globale et la séparation universelle avec toute mémoire latente
fixe utilisent le théorème analytique ; ce calcul fini vérifie ses hypothèses
arithmétiques et les témoins, sans certifier la preuve analytique elle-même.
L'erreur élevée 107/108 sert de benchmark d'impossibilité de compression
précise avec ce budget mémoire ; ce témoin n'est pas présenté comme une
approximation prédictive précise.

Le module de reproduction régénère désormais **trois** archives déterministes,
dont cette famille, dans un dossier temporaire et contrôle leurs octets. Le
générateur autonome `capacity_examples` imprime par défaut ; il n'écrit un
fichier que si `--output PATH` est fourni explicitement.
