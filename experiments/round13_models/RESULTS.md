# Témoins rationnels : tous horizons et mémoires

10 octobre 2026. Une expérience Python standard, un processus, borne600 secondes.
Les fractions du certificat sont exactes. Les décimales ci-dessous sont des
troncatures par défaut à18 chiffres, et ne servent pas de preuve.

Le même encodeur déterministe et les mêmes noyaux servent à toutes les
préparations et politiques adaptatives. Une émission propose un label selon
son poids normalisé dans le bloc courant, émet (label+action) modulo n, puis
retient le bloc du label au prochain tour. La dernière transition conserve
l'état courant. L'horloge est externe ; aucune graine persistante extérieure.

Le succès de chaque label est son produit de probabilités le long du mot
constant décodé. Cela évite toute énumération de mots ou de politiques.
Le minimum de ces produits est une borne constructive exacte ; GH.1 donne
la borne supérieure universelle f(z)^(-T). La garantie uniforme utilise
la preuve analytique et la bijection causale modulaire, pas une exploration finie.

| n | m | T | k | a | b | Succès réalisable, tronqué |
|---:|---:|---:|---:|---:|---:|---:|
| 5 | 2 | 6 | 3 | 2 | 3 | 0.003617678322785764 |
| 7 | 2 | 6 | 3 | 4 | 3 | 0.000510687056880908 |
| 9 | 2 | 3 | 1 | 3 | 6 | 0.010750349353226120 |
| 5 | 3 | 3 | 2 | 3 | 2 | 0.185037375248639494 |
| 7 | 3 | 6 | 2 | 3 | 4 | 0.005489345835976785 |
| 8 | 3 | 3 | 2 | 6 | 2 | 0.049902258931829182 |
| 7 | 4 | 4 | 3 | 4 | 3 | 0.091307080814631965 |
| 15 | 4 | 3 | 2 | 9 | 6 | 0.018494341094139252 |
| 18 | 4 | 3 | 1 | 6 | 12 | 0.010750349353226120 |
| 16 | 5 | 3 | 0 | 4 | 12 | 0.029764254360820679 |
| 24 | 5 | 4 | 3 | 16 | 8 | 0.001853761087194250 |
| 25 | 6 | 3 | 0 | 10 | 15 | 0.013634698023690345 |
| 25 | 6 | 4 | 0 | 5 | 20 | 0.003264198938675397 |
| 6 | 4 | 3 | 2 | 6 | 0 | 0.250000000000000000 |
| 8 | 3 | 4 | 3 | 8 | 0 | 0.018518518518518518 |
| 5 | 2 | 5 | 3 | 5 | 0 | 0.009259259259259259 |
| 8 | 3 | 2 | 1 | 4 | 4 | 0.133974596215561353 |
| 10 | 4 | 2 | 1 | 8 | 2 | 0.152402949199448107 |
| 24 | 5 | 2 | 1 | 8 | 16 | 0.042893218813452475 |

Certificat SHA256 : `413e09b62a03acdeb7098d092ac1f36ed8d6a2c7c5e87ff5229110c65ccea24e`.
Durée de génération : 0.029618 s.

Reproduction dans un répertoire neuf :

```bash
python3 experiments/round13_models/build.py --output-dir /tmp/finite-causal-round13-models
```

Cas demandé puis exclu de la construction : (n,m,T)=(14,5,2). Il donne
q=2,r=4,l=1,k=1,b=10,a=4 ; Tr=8 ne divise pas ka=4, tandis que
Tl=2 divise (T-k)a=4. La relaxation est strictement inaccessible au
domaine entier. Ce cas est remplacé par (24,5,2), qui satisfait GH.5.

Le constructeur refuse d'écraser ses archives et n'importe aucun vérificateur.
La validation indépendante est à effectuer avec certificates/integer_margin_horizon.py.
