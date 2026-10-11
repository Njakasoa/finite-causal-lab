# Validation du jalon40

Validation ciblée du nouveau lot, après le jalon39 intégralement validé.
Les194affirmations préexistantes sont comparées sémantiquement et leur
mise en forme est préservée. Les1700fichiers suivis hors README, STATE,
RESEARCH_QUESTION, registre, lanceur et empreinte de ce lanceur sont
inchangés par rapport à a5f0afcfbc4644eb910048fe5903dc8ebea341c4.

Commandes essentielles, lancées séquentiellement :

```bash
PYTHONPATH=src python3 -m unittest discover -s tests -v
python3 -B -m experiments.round40.reproduce
python3 -B experiments/round40_central/reproduce.py --baseline
python3 -B experiments/round40_central/reproduce.py --s -1 --triangle low
python3 -B experiments/round40_central/reproduce.py --s -1 --triangle high
python3 -B experiments/round40_central/reproduce.py --s 1 --triangle low
python3 -B experiments/round40_central/reproduce.py --s 1 --triangle high
```

Le contrôle d'intégration exécute les trois nouvelles affectations
`round_forty`, `round_forty_baseline`, `round_forty_domains` extraites
du corps de `main` dans `reproduce.py`, avec son vrai lanceur `command`.
Cela vérifie les appels et la lecture JSON réellement intégrés.
Chaque enfant est borné à600s ; les alarmes des vérificateurs sont plus
courtes. Les sorties comparées sont temporaires et les archives restent
inchangées. Aucun appelClaude ni essai exploratoire n'est rejoué.

`python3 -B reproduce.py` reste la commande complète pour tous les lots.
Les anciens lots n'ont pas été relancés au jalon40 ; leur dernière
validation intégrale est archivée dans `reports/round39_validation.*`.
Résultat ciblé40 : `reports/round40_validation.json` et `.log`.

Exécution achevée : code0,415tests en48,829s,59mutations rejetées ;
280.686s agrégées.
