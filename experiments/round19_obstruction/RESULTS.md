# Round19 : tentative d’obstruction m=3,T=5

La cible m=3,T=5,r=1 est un contrôle positif : AC est atteinte dans tous
les résidus de (q−3) modulo 5 au profil de norme minimale. La preuve locale
est `../../proofs/attainment_obstruction_notes.md`. Elle donne les orbites,
la réduction complète des contraintes, les graines, H de période 5 et la
récupération régularisée via IG. Aucune nouveauté ni percée majeure établie ;
aucun audit primaire effectué dans ce lot, aucune formalisation compilée.

Le certificat contient 4 tenseurs rationnels limites, 358 cellules dominantes,
60 coordonnées d’équation propre, 5 graines entières (67 cellules) et H (15
cellules). Les normes minimales sont 16/5 pour t=1,4 et 14/5 pour t=2,3.
L’identité propre est L_B delta=(24/5)delta ; les énergies sont 25/5184 et
175/41472 respectivement. t=0 atteint GH dans le régime stabilisé. Ces
constantes portent sur q³(M_q−lambda_q), avec m,T,r fixés ; elles ne donnent
pas les optima exacts à q fini.

Une tentative négative est conservée dans `certificate.json` : d=1/5,h=4/5
dans la famille de t=1 conserve les degrés et la variance 16/25, mais son
résidu propre au sommet haut A vaut −1/5. Elle démontre la nécessité de
contrôler l’équation vectorielle complète ; elle ne prouve aucune obstruction
pour le profil puisque le choix d=0,h=4/5 réalise l’égalité.

Commandes, bibliothèque standard uniquement, un calcul simultané et alarme
590 secondes par script :

```bash
python3 experiments/round19_obstruction/build.py
python3 experiments/round19_obstruction/verify.py
```

Le vérificateur n’importe pas le constructeur. Il emploie des différences
par paires pour contrôler le Laplacien, puis recalcule marges, couches,
profils, lois des sommes, variances et énergies en `fractions.Fraction`.
Une reproduction du constructeur a donné des octets identiques. Trois
corruptions ont été rejetées : modification d’une masse, substitution du
candidat à variance correcte mais identité propre fausse, et augmentation
d’une cellule de graine. Pour la seconde corruption, le rejet est exactement
« full eigen equation ». Le journal structuré `validation.json` conserve
commandes, durées, paramètres des mutations, motifs et empreintes.

Un défaut de format de la première tentative d’écriture de la note a été
rejeté sans modifier le fichier ; la version corrigée a été appliquée. Le
sondage initial des chemins non existants avait retourné le code 2. Ces deux
événements techniques sont conservés dans le journal et ne sont pas des
résultats mathématiques.

## Revue distincte du contre-exemple m=5,T=3 construit par l’agent parent

À la demande de l’agent parent, `review_root_obstruction.py` contrôle aussi
son certificat sans charger aucun de ses calculateurs. Le contrôle direct
énumère les 90 cellules centrales étiquetées, vérifie les 90 inégalités duales
(67 saturées), l’égalité sur tout le support positif et les 15 coordonnées
L_B h=delta. Les degrés des deux couches et la valeur primal/dual 284/313
sont recalculés. Les trois bornes satisfont exactement

    324/27875 < 11502/978125 < 29241/1456250.

Cette revue finie est consignée dans `root_review.json`, avec l’empreinte du
certificat examiné. Le passage au minimum global requiert en plus la preuve
analytique du parent : unicité du profil minimal à symétries près, saut de
norme d’au moins 2, croissance d’AC et récupération entière IG. La revue ne
remplace pas ces arguments universels.

```bash
python3 experiments/round19_obstruction/review_root_obstruction.py
```

Les empreintes SHA256 du lot sont dans `manifest.json`. Aucun fichier
préexistant, registre global ou document STATE n’a été modifié par ce lot.
