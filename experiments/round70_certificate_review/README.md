# Revue exacte indépendante du jalon 70

Avis favorable au certificat positif canonique 114+/115+ sous le contrat de
PL70. Le cas 114− reste ouvert. Le dossier conserve aussi la partition entière
nécessaire, ses cellules non certifiées, les deux négatifs relaxés et le lemme
auxiliaire de monotonie. Aucune formalisation compilée ni nouveauté revendiquée.

Lire audit.md pour l'avis, resultant_argument.md pour l'argument et les limites,
et session.md pour les commandes, contraintes et diagnostics conservés.
manifest.json fige les fichiers locaux et les dépendances après les derniers
verdicts terminaux. Aucun manifeste d'une autre feuille 70 n'a été lu avant gel.

Depuis la racine du dépôt, rejouer séquentiellement sans modifier les sorties
gelées :

```sh
python3 -B -m experiments.round70_certificate_review.check --candidate experiments/round70/certificate.json --output /tmp/round70_positive_review_replay.json
python3 -B -m experiments.round70_certificate_review.integer_check --output /tmp/round70_integer_review_replay.json
python3 -B -m experiments.round70_certificate_review.derivative_check --output /tmp/round70_derivative_review_replay.json
python3 -B -m experiments.round70_certificate_review.pilot_check --output /tmp/round70_pilot_review_replay.json
```

Le check positif reconstruit les sources et les coefficients avant de lire
experiments/round70/verification.json pour comparer les cinq empreintes et
les 19 faces. Chacun des quatre programmes utilise stdlib/Fraction et une
alarme de 540 secondes ; aucun solveur ni transformateur racine n'est importé.

Le résultat positif contient `rows` avec `index`, `sign`, `context`, `number`,
`simplex`, `orientation`, `coefficient_slots`, `positive_coefficients`,
`rational_coefficient_sha256`, `excluded_faces` et `strict_anchor_witnesses`.
Chaque face exclue précise `face` et `physical_zero_coordinates`.
Les résultats entiers ajoutent `branch`. Le résultat de dérivée contient les
30 coefficients tensoriels explicites, leurs minima et deux identités inverses.

Les sorties provisoires sont archivées sous provisional_*. Leurs empreintes
internes décrivent la version antérieure du check ; elles ne sont pas les
sorties canoniques actuelles. Les diagnostics partiels ne sont pas des preuves
d'exclusion générale du cas 114−.
