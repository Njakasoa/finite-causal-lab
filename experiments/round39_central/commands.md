# Commandes et limites du lot39 central

Toutes les commandes partent de la racine du dépôt, emploient Python
standard et n'écrivent que ce lot. Chaque expérience possède une alarme
de 570 secondes. Les quatre domaines se reproduisent séparément ; une
reproduction agrégée peut durer plus de dix minutes.

La classification et le diagnostic fini se régénèrent avec :

```sh
python3 -B experiments/round39_central/phase_tables.py --output /tmp/round39_phases.json
python3 -B experiments/round39_central/analyze_profiles.py --output /tmp/round39_profiles.json
python3 -B experiments/round39_central/gap_falsification.py --output /tmp/round39_gap_falsification.json
python3 -B experiments/round39_central/check_model_identities.py --report /tmp/round39_model_identities.json
```

Les dix profils sont des profils entiers formels ; ces commandes ne
certifient pas leur réalisation CP ni une exclusion universelle par
recherche finie.

Les quatre constructions universelles sont des expériences séparées :

```sh
python3 -B experiments/round39_central/build_piA_domain.py --s -1 --triangle low --output /tmp/piA_domain_s-1_low.json
python3 -B experiments/round39_central/build_piA_domain.py --s -1 --triangle high --output /tmp/piA_domain_s-1_high.json
python3 -B experiments/round39_central/build_piA_domain.py --s 1 --triangle low --output /tmp/piA_domain_s1_low.json
python3 -B experiments/round39_central/build_piA_domain.py --s 1 --triangle high --output /tmp/piA_domain_s1_high.json
```

Le constructeur choisit κ et archive les domaines, les empreintes des
coefficients rationnels, les nombres de signes et les sommets stricts.
Les fichiers `*_timing.json` ne servent qu'aux mesures de durée. Une
construction dans `/tmp` doit coïncider exactement avec le certificat
compact local ; le fichier de durée peut varier.

Après gel du manifeste, les commandes suivantes vérifient chaque
coefficient depuis le modèle indépendant, son identité inverse, la
couverture archivée et onze mutations par domaine. Leur stdout contient
uniquement un objet JSON ; leurs rapports restent hors de l'inventaire.

```sh
python3 -B experiments/round39_central/reproduce.py --baseline --report /tmp/round39_central_baseline.json
python3 -B experiments/round39_central/reproduce.py --s -1 --triangle low --report /tmp/round39_piA_s-1_low.json
python3 -B experiments/round39_central/reproduce.py --s -1 --triangle high --report /tmp/round39_piA_s-1_high.json
python3 -B experiments/round39_central/reproduce.py --s 1 --triangle low --report /tmp/round39_piA_s1_low.json
python3 -B experiments/round39_central/reproduce.py --s 1 --triangle high --report /tmp/round39_piA_s1_high.json
```

Les archives de tentatives conservées sont :

- `piA_attempt_s-1_low_0.json` :315 coefficients Bernstein négatifs pour
  Pcrit seul sur la carte0 ; aucun signe universel conclu.
- `piA_attempt_s1_high_0.json` :53 coefficients négatifs pour Pcrit seul
  sur la carte0 ; aucun point-selle conclu.
- `piA_attempt_s-1_high_0.json` et`piA_attempt_s1_low_0.json` : premières
  cartes directement nonnégatives, avant le certificat complet.
- `piA_combination_failure.json` : une tentative avait conservé le degré
  λ=6 malgré le multiplicateur de degré8 ; l'identité inverse a rejeté
  cette troncature. Un échec de sérialisation du résumé a également été
  conservé. Aucun de ces échecs n'est accepté comme certificat.
- `gap_falsification.json` : contre-exemple exact à l'obstruction
  auxiliaire NU−NX≥0 ; son Pcrit est strictement positif, donc ce point
  n'est pas stationnaire et ne donne pas un optimum IG.

Les fichiers gzip contiennent les coefficients complets des premières
cartes. Les certificats finaux utilisent des empreintes compactes et
regénèrent intégralement les coefficients lors du contrôle ; aucune
grille ou valeur flottante ne remplace ce contrôle.

Le gel local, après les cinq rapports PASS, est créé avec
`python3 -B experiments/round39_central/create_manifest.py`.
L'inventaire couvre ce dossier et sa preuve dédiée, sans modifier les
archives≤38 ni les fichiers de root.
