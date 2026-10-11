# Revue indépendante67 — cinq équations et quatorze masses

Le contre-audit exact du certificat56±/57+ est favorable :80 cellules,
396000 positions de coefficients,335447 coefficients strictement positifs
et293 faces exclues, dont trois exceptions arithmétiques précisément
vérifiées. Les80 empreintes rationnelles concordent avec le contrôle root.
La contrelecture intégrale de PL67 est favorable, sous la précision que
les sept colonnes douces considérées sont tendues, même à masse nulle.

Ce dossier contient la reconstruction des deux masses effectivement libres,
la dérivation analytique et trois contrôles Python standard exacts.
Les masses nulles et matrices énergétiques singulières sont conservées.

Depuis la racine du dépôt, sans écraser les sorties archivées :

```bash
python3 -B -m experiments.round67_review.check --output /tmp/round67-identities.json
python3 -B -m experiments.round67_review.check_certificate --output /tmp/round67-certificate.json
python3 -B -m experiments.round67_review.check_integer57 --output /tmp/round67-integer57.json
```

Les temps locaux sont respectivement0,749s,23,897s et0,250s. Chaque
contrôle a une limite540s et utilise un seul processus de calcul.

- `elimination.md`, `full_stationarity.py` : cinq équations, échelle fixée
  par w, deux masses réelles, tous dénominateurs positifs. L'élimination
  sans les signes n'apporte aucune égalité nouvelle.
- `check.py`, `verification.json` : formules fermées, marges, directions,
  moments et rang, contrôlés symboliquement.
- `check_certificate.py`, `certificate_verification.json` : modèle propre,
  couverture indépendante, substitution CO directe, conversion affine
  indépendante et inverse Bernstein ; toutes les faces sont contrôlées.
- `exceptional_profiles.md`, `strict_faces.py` : profils exacts exclus par
  non-intégralité ou congruence CP, sans exclure leur enveloppe convexe.
- `integer57.md`, `check_integer57.py`, `integer57_verification.json` :
  classification marginale complémentaire de57+ en trois profils entiers,
  dont un CP. Elle n'est pas nécessaire au certificat uniforme.
- `errors.md` : lectures erronées, combinaison marginale corrigée et essai
  de résultant à signes mixtes, sans conclusion d'impossibilité.

Aucune couverture générale H0∪H1, aucun nouveau degré algébrique ni
formalisation compilée n'est déduit. Les autres contextes et les
sous-supports qui ne conservent pas les égalités du modèle restent des
obligations distinctes. Aucun fichier historique n'a été modifié ici.
