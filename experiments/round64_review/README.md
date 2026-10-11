# Revue indépendante64 — inventaire, alignements et doubles liaisons

Base f3b691662591777182911c535b2f8f33f99d7b92. Python standard rationnel exact,
calculs≤540s, aucun appel extérieur. Dossier gelé après contre-revue root
favorable des notes analytiques et confirmation de stabilité des sources.
Le manifeste fixe les empreintes. Aucun historique ni fichier de suivi
global n'a été modifié.

- catalogue_alignment.md : inventaire SC51/CK51, hypothèses d'alignement,
  frontières et raccord FD ; la conjecture générale H0/H1 reste ouverte.
- double_link_bounds.md : a≥1/2, exclusion analytique58/59/167, renforcement
  a>8/13 pour196/197, et raccord aux certificats indépendants des autres cas.
- inventory.py / inventory.json : reconstruction des7800 instances et
 222 supports,18 strates d'alignement exhaustives définies analytiquement.
- check.py / coverage.py / verification.json : matrices catégorielles et
  masses indépendantes pour14 cas signés, FME et couvertures convexes,
 80 simplexes Bernstein et transformation inverse. Exclusion de13 cas
  signés sous les hypothèses du texte ;196− est close séparément par65.
- errors.md : échec de la positivité uniforme de G196− et limites de portée.

Rejeu depuis la racine du dépôt, sans écraser les sorties archivées :

```sh
python3 -B -m experiments.round64_review.inventory --output /tmp/round64_inventory.json
python3 -B -m experiments.round64_review.check --output /tmp/round64_review.json
```

Le second contrôle a pris40,991s. Il réutilise le type Poly et les convertisseurs
arithmétiques gelés62/63, mais reconstruit les matrices et solutions de marges
avant toute comparaison au modèle root64 ; la couverture, la substitution
affine indépendante et la conversion inverse sont auditées séparément.
Les résultats sont des preuves analytiques avec vérification exacte locale,
sans formalisation compilée ni revendication de nouveauté historique.

La sortie64 conserve son statut historique `196_MINUS_OPEN` : elle contrôle
les treize premiers cas seulement. L'exclusion supplémentaire de196− utilise
la positivité d'une masse et deux distinctions entières, dans
experiments/round65_analytic/. Le contre-exemple à la relaxation continue
reste conservé dans errors.md.
