# Obstruction p01 — tour41

`proofs/central_p01_events.md` donne CL41.1 : le support dur1000/P10,
le support doux contenu dans p01/A>B et `x=w>max(z,u)>0`, sous les huit
populations entières positives et c,h>0, ne permettent aucune selle
globale avec `u≤z`. Le complément1110/p10 est inclus. Masses nulles et
rang singulier sont couverts ; la collision active complète ne l'est pas.

L'obstruction est `H=NU−lambda NX>0` sur toute la couverture ST
`lambda∈[1/3,1)`. L'adjugée donne sans division
`D(u−lambda x)=3(p+q)H`, alors que K PSD impose D≥0.

Les quatre domaines nécessaires gelés39 comportent112simplexes. Les
184800coefficients Bernstein de degré7×4 sont tous positifs ou nuls.
Toutes les faces nulles maximales sont hors des tailles/ratios admissibles.
Le constructeur utilise les différences de paires40 ; le contrôleur
reconstruit indépendamment le modèle par produits extérieurs39.

Commandes, chacune bornée à moins de550secondes :

```sh
python3 experiments/round41_central/build.py --all
python3 experiments/round41_central/check_contract.py
python3 experiments/round41_central/check.py --all
python3 experiments/round41_central/freeze.py
python3 experiments/round41_central/reproduce.py --all --report /tmp/round41-central-replay.json
```

`--s ±1 --triangle low|high` permet de sélectionner un domaine dans les
constructeur, contrôleur et reproducteur. `--baseline` rejoue seulement
le contrat de marges/supports et les mutations du manifeste. Le replay
standard contrôle les quatre domaines en une commande, sans modifier
les certificats ni rapports gelés. stdout est un unique objet JSON.

Le constructeur prend13.07s et le contrôleur12.59s pour les quatre
domaines sur l'exécution initiale ;68mutations de certificat sont rejetées.
Le reproducteur ajoute trois mutations de manifeste. Les audits parent
de géométrie et de conversion directe des coefficients sont séparés.

`inspect_model.py` et `interval_attempt.py` préservent les essais antérieurs.
Le gap plus grossier NU−NX sur `[2/3,1]` échoue sur29des112cartes ; cet
échec n'est ni une selle ni un contre-exemple. Le changement vers le gap
d'ordre est une contrainte structurelle propre à la branche.

Aucune rationalité globale ni nouveauté externe n'est affirmée. Les
sources, paramètres, commandes, rapports et dépendances historiques
sont inventoriés avec empreintes SHA256 par `manifest.json`.
