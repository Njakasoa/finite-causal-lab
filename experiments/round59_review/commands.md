# Commandes de reproduction

Depuis la racine du dépôt, Python standard uniquement :

```sh
python3 -B experiments/round59_review/check.py --write-complement experiments/round59_review/complement_certificate.json
python3 -B experiments/round59_review/check.py --output /tmp/round59_review_replay.json
python3 -B experiments/round59_review/check.py --help
```

Le premier appel construit le certificat complémentaire par permutation
exacte et recalcule tous les témoins. Les appels suivants permettent une
reproduction sans réécriture des sorties gelées. Le délai maximal du
vérificateur est540secondes ; l'exécution de référence dure moins d'une
seconde. Aucun balayage ou processus de calcul parallèle supplémentaire.

Le rejeu vers `/tmp` a été comparé à la sortie de référence après retrait
du seul temps d'exécution : identité complète. Les valeurs, dénombrements
et connexité du témoin direct concordent avec le vérificateur root.
Les empreintes SHA256 du manifeste ont été recalculées après gel ; son
propre contenu est exclu de `owned_files` pour éviter l'auto-référence.
