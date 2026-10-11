# LC50 — collision1000 basse complète

Basefbb9428 ; lots≤49 préservés. Python standard/Fraction, un calcul à
la fois, plafond530s. Le support doux contient les cubes100,110,101 et
les quatre lignes10,20,01,11 ; κ reste libre jusqu'à la projection sur
u=z,w=x. Les deux signes et les masses nulles sont inclus.

La preuve est [LC50](../../proofs/low_collision_obstruction.md).
La faisabilité douce donne3≤4ρ+αS≤4. Les domaines fermés ont35+2
simplexes ; leur couverture indépendante vérifie154 faces. La
stationnarité imposeC=0 etQ≥0 sans diviser parA, même siA=B=0.
La combinaisonJ=3qλC−2B(1−λ)²Q est strictement positive sur le
domaine physique avecλ∈(1/3,1), donc exclut la selle.

Le constructeur racine reconstruit les comptes45 ; pair_model.py
reconstruit indépendamment les différences de paires40. check.py
recalcule164835 coefficients par Pascal direct et contrôle l'inverse,
1147 faces paramétriques et37 évaluations rationnelles. PASS :132683
positifs,32152 nuls,44 identités polynomiales,32 marginales,27 mutations.

Fichiers principaux : domain.py/domains.json ; pair_model.py ;
check_reduction.py/reduction_verification.json ; certificate.json ;
check.py/verification.json ; asymptotic_probe.py/.json ; manifest.json.
build.py empaquette les37 records racine gelés, puis check.py les
reconstruit sans importer le constructeur.

```sh
python3 -B experiments/round50_collision/check_reduction.py --output /tmp/lc50_reduction.json
python3 -B experiments/round50_collision/check.py --output /tmp/lc50_verification.json
python3 -B experiments/round50_collision/check.py --baseline
```

Le diagnostic asymptotique conserve un échec exact deC/T pur avec
des masses positives mais une violation deST. Il ne fournit aucun
contre-exemple physique. Le raccord global des motifs et la rationalité
générale ne font pas partie de ce certificat.
