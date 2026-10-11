# Jalon72 — CO12 et reconstruction complète des cartes mixtes

Preuve analytique : deux contrastes indépendants, douze exclusions uniformes
sous le contrat des sept colonnes douces conjointement tendues. Masses
nulles et matrices singulières admises. Trente cartes mixtes restent ouvertes.

`full_stationarity.py` reconstruit indépendamment l'énergie scalaire et les
quatorze masses ; `check_full_stationarity.py` compare les identités exactes.
Le lot analytique prouve les douze contradictions CO. Le constructeur conserve
les pilotes, les contre-exemples et neuf racines certifiées mais rejetées.
Le reviewer reconstruit catégories, duals, coûts réduits et identités CO.

Après les trois GEL scientifiques favorables :

```sh
python3 -B -m experiments.round72.freeze
python3 -B -m experiments.round72.update_tracking
python3 -B -m experiments.round72.validate
```

La validation exécute réellement le raccord ajouté au lanceur global. Huit
modules recalculent dans des fichiers temporaires, dont un contrôle de neuf
boîtes rationnelles. Les sorties stables, les empreintes et la conservation
des 245 affirmations historiques sont comparées. Alarme globale540s ; modules
séquentiels. Python standard et Fraction ; aucune compilation Lean.

Les fichiers historiques hors six suivis restent identiques à la base71.
Aucune lecture de catalogue extérieur ne remplace ces vérifications exactes.
La demande séparée d'audit openai/math sera conservée dans le lot73.
