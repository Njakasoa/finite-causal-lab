# Boucle23 — rationalité et supports minimaux

Départ14e0371, 10 octobre2026. Calculs locaux Python standard, Fraction,
un seul calcul à la fois, chacun borné par590secondes. Aucune nouvelle grille
ni relance Frank-Wolfe ; les poids et potentiels archivés ne servent qu'à
choisir des supports ou branches, puis une égalité primale/duale exacte
certifie chaque fermeture.

La preuve `proofs/algebraic_profile_obstruction.md` donne une condition
nécessaire à l'irrationalité : chaque support minimal optimal du polytope
complet doit avoir un noyau non engendré par les parallélogrammes qui
respectent les incidences de couche. Un renforcement accepte un arbre de
factorisations rationnelles après restrictions successives.

Les30cas `proper_extended` round22 se ferment tous rationnellement. Sur
251profils optimisés distincts round21 :151fermetures directes,81avec
changement de base/support, puis1cas au bord fermé, soit233fermés et18ouverts.
Les100faces des échecs directs ont toutes une base de parallélogrammes,
vérifiée indépendamment ; l'intérieur relatif de la face reste décisif.

Pour m8,T3,r3,q≡1mod45, la face Vmin possède15orbites et dimension5.
Son noyau est engendré par cinq parallélogrammes, mais tous les optimums
annulent l'orbite18, par un écart dual strict6006600/221249489. La sous-face
à14orbites/dimension4 se ferme àE=213083/95243. Le profil a norme minimale
268/45, CP est vérifié àq0=91. C'est une valeur optimale enB àprofil fixé,
aucun coefficient global sur les autres profils n'est annoncé.

Trois supports suggérés pour m8,T5,r3,q5/44 sont faisables mais non certifiés
optimaux. Deux ont dimension8/rang de parallélogrammes7. Le troisième a
dimension2/rang1, mais son circuit de rang4 se factorise sur chacune des
branches du parallélogramme : arbre exact à7nœuds/4feuilles. Ce support ne
peut porter un optimum irrationnel dans son intérieur relatif. Aucun profil
à optimum irrationnel n'est établi.

Vérification indépendante :263certificats (avec recoupements),100bases,
un arbre à4feuilles ;8corruptions de certificats et3corruptions de structure
rejetées. Les vérificateurs n'importent ni constructeur ni optimiseur.
Trois archives JSON volumineuses sont conservées en gzip déterministe
(mtime=0) ; leur contenu décompressé reste identique octet par octet.

Depuis la racine du dépôt, reproduction complète en un processus :

```sh
python3 -B experiments/round23_algebraic/reproduce.py
```

Elle vérifie les empreintes du manifeste, régénère aux octets identiques
les30fermetures, les151fermetures directes/100échecs, les81fermetures de
supports/19échecs, le cas frontière et l'arbre récursif ; elle contrôle
les autres archives par empreinte puis relance les vérificateurs indépendants.
Le stdout est un JSON unique, sans sortie de progression. La limite totale
est590secondes. Le manifeste couvre également les dépendances Python et
les archives sources préexistantes, dont aucune n'est modifiée.

Commandes de découverte et de contrôle conservées :

```sh
python3 -B experiments/round22_minimal/close_circuits.py experiments/round22_minimal/proper_extended.jsonl experiments/round23_algebraic/closures30.json --limit 30
python3 -B experiments/round23_algebraic/inspect_archives.py experiments/round23_algebraic/old_faces.json --max-dimension 5 --limit 200
python3 -B experiments/round23_algebraic/inspect_archives.py experiments/round23_algebraic/all_old_faces.json --max-dimension 40 --limit 1000
python3 -B experiments/round23_algebraic/analyze_failures.py experiments/round23_algebraic/all_old_faces.json experiments/round23_algebraic/all_failure_analysis.json
python3 -B experiments/round23_algebraic/close_supports.py experiments/round23_algebraic/all_old_faces.json experiments/round23_algebraic/support_closures.json
python3 -B experiments/round23_algebraic/analyze_boundary_case.py
python3 -B experiments/round23_algebraic/support_obstructions.py
python3 -B experiments/round23_algebraic/recursive_factor_tree.py
python3 -B experiments/round23_algebraic/verify_all.py
python3 -B experiments/round23_algebraic/verify_structure.py
```

Les fichiers de sortie déjà présents sont protégés contre l'écrasement par
les générateurs principaux. Les lecteurs acceptent automatiquement les
archives `.json.gz`. Les journaux conservent les temps et les échecs ;
`FAILURES.md` documente les corrections de schéma et de vérificateur.
Les résultats ne constituent ni une preuve de rationalité générale, ni
une preuve du principe universel de face minimale, ni une nouveauté auditée.
