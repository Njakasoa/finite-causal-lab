# Commandes et essais — lot29

Base annoncée202e357. Deux classes motivées uniquement : m9T3r4q6, premier
petit contrôle sans symétrie de types avec huit catégories présentes ;
m14T3r5q93, huit catégories mais deux petits taux de marquage. Pas de scan
de noyaux, de nouveaux profils ou de troisième classe.

Commandes exécutées séquentiellement dans le dépôt :

```bash
python3 -B experiments/round29_canonical/explore.py experiments/round29_canonical/exploration.json
python3 -B experiments/round29_canonical/explore.py experiments/round29_canonical/exploration_rare.json 14 3 5 93
python3 -B experiments/round29_canonical/structure.py experiments/round29_canonical/structure.json
python3 -B experiments/round29_canonical/recover.py experiments/round29_canonical/recovered.json
python3 -B experiments/round29_canonical/build.py experiments/round29_canonical/certificate.json
python3 -B experiments/round29_canonical/check.py experiments/round29_canonical/certificate.json experiments/round29_canonical/verification.json
python3 -B experiments/round29_canonical/freeze.py
python3 -B experiments/round29_canonical/reproduce.py
```

Les deux découvertes FW à160itérations ont duré3,662s et3,600s. Les intervalles
rationnels de leurs archives encadraient respectivement56/27 et55473/20123.
La récupération exacte du second cas a duré0,027s. Les calculs de noyaux sont
des éliminations rationnelles sur les configurations universelles14colonnes,
sans nouvelle instance. La face centrale est conservée dans `structure.json`
mais aucun théorème général n'y est annoncé.

Échec préservé : lors de l'ajout de la projection U∩z⊥ à l'arête exposée,
le vieux solveur `round19/analyze_obstruction.solve` a reçu une matrice entière.
Sa division de pivot utilisait alors float. Les duaux initiaux avaient des
valeurs dyadiques exactement représentables ; la projection a révélé la
conversion par un échec d'égalité rationnelle. Le certificat intermédiaire
et le traceback sont `failed_projection.json` et `failed_projection_check.log`.
Correction : convertir TOUTE cette matrice en Fraction avant l'élimination.
Le constructeur et le checker finaux rejettent en plus tout float dans le
certificat exact. Cet échec n'est pas ignoré : reproduce.py vérifie le rejet
persistant de l'archive intermédiaire.

Les calculs déterministes finaux génèrent les deux primaux, les duaux globaux,
l'arête projetée, ses écarts stricts et les quatre factorisations extrêmes.
Aucun solveur flottant n'intervient dans ces étapes. Tous les processus
nouveaux sont restés très en dessous du plafond460s. Le manifeste conserve
les empreintes des essais, des sources et des dépendances gelées.
