# Boucle treize : modèles généraux et quatre classifications finies

10 octobre 2026. Bibliothèque standard Python 3.12.3, un calcul à la fois,
limite de 590 secondes pour cette reproduction. Aucun solveur flottant
n'est relancé par la commande exacte.

## Commandes et résultats

```bash
python3 -B -m experiments.round13.reproduce
python3 -B certificates/integer_margin_horizon.py experiments/round13_models/certificate.json
python3 -B experiments/round13_search/certify.py
python3 -B reproduce.py
```

La reproduction initiale autonome dure 2,349 secondes. Elle contrôle les
empreintes, régénère dans un répertoire temporaire, compare les octets des
deux certificats et des diagnostics, puis relance les vérifications exactes.
Les sources et archives sont encore identiques après ces opérations.
Le rapport détaillé est `reproduction.json`.

La validation globale passe : **200 tests en 44,509 secondes**, puis
toutes les reproductions anciennes et nouvelles ; durée totale 105,582 s.
Journal : `../../reports/round13_validation.log`. Les 31 nouveaux tests
couvrent les nouveaux certificats et les identités symboliques, ainsi que
les altérations de couvertures, poids, états, transitions et probabilités.

## Modèles des classes d'atteinte

Dix-neuf triplets (n,m,T), indiqués dans `../round13_models/RESULTS.md`,
donnent **241 noyaux normalisés et 232 probabilités de mots constants**.
Le vérificateur n'importe ni le constructeur ni le noyau `src` : il contrôle
les marges et les degrés des deux couches sans reconstruire les fenêtres
cycliques choisies par le constructeur. Il recalcule le polynôme de racine
par une expression dérivée différente.

Le succès minimal réalisé est rationnel et inférieur à la borne calculée
f(z)^(-T), avec différence strictement inférieure à 2^−80 dans les 19 cas.
Le maximum des écarts relatifs est aussi inférieur à 2^−70. Les fractions
complètes figurent dans le certificat ; aucune décimale ne sert de preuve.
L'action précède l'observation, le même encodeur et les mêmes noyaux
servent à toutes préparations et politiques. L'état persistant est borné
par m avant et après chaque émission ; le temps est externe.

Cette vérification ne prouve pas GH pour tous les paramètres et n'énumère
pas les lois complètes ni les arbres de politiques. Les garanties
universelles et l'optimalité des limites réelles utilisent les preuves
analytiques distinctes `general_horizon_integer_margins.md` et la forme normale.

SHA256 modèle :
`413e09b62a03acdeb7098d092ac1f36ed8d6a2c7c5e87ff5229110c65ccea24e`.

## Classifications binaires aux horizons quatre et cinq

| n | T | Types équilibrés | Exclusions | Orbites optimales | Tenseurs couverts |
|---:|---:|---:|---:|---:|---:|
| 5 | 4 | 17 | 16 | 1 | 15 504 |
| 5 | 5 | 35 | 33 | 2 | 376 992 |
| 7 | 4 | 62 | 60 | 2 | 170 544 |
| 7 | 5 | 272 | 270 | 2 | 12 620 256 |

Total : 386 types, 379 exclusions rationnelles et 13 183 296 tenseurs
couverts. La couverture ne consiste pas à visiter les 13 millions de
tenseurs. Le dual uniforme exclut analytiquement les marges déséquilibrées ;
le vérificateur construit toutes les orbites des calendriers équilibrés
sous les n! permutations de labels, vérifie leur disjonction et leur
cardinal total de 652 289 multisets.

Les certificats seuls réduisent aux 7 orbites retenues. Les égalités entre
elles sont démontrées séparément dans `../../proofs/binary_horizon_counterexamples.md` :
uniformité pour n5,T5 ; poids symboliques positifs et égalité primal-dual
pour n7,T4/T5. Les tests recalculent leurs signatures formelles de blocs.
Les optima T4 ont quatre partitions distinctes : ils réfutent la simple
répétition d'un optimum T2, même après réoptimisation des probabilités.

SHA256 recherche :
`6348f72ce7423e1ada4293b4855026558b94c3b9911f2c552e372aa41029ecc6`.

## Échecs et limites conservés

Sept arrondis de poids insuffisants sont conservés dans
`../round13_search/build_diagnostics.json`. Le triplet (14,5,2) échoue
au critère d'atteinte et a été remplacé par (24,5,2) ; cette obstruction
est testée et documentée. Une erreur de syntaxe de commande a précédé
une première génération valide mais incomplète à 18 cas : les fichiers
et le constructeur exact sont conservés dans `../round13_models/initial_18/`.

Aucun contre-exemple aux couches adjacentes n'est trouvé dans les quatre
cas classés. Cela ne constitue pas une preuve pour les classes obstructives
générales. Aucune formalisation compilée, priorité ou percée majeure établie.
