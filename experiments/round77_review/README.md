# Revue indépendante77

Feuille gelée sur accord explicite de la racine. Avis final favorable dans
`audit.md`, avec revues analytiques détaillées `sg_review.md` et
`classical_review.md`. Aucun import du modèle constructeur77 par nos checkers.

Les13 obligations restantes des huit cartes mixtes passent :190 simplexes,
1173150 positions,955785 coefficients positifs et342 faces nulles exclues.
Exposition36 domaines/252 coûts,75 mutations rejetées,SG102 identités et127
coupures. Le degré global32 est inchangé ; aucune clôture des154 supports
indépendants ni formalisation compilée n'est revendiquée.

Depuis la racine du dépôt, Python standard/Fraction, un calcul propre à la
fois et plafond540s par commande. Pour un rejeu, choisir un répertoire temporaire
afin de préserver cette feuille gelée ; stdout et stderr sont aussi redirigés.

```bash
python3 -B -m experiments.round77_review.check --certificate experiments/round77_construct/certificate_g48.json --output /tmp/mm77-review-g48 > /tmp/mm77-review-g48.log 2> /tmp/mm77-review-g48.stderr
python3 -B -m experiments.round77_review.check --certificate experiments/round77_construct/certificate_g109.json --output /tmp/mm77-review-g109 > /tmp/mm77-review-g109.log 2> /tmp/mm77-review-g109.stderr
python3 -B -m experiments.round77_review.check --certificate experiments/round77_construct/certificate_g162.json --output /tmp/mm77-review-g162 > /tmp/mm77-review-g162.log 2> /tmp/mm77-review-g162.stderr
python3 -B -m experiments.round77_review.exposure --output /tmp/mm77-review-exposure > /tmp/mm77-review-exposure.log 2> /tmp/mm77-review-exposure.stderr
python3 -B -m experiments.round77_review.connectivity --output /tmp/mm77-review-connectivity > /tmp/mm77-review-connectivity.log 2> /tmp/mm77-review-connectivity.stderr
python3 -B -m experiments.round77_review.mutations --certificate experiments/round77_construct/certificate_g48.json --certificate experiments/round77_construct/certificate_g109.json --certificate experiments/round77_construct/certificate_g162.json --output /tmp/mm77-review-mutations > /tmp/mm77-review-mutations.log 2> /tmp/mm77-review-mutations.stderr
```

Les trois groupes écrivent `verification.json` et `coefficients.json` dans
`--output`. Exposition écrit `exposure_verification.json`, connexion écrit
`connectivity_verification.json` et mutations écrit `mutation_verification.json`.
L'ordre des trois arguments de mutations ci-dessus est canonique.

Les références finales sont `final_g48/`, `final_g109/`, `final_g162/`,
`final_auxiliary/exposure/exposure_verification.json`,
`final_auxiliary/connectivity/connectivity_verification.json` et
`final_auxiliary/mutation_verification.json`. Les JSON se comparent intégralement
après retrait du seul champ de premier niveau `elapsed_seconds` ; les archives
de coefficients se comparent byte pour byte. Toutes les empreintes des
dépendances restent dans la comparaison. `histograms.py --output DIRECTORY`
donne seulement un résumé descriptif des trois rapports finaux, distinct des
six contrôles scientifiques indépendants.
