# Revue indépendante du jalon 71

Avis favorable aux deux composants canoniques : réduction entière par 26
cellules puis fermeture des branches A=1,k=2/3 par trois séparateurs.
Sous le contrat de PL71, toute 114− est ainsi exclue. Avec PL66–PL70,
les neuf cartes pures ligne sont exclues. Les autres cartes et H0∪H1
restent ouverts ; aucune nouveauté historique ni formalisation compilée.

Lire audit.md pour l'avis et les résultats, identities.md pour les arguments
et frontières, session.md pour les commandes, échecs et dépendances.
manifest.json fige uniquement ce dossier et les sources scientifiques lues.
Les six suivis racines mutables sont exclus des dépendances gelées.

Depuis la racine du dépôt, rejouer séquentiellement sans modifier les sorties
gelées :

```sh
python3 -B -m experiments.round71_review.check --root-verification experiments/round71/verification.json --output /tmp/round71_integer_review_replay.json
python3 -B -m experiments.round71_review.separator_check --output /tmp/round71_separator_review_replay.json
python3 -B -m experiments.round71_review.probe --output /tmp/round71_combination_review_replay.json
```

check reconstruit le modèle catégoriel, le résultant, le quotient, les
branches, les couvertures géométriques, les coefficients et les faces,
puis compare les 26 empreintes au résultat racine. separator_check reconstruit
ses polynômes avant de lire les données constructrices ; il compare directement
les six listes denses, leurs SHA, minima, domaines et normalisations au
certificat canonique experiments/round71_construct/certificate.json.

Chacun des programmes écrit uniquement son argument --output. Avec -B,
aucun cache ni archive gelée n'est réécrit. Un calcul à la fois, Python
standard/Fraction et signal.alarm(540) dans chaque expérience.

algebra.py est la copie exacte du modèle catégoriel indépendant69, et n'importe
que le conteneur Poly historique. Les conversions tensorielles des trois
boîtes sont locales dans tools.py ; les 26 cellules utilisent les convertisseurs
indépendants 69/70 et la géométrie indépendante64. Aucun modèle, transformateur,
Bernstein, résultant ou LP racine 71 n'est importé, même transitivement.

Les fichiers initial_* et candidate_* préservent les versions et résultats
intermédiaires, dont le défaut local de schéma du comparateur. Ils ne sont pas
les sorties canoniques actuelles. Les premiers essais de combinaisons gardent
des coefficients négatifs ; ce diagnostic ne vaut pas impossibilité.
