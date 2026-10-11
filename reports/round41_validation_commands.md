# Validation ciblée41

Base :75a25e90a4422e321d183f4c436dbafa7ac4d0b3.
Les fichiers scientifiques historiques sont contrôlés inchangés ; seuls
README,STATE,RESEARCH_QUESTION,registre,lanceur et son empreinte historique
sont autorisés à différer. Les196affirmations anciennes sont conservées.

```bash
python3 -B -m experiments.round41.reproduce --report experiments/round41/reproduction.json
python3 -m unittest discover -s tests -v
python3 -B experiments/round41_central/reproduce.py --all
```

La première commande a été exécutée une seule fois. L’intégration extrait
l’affectation `round_forty_one_central` de `reproduce.main` et utilise
sa vraie fonction `command`, après les415tests. Les empreintes du rapport
root précédent sont ensuite recontrôlées, sans répétition redondante de
ses96.77secondes de calcul. Chaque enfant est borné par600secondes,
un enfant à la fois. Les anciens lots ne sont pas relancés ; dernière
validation intégrale39.

Pour une reprise standard après gel :

```bash
python3 -B -m experiments.round41.reproduce
python3 -B experiments/round41_central/reproduce.py --all
```

Le lanceur global `python3 reproduce.py` contient également ces nouveaux
appels et les précédents. Aucun résultatπ0/p00 non prouvé n’est exigé
comme certificat universel.
