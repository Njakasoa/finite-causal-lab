# Dépendances 77

Toutes les dépendances historiques sont gelées et importées en lecture seule. Aucune source historique ni registre global n'est modifié par ce paquet.

- `experiments/round76/remaining_after.json` : liste exacte des treize obligations ciblées.
- `experiments/round74_construct/model.py` : reconstruction matricielle de découverte et projection marginale.
- `experiments/round72/full_stationarity.py` : reconstruction scalaire distincte utilisée par le rejoueur.
- `experiments/round75_construct/curate.py` et ses primitives74 : coefficients rationnels, sources, simplification des multiplicateurs, faces physiques.
- `experiments/round75_construct/check.py` et `experiments/round74_construct/check.py` : projection indépendante, triangulation et inverses exacts.
- `experiments/round65_separator/domain.py` : sommets, facettes et triangulation rationnels.
- `experiments/round72_construct/pilot.py`, `newton_pilot.py`, `exact_roots.py` et `model.py` : découverte continue bornée et vérification locale par contraction rationnelle.
- `experiments/round76_review/final_auxiliary/exposure_other/exposure_verification.json` : domaines physiques, rang/jauge, coûts complets, unions diagonales. SHA256 `be67f852f475199f4461141f66f7f7db90b164a7962eb880ca5eb3d396aa4a3b`.
- MX72 et DL65 : contenu effectif du vrai transport dans les sept cellules hors diagonale ; exclusion distincte des huit colonnes du même dual sur les unions59/116/117/167.

La revue indépendante 77 est favorable dans `experiments/round77_review` : les trois reconstructions finales et 75 mutations passent. Ses sorties canoniques sont dans `final_g48`, `final_g109`, `final_g162` ; elles restent distinctes du rejeu local. Le manifeste constructeur terminal est généré seulement après le gel de sa feuille `manifest.json`, sur instruction explicite de la racine. Aucun résultat d'antériorité externe, formalisation compilée ou théorème global n'est déduit des seules empreintes et listes de coefficients.
