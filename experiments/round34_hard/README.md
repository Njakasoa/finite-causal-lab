# Boucle34 — marges des faces dures

Base45cce7c. Répertoire réservé Sol6.1Max ; preuve associée :
`proofs/hard_face_margin_constraints.md` (HM).

Ce lot ne contient aucune nouvelle classe IG ni recherche numérique.
Il vérifie la géométrie universelle des deux tétraèdres durs de couche1
à trois tours, les marges canoniques et neuf motifs de lignes exposées.
La stationnarité énergétique n'est pas affirmée.

Reproduction séquentielle, depuis la racine du dépôt :

```sh
python3 -B experiments/round34_hard/reproduce.py
```

La commande vérifie le manifeste, reconstruit le certificat dans un
répertoire temporaire, exécute le checker indépendant, puis compare
les deux sorties exactes octet par octet. Elle imprime un objet JSON PASS.
Chaque enfant est limité à580secondes ; le processus de reproduction à590.
Un seul enfant effectue un calcul à la fois. Python standard uniquement.

Commandes élémentaires utilisées :

```sh
python3 -B experiments/round34_hard/build.py experiments/round34_hard/certificate.json
python3 -B experiments/round34_hard/check.py experiments/round34_hard/certificate.json experiments/round34_hard/verification.json
```

`build.py` construit les données. `check.py` n'importe aucun fichier du
dépôt : il reconstruit les facettes et intersections, dérive la liste
des motifs à partir des cinq états minimisants possibles, calcule les
coûts depuis les potentiels bruts et rejette20mutations.
`freeze.py` est seulement l'outil utilisé pour écrire le manifeste final.

`RESULTS.md` donne la portée des résultats ; `errors.md` conserve la
correction de formulation signalée par root ; `runs.json` et les journaux
conservent commandes et durées. `review_aw_it.md` archive la revue demandée
de deux preuves root sans en faire des entrées du calcul HM.
