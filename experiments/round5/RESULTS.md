# Préparations non uniformes — cinquième boucle

10 octobre 2026. Bibliothèque standard ; un seul calcul à la fois, limité à
120 secondes pour la recherche. Aucune optimalité continue déduite d'un
solveur flottant, aucune nouveauté établie, aucune formalisation compilée.

## Interface et recherche

La source tire X selon une des cinq préparations fixes ci-dessous, puis
répète X pendant T tours. Trois labels, deux états persistants pour Q,
action unique 0 avant chaque observation, horloge externe, aucune graine
persistante gratuite. Le simulateur choisit sa propre loi du premier label.
Après chaque émission, son état est le bloc courant du label émis.

| Préparation | Horizons |
|---|---|
| (1/2,1/3,1/6) | T=3..10 |
| (4/5,3/20,1/20) | T=3..10 |
| (1/2,1/4,1/4) | T=3..10 |
| (2/5,7/20,1/4) | T=3..10 |
| (9/20,3/10,1/4) | T=3..10 |

Les trois partitions utiles ont pour paire (0,1), (0,2) ou (1,2), avec
l'autre label singleton. Tous les histogrammes de N=T-1 coupures sont
examinés. L'ordre des coupures préserve les produits diagonaux. Répéter une
même loi à chaque occurrence d'une paire est suffisant après normalisation
des moyennes géométriques des émissions : les deux produits ne diminuent pas.

Pour des coefficients diagonaux c_i fixés, le LP initial maximise
`sum min(p_i,alpha_i*c_i)`, avec alpha>=0 et somme alpha=1. Le générateur le
résout par ordre des c_i ; le vérificateur énumère indépendamment ses sommets.
Chaque histogramme reçoit huit départs de recherche coordonnée, ainsi que
des départs scalaires spécialisés lorsqu'il forme une étoile. Graine
20261501 ; paramètres, temps et chaque résultat restent dans
`search_results.json`.

```bash
python3 -B -m experiments.round5.search --seconds 120 --restarts 8 --output experiments/round5/search_results.json
```

## Résultats et échecs conservés

Pour les trois premières préparations, les meilleurs essais gardent la
plus grosse masse dans un singleton et utilisent uniquement la paire (1,2)
aux N coupures. Pour (2/5,7/20,1/4), les premières améliorations trouvées sur
les comptes équilibrés apparaissent à T=5 avec les rencontres (1,3), puis
T=7 avec (2,4). Pour (9/20,3/10,1/4), une seule paire est sélectionnée aux
T=3..5, puis les rencontres sont (1,4), (1,5), ..., (1,8).

Tous les meilleurs témoins saturent les deux plus grandes masses, à égalité
près. Aucun contre-exemple à cette propriété n'a été trouvé ; l'échec de
la recherche ne la prouve pas. Les gains proches de 1e-15 sont sensibles à
l'arrondi de l'objectif flottant et ne constituent pas une résolution fiable
de l'optimisation continue, même si leurs témoins rationnels sont valides.

Échec méthodologique conservé : avant l'ajout des départs scalaires, pour
(4/5,3/20,1/20), T=3, la recherche équilibrée stagnait à un recouvrement
0,9500000000000001 ; les départs scalaires ont trouvé 0,9500341076277166.
Ce cas montre pourquoi un meilleur témoin qu'un essai équilibré ne suffit
pas à prouver la sous-optimalité de toute la classe équilibrée.

## Sous-optimalité équilibrée certifiée à T=3

Pour p=(1/2,1/4,1/4), utiliser la paire (1,2) aux deux coupures, avec
probabilité 4/5 pour le label 1. La loi initiale des labels est
`(1/2,25/64,7/64)`. Les diagonales valent
`(1/2,1/4,7/1600)` ; le recouvrement est **1207/1600** et la TV **393/1600**.

Cette erreur est strictement inférieure à celle de **tous** les modèles
de la classe à comptes équilibrés, pas seulement aux essais numériques.
Les trois histogrammes équilibrés à deux coupures sont (1,1,0), (1,0,1)
et (0,1,1). Pour chacun, le certificat couvre les trois possibilités de
label partiel au sommet du LP initial. Le seuil 1207/1600 dépasse la somme
des deux plus grandes masses, 3/4 : un sommet qui l'atteindrait devrait
couvrir deux labels au plafond et le troisième à la masse résiduelle.

Pour chaque choix, neuf vecteurs entiers de poids prouvent que le coût
initial requis dépasse strictement 1, par la borne entropique. Le vérificateur
compare uniquement des produits et puissances entières : si les poids sont
a_i, A=sum a_i, les exigences d_i et les masses de blocs A_B, il vérifie

`A^A * product(d_i^a_i) * product(A_B^(count_B*A_B)) > product(a_i^(T*a_i))`.

Les dénominateurs des d_i sont passés dans le membre droit exactement.
Cette conclusion utilise les lemmes analytiques de forme normale, de LP et
de dualité entropique ; leur preuve universelle n'est pas formalisée par le
calcul fini. L'optimum global sur toutes les partitions n'est pas calculé ici.

## Certificats et reproduction

`certificate.json` contient 40 instances, deux témoins par instance, le témoin
simple ci-dessus et neuf certificats duaux. Le vérificateur
`certificates/nonuniform.py` n'importe ni le noyau ni les générateurs. Il
vérifie préparation, mémoire, normalisation, produits diagonaux, TV, optimum
du LP initial à émissions fixées et complétude des neuf exclusions.

```bash
python3 -B certificates/nonuniform.py experiments/round5/certificate.json
python3 -B -m experiments.round5.reproduce
```

La reproduction vérifie les empreintes attendues du manifeste, régénère le
certificat dans un dossier temporaire et compare ses octets. Elle conserve
toutes les archives ; seul `--report PATH` autorise l'écriture d'un manifeste.
La recherche flottante et ses temps ne sont pas relancés pour cette vérification.

## Complément : quarante optima de comptes certifiés par intervalles

Le théorème analytique `proofs/nonuniform_one_missing_state.md` réduit
désormais le problème global à deux labels pleins (les deux plus gros poids),
un rare et des rencontres rare–plein. Sous ce théorème, `optimal_counts.json`
certifie le compte optimal et un encadrement rationnel de la TV optimale
pour chacune des quarante instances. Cette conclusion supplémentaire ne
repose pas sur la recherche coordonnée ci-dessus.

Pour chaque r=0,...,N, le certificat encadre la racine scalaire alpha puis
les racines de `t+(alpha/p_i)*t^(r_i+1)=1`. Les racines t sont encadrées à
80 bits par puissances entières. Aux extrémités alpha_lo et alpha_hi, les
inégalités de budget vérifiées exactement impliquent
`alpha_lo <= alpha_opt <= alpha_hi`. La monotonie donne ensuite un intervalle
de gain F_r. Pour le compte retenu, sa borne inférieure dépasse strictement
toutes les bornes supérieures concurrentes. Les comptes nuls utilisent t=1
exactement, sans appliquer une équation de stationnarité inappropriée.

| Préparation | Comptes optimaux pour T=3,4,...,10 |
|---|---|
| (1/2,1/3,1/6) | (0,2), (0,3), ..., (0,9) |
| (4/5,3/20,1/20) | (0,2), (0,3), ..., (0,9) |
| (1/2,1/4,1/4) | (0,2), (0,3), ..., (0,9) |
| (2/5,7/20,1/4) | (1,1), (1,2), (1,3), (2,3), (2,4), (3,4), (3,5), (3,6) |
| (9/20,3/10,1/4) | (0,2), (0,3), (0,4), (1,4), (1,5), (1,6), (1,7), (1,8) |

Le premier compte correspond au plein le plus lourd. Dans **27 instances**,
le compte zéro prouve que la mémoire latente fixe est optimale. Dans les
**13 autres**, la séparation stricte avec ce compte certifie un gain dynamique
sur toute la classe statique, sous le même théorème analytique. Les valeurs
réelles optimales sont encadrées ; aucune atteinte rationnelle générale ni
formalisation compilée du théorème n'est revendiquée.

```bash
python3 -B certificates/nonuniform_optima.py experiments/round5/optimal_counts.json
```

Le module de reproduction régénère désormais les deux certificats dans un
dossier temporaire. Son champ `certified_global_optima=40` est séparé des
81 témoins finis et de l'exclusion équilibrée.
