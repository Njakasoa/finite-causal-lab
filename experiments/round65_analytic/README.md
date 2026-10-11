# Contre-revue indépendante65 — dernière double liaison196−

Statut : GELÉ, `FROZEN_FAVORABLE_EXACT_REVIEW`. Preuve analytique contre-relue
et certificat rationnel exact ; aucune formalisation compilée ni revendication
de nouveauté historique. Le manifeste fixe les sources et sorties conservées.

Le contrôle ferme196− sous IG/CP/PB, T=3, huit catégories positives, branche
strictement dure1000 à une paire dure utilisable et égalités des circuits
conservées. Les masses peuvent s'annuler et la matrice être singulière.
Ce résultat complète les treize cas64 ; H0∪H1 reste une question ouverte.

- mass_identity.md : identité de masse, signe et partition entière exhaustive.
- review.md : verdict sur DL65, indépendance du contrôle et limites.
- check.py / verification.json : reconstruction de Nθ, domaines, couvertures,
  33 polynômes séparateurs, conversion Bernstein inverse et frontières.
- conditional.py : reconstruction des catégories et masses ; routines CO
  exploratoires conservées sans recherche ni conclusion supplémentaire.
- errors.md : échecs, relaxation continue et garde-fous.

Depuis la racine du dépôt, sans écraser la sortie archivée :

```sh
python3 -B -m experiments.round65_analytic.check --output /tmp/round65_analytic.json
```

Le contrôle indépendant a pris16,571s, Python standard avec rationnels exacts,
limite540s. Il vérifie54450 coefficients non négatifs, dont36143 positifs,
et1023 faces paramétriques. Les77 faces sans ancre stricte n'ont aucun profil
physique. Aucun balayage fini ni calcul flottant ne sert à l'exclusion.

Le champ `CANDIDATE` du certificat root décrit son état lors de sa génération ;
le rapport PASS et le présent manifeste attestent la validation ultérieure.
La preuve root est contre-lue mais sera inventoriée dans le manifeste root
après sa mise à jour de statut ; elle n'est pas une dépendance d'exécution ici.
