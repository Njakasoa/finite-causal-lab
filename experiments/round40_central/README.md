# Tour40 — événements de ligne centraux

Base39 `a5f0afc`, travaux≤39 préservés. Propriété Sol6.1Max : ce dossier
et `proofs/central_line_events.md`. Pythonstandard/Fraction uniquement,
un calcul actif à la fois, alarme570secondes par construction ou contrôle.

Résultat ciblé CL40.3 : motifdur1000/P10, huit catégories entières
positives, c,h>0, x=w>max(z,u)>0, et couplage doux contenu dans le support
de référence p10/A>B. Le support fermé couvre les phases7,8,9 de TP39.
Si u≤z, la partition stationnaire impose λ>1/3 ; la dérivée critique
est strictement positive sur(1/3,1/2) et le gap NU−NX strictement positif
sur[1/2,1). Les faces nulles sont toutes sur une taille inverse nulle
ou un ratio extrême exclu. D=0 est traité par l'adjugée, sans inversion.
Le complément TP39 porte sur p01 du motif1110. Une collision active
avec deux paires douces de masse positive reste hors de ce support.
Les quatre vérifications indépendantes sont PASS, avec48mutations rejetées.
Le baseline ajoute3mutations d'inventaire, soit51pour ce lot central.

Le modèle40 construit M par différences de paires. Le checker utilise
la matrice extérieure gelée39 ; tous les tableaux Bernstein sont régénérés
et inversés exactement. Les certificats enregistrent les empreintes des
coefficients entiers, leurs normalisations et les faces nulles ; aucune
table n'est remplacée par un échantillon. L'audit root indépendant couvre
les quatre domaines et leurs36simplexes, puis contrôle directement les
47520coefficients du gap. CL40.1–2 donnent aussi une reconstruction
linéaire générique des huit masses dures et la formule enveloppe critique.

Commandes séparées, une seule à la fois :

```sh
python3 experiments/round40_central/build.py --s -1 --triangle low
python3 experiments/round40_central/build.py --s -1 --triangle high
python3 experiments/round40_central/build.py --s 1 --triangle low
python3 experiments/round40_central/build.py --s 1 --triangle high
python3 experiments/round40_central/check.py --s -1 --triangle low
python3 experiments/round40_central/check.py --s -1 --triangle high
python3 experiments/round40_central/check.py --s 1 --triangle low
python3 experiments/round40_central/check.py --s 1 --triangle high
python3 experiments/round40_central/freeze.py
python3 experiments/round40_central/reproduce.py --baseline --report /tmp/round40-central-baseline.json
python3 experiments/round40_central/reproduce.py --s -1 --triangle low --report /tmp/round40-central-minus-low.json
python3 experiments/round40_central/reproduce.py --s -1 --triangle high --report /tmp/round40-central-minus-high.json
python3 experiments/round40_central/reproduce.py --s 1 --triangle low --report /tmp/round40-central-plus-low.json
python3 experiments/round40_central/reproduce.py --s 1 --triangle high --report /tmp/round40-central-plus-high.json
```

Les deux premiers essais conservés — coupureλ≥1/3 seule et correcteurs
de masses constants sur[1/3,1] — n'avaient pas de certificat. Ils ne sont
ni des racines critiques ni des contre-exemples. Voir `notes.md` et les
rapports `lambda_cut_*`, `mass_*`. L'ordre u>z et les autres événements
restent ouverts ici. Aucune rationalité centrale générale, selle IG
irrationnelle, nouveauté historique ou formalisation compilée annoncée.
