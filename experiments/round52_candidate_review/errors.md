# Incidents de la revue52 indépendante

- Le premier lancement du contrôleur a passé les marges, stationnarités, duals et connexion, puis échoué sur `E == b·v` : une boucle sur les sommets avait écrasé le nom local `v` du vecteur des quatre amplitudes par un triplet de label. Le nom des amplitudes est désormais `amplitudes`, distinct de toutes les variables de sommet. Il s’agit d’un défaut du checker, pas d’un rejet scientifique du candidat. Trace : `check.py`, première version, assertion énergie ; aucun rapport PASS produit par ce lancement.
- La tâche pure cube PC52 est suspendue à la demande root après écriture de `experiments/round52_cube/model.py`. Aucun résultat d’exclusion générale n’a été établi. Trois lectures antérieures visaient des fichiers absents (`round39_central/family.py`, `central_optimum_contrasts.md`, `integer_global_correction.md`) ; les sources exactes ont ensuite été localisées par `rg`.

- Autres lectures préparatoires sans fichier : `round52_search/scan.py`, `round52_candidate/build.py` (le constructeur est `build_exact.py`) et `degree_six_integer_gap.md` pendant sa rédaction. Aucun contenu absent n'a été supposé.
- Les six échecs sous altération volontaire sont attendus et comptés séparément dans `verification.json` ; ils ne constituent pas des rejets du témoin non altéré.
