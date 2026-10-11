# Jalon70 — exclusion uniforme114+/115+

La preuve canonique est proofs/pure_line_positive_resultant_obstruction.md.
Le certificat final ne contient que les cinq cellules114+/115+ strictes.
Les diagnostics114− restent explicitement partiels. Aucun nouveau résultat
de priorité, de formalisation compilée ou de percée majeure n'est annoncé.

Découvertes exactes bornées, stdlib/Fraction, un processus chacune et
alarm540s ; toutes terminées :

```bash
python3 -B -m experiments.round70.resultant_probe --max-cells 1 --output experiments/round70/pilot_first_cells.json
python3 -B -m experiments.round70.resultant_probe --max-cells 1000 --output experiments/round70/cover_all_cells.json
python3 -B -m experiments.round70.refine_resultant --max-depth 4 --output experiments/round70/refine_depth4.json
python3 -B -m experiments.round70.integer_probe --output experiments/round70/integer_partition_pilot.json
python3 -B -m experiments.round70.refine_integer --max-depth 8 --output experiments/round70/integer_refine_depth8.json
python3 -B -m experiments.round70.curate
```

Le premier pilote a mal nommé coefficient_slots : il y compte les
coefficients retenus non nuls, pas toutes les positions de la base.
Il est conservé sans correction. Les sorties suivantes distinguent
coefficient_slots=5005 et retained_coefficients. Le pilote36cellules
contient17coefficients négatifs, seulement sur114−0,3,4. Ces coefficients
ne sont pas eux-mêmes des valeurs négatives du polynôme.

La subdivision4 teste29nœuds, ferme9feuilles et en laisse7ouvertes.
La partition entière25cellules en ferme22. Sa subdivision8 teste389nœuds,
ferme116feuilles et en laisse80ouvertes. Aucune couverture complète114−
n'est déduite. Des points rationnels effectivement négatifs sont ensuite
vérifiés ; ils sont non entiers, surU=0, et ne sont pas des points-selles.

Deux échecs de préparation sont conservés : division de Poly par un
entier non prise en charge, puis assertion de marges strictes alors que
les masses nulles sont admises. Une lecture exploratoire du fichier de
subdivision pendant son écriture a aussi rencontré un nœud sans statut ;
ce résultat intermédiaire n'est utilisé dans aucune preuve. Les sorties
scientifiques finales sont terminales avant gel.

Contrôles racine sans recherche :

```bash
python3 -B -m experiments.round70.check --output /tmp/round70_check.json
python3 -B -m experiments.round70.check_negative_points --output /tmp/round70_negative.json
```

Les trois lots indépendants sont round70_analytic, round70_construct et
round70_certificate_review. Leurs manifestes ne sont lus qu'après leurs
messages GEL favorables explicites. Le raccord global rejoue les nouveaux
contrôles dans un dossier temporaire et préserve tous les fichiers≤69
hors les six fichiers de suivi autorisés. Les415tests inchangés ne sont
pas relancés. Aucun push ni publication.

Claude Opus5.5High est configuré avec timeout3600s. Le prompt68 précis
reste inchangé dans l'attente de l'accord déjà demandé après rejet du
contrôle automatique. Aucun envoi supplémentaire ni appel Claude70.
