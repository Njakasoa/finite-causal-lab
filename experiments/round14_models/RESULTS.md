# Modèles rationnels optimaux approchés : deux états, quatre tours

10 octobre 2026. Python standard, un processus, limite590 secondes.
Tous les paramètres et probabilités du certificat sont des fractions exactes.
Les décimales du tableau sont tronquées par défaut à18 chiffres.

La bisection reste dans N(y)>0 ; elle n'utilise aucune racine extrinsèque
de l'équation polynomiale. Les intervalles ont largeur au plus2^−96.
Les noyaux normalisent les poids x,1,y dans chaque bloc. L'encodeur prend
la première colonne du label préparé, puis chaque émission retient le bloc
du label proposé au tour suivant ; la dernière transition conserve l'état.
La sortie ajoute l'action modulo n. Le modèle est commun à toutes les
préparations et politiques, avec temps externe et deux états persistants.

Le minimum des produits par label est une borne constructive. L'évaluation
de Rayleigh fournit une borne supérieure globale en utilisant le théorème
analytique d'optimalité de la famille. Ni les lois complètes ni les politiques
ne sont énumérées ; aucun calcul fini ne remplace cette preuve universelle.
Tous les écarts de succès sont strictement inférieurs à2^−96.

| q | n | u | v | Succès réalisable, tronqué |
|---:|---:|---:|---:|---:|
| 1 | 3 | 0 | 0 | 0.152402949199448107 |
| 2 | 5 | 0 | 1 | 0.023459387140871954 |
| 3 | 7 | 0 | 2 | 0.006380033237308725 |
| 3 | 7 | 1 | 1 | 0.006380033237308725 |
| 4 | 9 | 0 | 3 | 0.002376096375093432 |
| 4 | 9 | 1 | 2 | 0.002376096375093432 |
| 5 | 11 | 0 | 4 | 0.001074136731756560 |
| 5 | 11 | 1 | 3 | 0.001074136731756560 |
| 5 | 11 | 2 | 2 | 0.001074136731756560 |
| 6 | 13 | 0 | 5 | 0.000553371847748455 |
| 6 | 13 | 2 | 3 | 0.000553371847748455 |
| 7 | 15 | 0 | 6 | 0.000313162856846724 |
| 7 | 15 | 3 | 3 | 0.000313162856846724 |
| 10 | 21 | 0 | 9 | 0.000081889356287587 |
| 10 | 21 | 4 | 5 | 0.000081889356287587 |
| 25 | 51 | 0 | 24 | 0.000002363208785443 |
| 25 | 51 | 12 | 12 | 0.000002363208785443 |
| 100 | 201 | 0 | 99 | 0.000000009801988765 |
| 100 | 201 | 49 | 50 | 0.000000009801988765 |

Certificat SHA256 : `0856597b01b4f670cbe9d602df08c8dcabcb31ca36da235d95e081bed298bea2`.
Durée de génération : 0.087052 s.

Reproduction dans un répertoire neuf :

```bash
python3 experiments/round14_models/build.py --output-dir /tmp/finite-causal-round14-models
```

Le constructeur refuse d'écraser les archives et n'importe aucun vérificateur.
Le contrôle indépendant relève de certificates/binary_four_round_models.py.
