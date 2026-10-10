# Journal des commandes et échecs

Base annoncée : `9e152ae`. Aucun commit réalisé. Fichiers modifiables de
ce lot : `experiments/round26_equal/` et
`proofs/equal_fraction_obstruction.md` exclusivement. Les autres fichiers
ont été lus en dépendances gelées.

Commandes lancées depuis la racine avec `/bin/bash`, `login=false`, et
escalade requise par l’environnement. Un seul calcul à la fois, alarme
interne 470 secondes. Tous les calculs mathématiques sont en Fraction.

1. `python experiments/round26_equal/build_cases.py experiments/round26_equal/cases.json`
   échoue immédiatement, code 127 : `/bin/bash: python: command not found`.
   Aucun résultat mathématique n’est perdu ni inféré de cet échec.
2. `python3 experiments/round26_equal/build_cases.py experiments/round26_equal/cases.json`
   calcule les deux classes proposées et les deux autres profils minimaux
   de la première classe : deux faisables, deux infaisables, environ 0,016 s.
3. La même commande après ajout du troisième cas autorisé
   `m10,T15,r1,q8 mod27,f4/5` trouve aussi sa faisabilité ; environ 0,05 s
   pour les cinq profils. Aucune quatrième classe n’est testée.
4. Le constructeur est régénéré après ajout des constantes IG et des
   empreintes des dépendances ; l’archive déterministe finale est vérifiée.
5. `python3 experiments/round26_equal/check_cases.py experiments/round26_equal/cases.json`
   passe : trois primal/dual globaux, deux Farkas, six tenseurs CP,
   huit mutations rejetées. Le dual global est contrôlé sur 28,58,193
   orbites des trois classes, y compris hors de la face de somme nulle.
   Durée observée environ 0,12 s.
6. `python3 experiments/round26_equal/reproduce.py` vérifie les empreintes,
   régénère les mêmes données exactes et relance le checker indépendant.

Résultats négatifs conservés :

- `m9_extreme`, plafonds hauts `(1,3,4)`, séparation de Farkas `-27/5`.
- `m9_other`, plafonds hauts `(2,2,4)`, séparation de Farkas `-12/5`.
- Huit altérations explicites, chacune rejetée dans `verification.json`.

La preuve universelle n’utilise aucun succès expérimental comme prémisse.
Les filtres et recherches arithmétiques des autres agents restent leurs
archives distinctes et ne sont pas exécutés ni modifiés par ce lot.
