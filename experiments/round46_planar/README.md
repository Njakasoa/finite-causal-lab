# Tour 46 — région ST du support médian

MS46 est une obstruction régionale exacte par la borne θ≤2αS :
17 simplexes bas/s− et 11 haut/s+, dans p10/A<B. Le quadrilatère ST est
défini avant le calcul ; ses trois bords rationnels permettent une preuve
par affinité en λ. Aucune phase entière supplémentaire n'est fermée :
le catalogue reste à 36 cas signés ouverts.

La preuve est `proofs/middle_stationarity_region.md`. Le certificat
`region_certificate.json` comporte 81 060 coefficients : 51 010 positifs et
30 050 nuls. Le checker indépendant donne PASS en 5, 664 s, 14 identités de
bord, 7 812 tests de faces, 168 extrémités strictes et 20 mutations rejetées.
Le constructeur utilise les comptes de catégories 45 ; le checker emploie
les différences de paires 40, des numérateurs explicites et une conversion
combinatoire directe inversée vers les puissances.

Commandes exécutées, depuis la racine du dépôt :

```sh
python3 experiments/round46_planar/probe_boundaries.py --target theta
python3 experiments/round46_planar/build_certificate.py
python3 experiments/round46_planar/check_certificate.py
python3 experiments/round46_planar/audit_claude.py
```

`build_certificate.py` accepte `--output`. `check_certificate.py` accepte
`--certificate` et `--output` ; `audit_claude.py` accepte `--output`.
Ils restent bornés par des alarmes 540 s ou 520 s. La reproduction agrégée
est `experiments/round46/reproduce.py`, gérée par root : quatre vrais
contrôles indépendants écrivent leurs rapports dans un dossier temporaire.
Aucun second lanceur local ou replay redondant n'est ajouté.

`boundary_theta.json` conserve les échecs de représentation sur les autres
cartes. Un coefficient négatif ne donne aucune selle. `claude_review.md`
et `claude_t0_audit.json` sont séparés de MS46 : 328 identités exactes,
sans exécuter les recherches T1 à T4 proposées. La première version
flottante rejetée de cet audit est conservée dans `failures/`.

`reverse_review.md` consigne la contrelecture favorable de MR46, le
certificat root distinct du simplex 0 bas/s+. MS46 et MR46 couvrent
ensemble 29 des 50 simplexes qui n'étaient pas fermés par MP45 ; 21 restent
sans certificat régional. Ce compte de cartes n'est pas un compte de
phases ni de profils IG réalisables. Rationalité centrale générale,
nouveauté historique et formalisation compilée restent non établies.
