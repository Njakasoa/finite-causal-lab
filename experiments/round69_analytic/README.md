# Sous-lot analytique69

Dossier propre : marges114/115, contexte hard10,t>1. Aucun fichier≤68
modifié. Aucun appel externe ni sous-agent. Python standard et rationnels
exacts ; une expérience à la fois, chacune bornée à540s.

`marginal_reductions.md` démontre l'exclusion marginale115− et une
classification CP sur l=r. La famille114− restante possède un témoin
marginal strict, conservé explicitement. Ces résultats ne démontrent pas
la stationnarité ni l'alignement H0∪H1.

Rejeu autonome sans écraser la sortie archivée :

```bash
python3 -B experiments/round69_analytic/check.py --output /tmp/round69-analytic.json
```

La sortie de référence est `verification.json`. Aucun modèle historique
n'est importé par ce checker. Le diagnostic `companion_probe.py` réutilise
seulement la géométrie marginale66 pour chercher un adversaire rationnel
à une comparaison non prouvée ; ce diagnostic ne certifie aucune couverture.

`companion_order_failure.md` donne un contre-exemple exact à une comparaison
des compagnons doux. Le second rejeu autonome est :

```bash
python3 -B -m experiments.round69_analytic.counterexample --output /tmp/round69-counterexample.json
```

La sortie `counterexample_verification.json` conserve les deux minorants,
les28slacks et les moyennes ; le témoin n'est pas stationnaire. La revue
des sections marginales/CP de la preuve racine figure dans `review.md`.

Statut : GEL favorable, FROZEN_FAVORABLE_EXACT_REVIEW. La contre-revue root
est favorable ; manifest.json conserve les empreintes. Les deux commandes
ci-dessus écrivent hors du dossier gelé et suffisent aux résultats établis.
Le diagnostic compagnon n'a pas besoin d'être relancé.
