# PL71 — fermeture des neuf cartes pures ligne sous contrat

La dernière carte 114− est exclue uniformément sous IG/CP/PB, T=3,
huit populations entières positives, hard1000 strict, exactement une paire
dure utilisable et les sept colonnes douces tendues pour le même dual.
Les masses nulles et matrices singulières restent admises.

La preuve est dans `proofs/pure_line_last_card_obstruction.md`, après
`proofs/pure_line_integer_profile_reduction.md`. Elle combine 26 cellules
entières et trois boîtes munies de séparateurs stricts. Avec PL66–PL70,
les neuf étiquettes pures ligne sont exclues. H0∪H1 reste ouvert.

Les 26 cellules comptent 130 130 positions Bernstein, 67 680 positives,
126 faces exclues par p/q/h/c nuls. Le contrôle indépendant reconstruit
couverture, inverse de base et 680 ancrages physiques. Les trois boîtes
ont 2 340 coefficients stricts pour A1 et les séparateurs ; les listes
rationnelles sont comparées directement au canonique du constructeur.

Les feuilles analytic, construct et review sont gelées seulement après
leurs messages explicites favorables. Le manifeste racine conserve aussi
les 3 345 fichiers historiques hors six fichiers de suivi. Les sorties
de rejeu vont dans des fichiers temporaires ; les archives restent gelées.

Commandes, depuis la racine du dépôt :

```sh
python3 -B -m experiments.round71.check --output /tmp/round71-check.json
python3 -B -m experiments.round71.check_normal_model --output /tmp/round71-normal.json
python3 -B -m experiments.round71.reproduce
python3 -B -m experiments.round71.validate
```

Le troisième appel rejoue les huit modules exacts et compare leurs sorties
aux archives, sauf le seul temps d'exécution. Le quatrième exécute la vraie
affectation round_seventy_one du lanceur global, puis enregistre
`reproduction.json` et `reports/round71_validation.json`.

L'outil NR71 est auxiliaire : 46 identités exactes de reconstruction,
30 coefficients NR70 revérifiés. Les deux profils CP70 à Q<0 sont conservés.
L'élévation de degré infructueuse, les séparateurs exploratoires échoués,
l'erreur initiale d'axe dans l'audit normal et l'erreur initiale de schéma
du comparateur indépendant sont archivées. Le box_probe analytique n'a
jamais été exécuté ; il ne porte aucune conclusion expérimentale.

Python standard et rationnels exacts ; aucune formalisation compilée.
La limite de chaque expérience reste inférieure à dix minutes. Les 415
tests historiques inchangés, exécutés au jalon45, ne sont pas relancés.
Aucun nouvel audit primaire de priorité : nouveauté historique et percée
majeure externe non établies. Les 42 cartes mixtes, 158 sans circuit,
populations absentes et autres régimes restent distincts.

Trois revues Sol 6.1 Max favorables. Claude Opus 5.5 High est prévu avec
timeout de 3 600 s ; l'accord précis déjà demandé pour le seul prompt68
reste en attente après rejet automatique. Aucun nouvel appel Claude.
L'objectif majeur reste actif ; aucun push ou publication.
