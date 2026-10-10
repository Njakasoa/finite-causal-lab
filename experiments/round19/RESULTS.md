# Boucle19 — obstruction scalaire et constante exacte

Pour m5,T3,r2,q≡4 modulo9, C=11502/978125 est la limite de q³(M_q−lambda_q).
Elle est strictement supérieure à la borne scalaire324/27875. Aucun tenseur
de variance minimale pour le profil minimal ne satisfait l’équation propre.
Le témoin optimal conserve pourtant cette variance minimale. Preuve :
[VO](../../proofs/variance_attainment_obstruction.md).

Les certificats contrôlent exactement90inégalités duales,15coordonnées inverses,
une graine, un incrément9 et864calendriers de trois régularisations. Le lot
[Sol](../round19_obstruction/RESULTS.md) ajoute4témoins m3,T5,5graines et un
candidat à variance minimale dont l’équation propre échoue. Le critère général
[SC](../../proofs/symmetry_covariance_criterion.md) explique les covariances
supplémentaires après symétrisation.

```bash
python3 -B -m experiments.round19.reproduce
python3 -B certificates/variance_obstruction.py experiments/round19/obstruction_certificate.json
python3 -B certificates/attainment_scan.py experiments/round19/expanded_scan.jsonl
python3 -B -m unittest discover -s tests -p test_variance_obstruction.py -v
python3 -B -m unittest discover -s tests -p test_attainment_scan.py -v
```

Le premier appel régénère deux certificats dans un dossier temporaire,
compare leurs octets et exécute les vérificateurs indépendants. Manifeste
reproduction.json :16sources et18archives protégées,1,537s lors de sa création.
Les16tests ciblés passent. Validation globale :358tests en49,927s, puis
toutes les reproductions exactes, total123,377s. Aucun flottant dans les identités scientifiques.

Les découvertes complètes, succès et échecs, sont archivées. Pour relancer
l’exploration dans un fichier nouveau (ne pas écraser les archives) :

```bash
python3 -B experiments/round19/explore_attainment.py /tmp/attainment-new-scan.jsonl --max-m 6 --max-T 8
```

Archive :702systèmes,671atteintes,21obstructions de degrés,10obstructions propres,
44,124s ;350orbites et3000pivots maximum,590s par processus. La vérification
indépendante porte sur les systèmes conservés, sans certifier exhaustivement
le générateur de paramètres et d’orbites. Les paramètres représentant une
classe de fractions ne sont pas toujours des graines entières à petit q.

Les limites universelles reposent sur les preuves VO/SC/AC/IG, pas sur le
balayage. Aucune formalisation compilée, valeur exacte générale à q fini ou
nouveauté établie. [Audit](../../literature/round19.md),
[revue de session](../../reports/round19_review.md),
[Claude : réponse brute](../round19_claude/review.md).
