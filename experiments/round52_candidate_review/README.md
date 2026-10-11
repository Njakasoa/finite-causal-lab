# Revue indépendante du témoin algébrique52

Résultat : PASS, voir `review.md`. Le cas(m,T,r)=(16,3,10),q≡7mod45 possède
une énergie limite globalement optimale de degré6 ; C=2025E/524288.
La preuve principale est `proofs/degree_six_integer_gap.md`. Cette revue
reconstruit les potentiels physiques, le transport complet et le levage
étiqueté sans importer le modèle du constructeur root.

```sh
python3 -B experiments/round52_candidate_review/check.py --output /tmp/d6-review.json
```

Python standard et Fraction uniquement. Le programme impose une limite de
540s, n'utilise qu'un processus de calcul et rejette six mutations ciblées.
L'option `--output` permet de rejouer sans modifier le rapport gelé.
`--mutation NOM` injecte une altération volontaire et doit échouer.

- `algebra.py` : polynômes rationnels et calcul dans Q[X]/(f).
- `independent.py` : reconstruction depuis les huit catégories physiques.
- `check.py` : racine, irréductibilité, marges, duals, labels, PSD, énergie, CP.
- `verification.json` : contrôles exacts et arbre sur48sommets.
- `review.md` : relecture analytique D6 et portée globale.
- `arithmetic_review.md` : relecture AR52.
- `errors.md` : incident conservé et suspension de PC52.
- `commands.json` : commandes, limites de calcul et paramètres de provenance.
- `manifest.json` : empreintes propres et dépendances de lecture.

Le résultat porte sur la limite IG et son couplage optimal. Il ne construit
pas un noyau optimal à q fini, et ne revendique aucune priorité historique
ni formalisation compilée. Les dépendances IG/CP/PB/FD restent des preuves
analytiques antérieures, l'audit primaire52 étant distinct.
