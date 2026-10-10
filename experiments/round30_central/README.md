# Lot central30 — gel local

Deux classes seulement : (m,T,r,q)=(7,3,3,5) et(11,3,4,26).
Les archives21/23/25/27/29 ont été consultées avant la sélection ; leurs
cas canoniques n'étaient pas déjà fermés. Aucun troisième cas lancé.

Acquis exacts :24circuits centraux(16factorisés,8irréductibles), deux minima
globaux PB d'énergies88/49 et320/121,56inégalités duales et1176cellules
étiquetées. Une arête à7orbites sur les vraies marges m7 est irréductible
et active dans la face de transport au potentiel global. Un autre potentiel
sur les mêmes marges expose strictement cette arête sur une transition
courbe centrale, avec14projections distinctes. Cela n'est pas une valeur
globale irrationnelle. La preuve précise les conditions de localisation
et de monotonie ; elle réduit les variations actives à une seule quadrique.

Le checker indépendant rejette14mutations, y compris les populations
canoniques et les contrastes archivés. Il n'importe aucun code du dépôt.
Les deux potentiels uniques sont scalaires ; aucune monotonie générale
entre groupes n'est inférée de ces contrôles.

Reproduction depuis la racine, un processus à la fois :

```sh
python3 -B experiments/round30_central/reproduce.py
```

Le script vérifie les empreintes, régénère aux octets identiques certificate.json
et verification.json et contrôle les14mutations. Il ne relance pas les deux
découvertes flottantes. Chaque sous-calcul possède une alarme460s ; le lot
de reproduction possède une alarme470s. Aucun solveur général de degré6,
ellipsoïde, KP, QE ni reconstruction algébrique n'est implémenté ici.

Fichiers :build.py constructeur rationnel ;check.py indépendant ;structure.py
analyse générique ;explore.py découvertes explicitement marquées ;freeze.py
manifeste ;reproduce.py reproduction séquentielle ;runs.md commandes/échecs.
La preuve est proofs/central_marking_rationality.md. Les textes préexistants
et les fichiers root ne sont pas modifiés par ce lot. Aucun commit/push.
