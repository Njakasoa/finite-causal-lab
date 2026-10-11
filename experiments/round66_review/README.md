# Revue indépendante66 — neuf cartes pures ligne

Dossier GELÉ, `FROZEN_FAVORABLE_EXACT_REVIEW`, après contre-revue root favorable
et confirmation des dépendances scientifiques. Aucun fichier historique ou suivi global
n'a été modifié. Python standard, rationnels exacts, limite540s par contrôle ;
aucun appel extérieur ni nouvelle délégation.

- exposure_and_co.md : supports exacts, prix et contextes ; u=z, w/X libre ;
  bornes CO et obligations d'alignement restantes.
- marginal_obstructions.md : exclusions analytiques57− et195−.
- model.py : reconstruction catégorielle indépendante en(a,t).
- check_models.py / models_verification.json :38 modèles, deux contradictions
  de marges et segment195−, PASS3,368s.
- check.py / verification.json :133cellules sur demi-droite non bornée de t,
  modèles, géométrie, substitutions et Bernstein inverse, PASS41,173s.
- review.md / errors.md : verdict, portée et échecs conservés.

Depuis la racine, sans écraser les sorties archivées :

```sh
python3 -B -m experiments.round66_review.check_models --output /tmp/round66_models.json
python3 -B -m experiments.round66_review.check --output /tmp/round66_review.json
```

Les cartes166/194/195 sont exclues pour les deux signes dans la branche
strictement dure1000 à une paire utilisable, T3 et huit populations positives.
Masses nulles et matrices singulières admises ; toutes les colonnes requises
restent tendues.57− est exclue par marges. Les six autres étiquettes pures
ligne restent ouvertes, avec plusieurs contextes hors H0/H1. La borne32
et le plus grand degré exact6 restent inchangés.
