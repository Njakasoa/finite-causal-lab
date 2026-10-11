# CK51 — circuits doux et projection des paramètres libres

Voir proof.md pour le contrat, la preuve et ses limites. Ce lot conserve
SC51 etSP51 gelés et n'emploie quePython standard, des coefficients entiers
et des calculsFraction exacts. Aucun solveur flottant ni nouvel appelClaude.

```bash
python3 experiments/round51_circuits/build.py
python3 experiments/round51_circuits/check.py --output /tmp/ck51-verification.json
```

Alarme540s par commande ; un processusPython de calcul à la fois. Le
contrôle observé prend environ1,5s. Il énumère indépendamment tous les
circuits minimaux sur les64sur-supports, reconstruit les formes de coût,
les14restrictions rationnelles et696polarisations nulles, puis rejette
sept mutations. Il ne vérifie pas de stationnarité ni de faisabilité.

certificate.json est déterministe ; verification.json conserve la durée
observée. L'option--output permet de rejouer sans écraser ce rapport.
