# Complément borné : deux arbres rationnels complets

10 octobre2026. Lot séparé du lot gelé round23_algebraic et de la preuve AO,
qui ne sont pas modifiés. Python standard/Fraction, un calcul à la fois,
limite480secondes ; aucun solveur flottant ni hypothèse d'optimalité.

Les deux supports faisables m8,T5,r3,q5/44 ont dimension8 et une base de
parallélogrammes de rang7. Ajouter une huitième direction quelconque du
noyau de l'incidence A par couche, puis factoriser les restrictions des
quadratiques aux branches rationnelles, donne :

| q | Nœuds | Feuilles rationnelles | Branches irréductibles | Budget dépassé |
|---|---:|---:|---:|---:|
|5|45|23|0|0|
|44|57|29|0|0|

Le premier calcul, construction et vérification indépendante intégrée,
termine en2,679secondes. Les ordres des directions et des branches sont
explicites dans le certificat. Chaque feuille est un sous-espace rationnel
sur lequel les huit quadratiques sont identiquement nulles. L'arbre couvre
leur lieu commun de zéros dans le tangent initial.

Par le renforcement récursif d'AO.2, aucun de ces deux supports ne peut être
la face minimale d'un optimiseur à énergie irrationnelle. Cela suppose que
l'optimiseur ait tous les poids du support strictement positifs. Les
optimums éventuels sur des sous-faces ne sont pas couverts par cette seule
observation : leurs conditions de stationnarité doivent être recalculées.
Aucune optimalité de ces supports ni nouvelle valeur d'énergie n'est établie.
Le bilan233/251profils fermés,18ouverts du lot principal est inchangé.

`factor_trees.json` conserve instances, références positives et faisables,
base entière des parallélogrammes, huitième direction, tous les noyaux,
les facteurs projetés et leurs relèvements. `verify.py` n'importe aucun
constructeur, factoriseur ni solveur : il reconstruit les incidences par
couche, contrôle rangs, faisabilité, identités quadratiques et inclusion des
branches ; les feuilles doivent annuler toutes les quadratiques. Trois
corruptions (facteur, fausse feuille, incidence de couche) sont rejetées.

Commande de découverte, sortie déjà protégée contre l'écrasement :

```sh
python3 -B experiments/round23_followup/factor_trees.py experiments/round23_followup/factor_trees.json
```

Reproduction séquentielle, sortie JSON unique :

```sh
python3 -B experiments/round23_followup/reproduce.py
```

La reproduction compare les octets du nouveau certificat, relance le
vérificateur et les corruptions, contrôle son manifeste et toutes les
52empreintes du lot gelé. `run.json` et `reproduced.json` conservent les
résultats. Aucune affirmation de nouveauté ou de rationalité universelle.
