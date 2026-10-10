# Commandes et décisions conservées

Répertoire de travail : dépôt local finite-causal-lab, base e50e42e.
Chaque commande de calcul est lancée séparément. Python standard,
`Fraction`, plafond interne460s ; aucune autre nouvelle instance.

1. Lecture README/STATE/RESEARCH, CO, CT, CM, VF, PB, RC et ID.
   Le candidat rare est dérivé analytiquement par COX.9–11.
2. Premier certificat exact,0,045737704s, statut certified :

```bash
python3 -B experiments/round33_order/build.py experiments/round33_order/certificate.json > experiments/round33_order/build.log 2> experiments/round33_order/build.stderr
```

3. Le dual de solveur est remplacé par COX.6, dont le coût réduit est
   une somme explicite de produits positifs. Même unique instance,
  0,046295030s, statut certified :

```bash
python3 -B experiments/round33_order/build.py experiments/round33_order/certificate.json > experiments/round33_order/build_explicit_dual.log 2> experiments/round33_order/build_explicit_dual.stderr
```

4. Premier passage indépendant, PASS,20mutations rejetées :

```bash
python3 -B experiments/round33_order/check.py experiments/round33_order/certificate.json
```

5. Version finale du checker, avec reconstruction explicite des quatre
   contrastes et sous-gradient PB complet ; sorties archivées :

```bash
python3 -B experiments/round33_order/check.py experiments/round33_order/certificate.json experiments/round33_order/verification.json > experiments/round33_order/check.log 2> experiments/round33_order/check.stderr
```

6. Gel et reproduction déterministe ; la reproduction ne modifie pas
   les fichiers gelés et reconstruit dans un répertoire temporaire :

```bash
python3 -B experiments/round33_order/freeze.py
python3 -B experiments/round33_order/reproduce.py
```

Toutes les sorties stderr archivées sont vides. Aucune recherche flottante,
aucun arrêt pour temps et aucun autre essai local n'a été dissimulé.
L'ancienne conjecture globale réfutée est conservée dans CO ; les anciennes
archives n'ont pas été modifiées. La revue analytique CI/OV est distincte
du certificat et ne sert pas de prémisse à COX.
