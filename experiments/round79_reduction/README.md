# Feuille79 — réduction conditionnelle des quatre cartes mixtes

Écriture exclusive dans ce dossier. Les travaux78 gelés sont préservés.

La preuve proposée est `proof.md`. Elle concerne un profil canoniqueCP
fixé, huit populations positives, c,h>0, hard1000 strict, un motif durSP51,
et une selle dont le transport doux est supporté dans113/161/164/165,
avec toutes les égalités du support déclaré conservées. Le degré≤6 est
conditionnel à l’existence ; aucune existence ou optimalité nouvelle,
borne globale ou priorité n’est annoncée. La contre-revue indépendante
`experiments/round79_degree_review/review.md` est favorable, sans réserve
bloquante sur cet énoncé conditionnel.

Contrôle exact unique exécuté :

```sh
python3 -B -m experiments.round79_reduction.verify --output experiments/round79_reduction/verification.json
```

L’interface accepte `--output FILE_OR_DIRECTORY` et dirige ses écritures
dans cette sortie. Temps maximal540s ; un seul processus de calcul.
Une erreur éventuelle est conservée dans `error.json` près de la sortie.

Le programme vérifie les quatre circuits doux, les six circuits dursSP51,
leurs espaces de marges/prix, les variations physiques et24 compressions
du cas plat. PASS en0,086281s, sans erreur ni relance ; sorties
`verification.json` et `verification.log`. Le raisonnement universel sur le
degré est analytique. La revue indépendante a lu le programme et son
résultat sans réexécuter le contrôle. La décision de gel est `freeze.json`.
