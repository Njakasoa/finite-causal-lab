# Revue indépendante 76

Avis favorable aux dix étiquettes 188..193/206..209 sous le contrat
IG/CP/PB, T=3, huit populations entières positives, c,h>0, hard1000
strict, une paire dure utilisable et sept colonnes douces tendues pour
un même dual. Angles indépendants, masses nulles et matrices singulières
inclus. Sous-lot gelé sur autorisation explicite de la racine, avec
empreintes dans `manifest.json`. Voir `audit.md` pour la portée et les limites.

Le modèle catégoriel75 est copié localement dans `model.py`. Ses marges,
ses masses affines, la matrice de moments et les identités MX72 sont
reconstruites depuis les cellules SC51/64. Le seul conteneur polynomial
importé est Poly62 ; aucun modèle constructeur74/75/76 n’est importé.

- `check.py` reconstruit 232 simplexes et 1104510 positions : 915195
  coefficients positifs et 366 faces nulles exclues. Toutes les listes
  rationnelles, couvertures et inverses sont contrôlés exactement.
- `exposure.py` reconstruit 44 domaines des dix cibles et 308 coûts
  manquants : 300 stricts, 8 nuls diagonaux raccordés à DL65 par 196/197.
  Les 36 domaines des huit autres cartes hors H0∪H1 ont aussi été audités.
  Le rang global6 garantit l’indépendance des coûts aux prix libres.
- `mutations.py` rejette 49 corruptions, dont les deux triangles, les
  gradients originaux, les diagonales et l’invariance aux prix libres.
- `witness_histograms.json` décrit les témoins depuis les sorties
  indépendantes : 84 gradients directs, 34 masses directes, 114 masses avec
  gradients. Les simplifications initiales de prose sont corrigées.

    python3 -B -m experiments.round76_review.check --certificate CERTIFICATE --output OUTPUT_DIRECTORY
    python3 -B -m experiments.round76_review.exposure --output OUTPUT_DIRECTORY
    python3 -B -m experiments.round76_review.mutations --certificate experiments/round76_construct/certificate_g190.json --certificate experiments/round76_construct/certificate_g206.json --output OUTPUT_DIRECTORY

`--certificate` est répétable pour les mutations. `exposure.py` accepte
`--index INDEX` répétable. `check.py` accepte `--case INDEX SIGN` pour
un diagnostic local ; sans ce filtre, toutes les obligations du groupe
g188/g190/g206 sont imposées. Chaque commande utilise un seul processus,
une alarme 540 s et redirige tous ses fichiers vers le répertoire demandé.
Les sorties finales sont `final_g188/`, `final_g190/`,
`final_g206/` avec `verification.json` et `coefficients.json`.
Les autres résultats finaux sont sous `final_auxiliary/exposure_target/`,
`final_auxiliary/exposure_other/` et `final_auxiliary/mutation_verification.json`.
Les JSON de résultats se comparent après retrait de la seule clé supérieure
`elapsed_seconds` ; les archives de coefficients se comparent octet par octet.
Les 52 empreintes de dépendances des six résultats scientifiques finaux
coïncident avec les 13 fichiers courants distincts.

Les audits initiaux `dual_target/` et `dual_other/` sont préservés pour
les références de découverte. `initial_final_dual_agreement.json` prouve
l’accord exact de leurs 80 lignes avec les résultats finaux, après contrôle
des champs supplémentaires de rang/jauge. Les anciennes versions de code
correspondantes sont archivées comme textes inactifs dans `historical_sources/`
et leur SHA correspond aux empreintes d’origine (`source_history.json`).
Aucun fichier gelé antérieur n’a été modifié.
