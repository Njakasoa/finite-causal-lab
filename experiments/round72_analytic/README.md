# Lot analytique72 — circuits mixtes et douze exclusions CO

Statut : preuve analytique et vérification exacte, contrelectures favorables ;
GEL scientifique72 favorable. Aucun fichier du lot ne sera ensuite modifié.

circuits_and_domains.md reconstruit les42 cartes mixtes à deux contrastes
indépendants, avec42 contextes normalisés physiques,70 bruts et84 signés.
co_obstructions.md exclut analytiquement50,52,53,74,75,76,77,107,108,163,
172,173 sous le contrat IG/CP/PB, T3, huit catégories positives, hard1000
strict, exactement une paire dure utilisable et sept douces tendues pour le
même dual. Le raccord dual conserve l'éventuelle huitième cellule de ligne
sur a=b ; masses nulles et matrices singulières restent admises.

Le contrôle autonome reconstruit les catégories, les compagnons et les
slacks ; il vérifie les identités, les coefficients Bernstein rationnels
et leurs conversions inverses. Les données SC51/64 sont lues, aucun
exécutable historique ou nouveau modèle72 externe n'est importé.

Depuis la racine du dépôt :

```sh
python3 -B -m experiments.round72_analytic.check
python3 -B -m experiments.round72_analytic.check --output /tmp/round72_analytic_replay.json
```

La sortie stable est verification.json, sans champ de durée. Le second
appel ne modifie pas l'archive. Une alarme540s borne le calcul ; aucun
calcul numérique ou balayage de profils n'est réalisé.

mx72_review.md contient une contrelecture analytique distincte de la
positivité B et de l'équivalence des cinq équations stationnaires racine.
Ce contrôle documentaire ne remplace pas la vérification algébrique root96.

Il reste30 cartes mixtes après ces douze exclusions, dont26 hors H0∪H1.
Aucun théorème général d'alignement, résultat de degré nouveau, certificat
de CP ou formalisation compilée n'est annoncé. Les limites et incidents
sont conservés dans errors.md. Root reste responsable du suivi global.
