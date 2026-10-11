# Reproduction ciblée

Depuis la racine du dépôt, Python standard uniquement :

```sh
python3 -B experiments/round60_review/check_scaled_stationarity.py
python3 -B experiments/round60_review/check_scaled_stationarity.py --output /tmp/round60_independent_replay.json
python3 -B experiments/round60_rectangles/check.py --output /tmp/round60_rectangles_replay.json
python3 -B experiments/round60_rectangles/check_scaled_exposure.py --output /tmp/round60_scaled_exposure_replay.json
python3 -B experiments/round60_review/check_scaled_stationarity.py --help
```

Les fichiers de référence gelés ne sont réécrits que par la première
commande. Les autres commandes préservent les sorties de référence.
Le contrôleur indépendant limite son calcul à540secondes ; l'exécution
de référence est inférieure à une seconde. Pas de balayage.

Le premier recalcul autonome effectué en ligne a été conservé dans le
script autonome : même élimination rationnelle, mêmes valeurs, même
orientation reconstruite sans lecture du noyau historique. Les deux
rejeux root sont identiques à leurs JSON gelés. Le rejeu indépendant
est comparé à sa référence en ignorant uniquement la durée d'exécution.
