# Reproduction et échec de harnais conservé

Une seule reconstruction structurelle, aucune classe IG nouvelle. Python
standard/Fraction, un calcul à la fois, plafond580s par enfant.

Premier passage : toutes les vérifications des230circuits sont passées,
puis la mutation family a été acceptée parce que la nouvelle valeur
était identique à la valeur de départ. Code et sorties conservés dans
first_failed_check.py / first_failed.log / first_failed.stderr :

```bash
python3 -B experiments/round33_full_review/check.py experiments/round33/full_circuits.json experiments/round33_full_review/verification.json > experiments/round33_full_review/check.log 2> experiments/round33_full_review/check.stderr
```

Correction du harnais : family devient invalid ; l'omission historique
retire précisément les12tétraèdres de parité, plutôt que12circuits
arbitraires. Le contrôle des cinq-circuits est renforcé en élimination
exacte sur a+b=1. Même commande pour le passage final, sorties check.log
et check.stderr. L'archive de l'échec n'est pas réexécutée par reproduce.

```bash
python3 -B experiments/round33_full_review/freeze.py
python3 -B experiments/round33_full_review/reproduce.py
```

L'entrée root full_circuits.json est empreintée. La preuve FD encore en
finalisation est relue mais pas incluse dans le manifeste. La reproduction
ne modifie aucun fichier gelé et ne relance aucun constructeur de root.
