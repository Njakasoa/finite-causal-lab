# Sous-lot arithmétique et normal70

Ce dossier contient des preuves élémentaires et contrôles exacts, sous le
contrat IG/CP/PB T3 précisé dans integer_reduction.md. Aucune exclusion
énergétique114− ou couverture H0∪H1 n'est annoncée.

- `integer_reduction.md` : projection marginale complète de114−,A=1 et
  réduction à k=1,2,3,4 ; filtres CP nécessaires et quatre témoins stricts.
- `arithmetic_families.md` : filtres gcd/défaut et deux familles CP
  asymétriques infinies114+/115+ à quatorze masses strictement positives.
- `normal_reparam.md` : NR70, ∂tN_h<0 pour k=2,3 et reconstruction de t.
- `quotient_notes.md` : factorisations exactes et deux valeurs Q<0 sur
  la relaxation, avec a<1 ; aucun candidat énergétique.
- `review.md` : contre-lecture de la preuve canonique PL70.
- `errors.md` : pistes réfutées et limites conservées.

Commandes depuis la racine, un seul processus de calcul à la fois :

```bash
python3 -B experiments/round70_analytic/check.py --output /tmp/round70_arithmetic.json
python3 -B experiments/round70_analytic/normal_reparam.py --output /tmp/round70_normal.json
python3 -B experiments/round70_analytic/reduce_quotient.py --output /tmp/round70_quotient.json
python3 -B -m experiments.round70_analytic.asymptotic --output /tmp/round70_asymptotic.json
```

Chaque programme utilise la bibliothèque standard, Fraction et alarm540s.
Les trois premiers n'importent aucun modèle historique ; reduce_quotient.py
lit seulement le quotient69 gelé. Le quatrième développe le modèle68 gelé
et est identifié comme dépendant. Les sorties archivées ne contiennent
aucune durée variable ; --output permet de rejouer sans les écraser.
La régression finie du premier programme ne fonde pas la preuve universelle.

Le manifeste est créé après contre-revue favorable et notification de GEL.
Les sources de suivi évolutives README/STATE/RQ du dépôt n'y figurent pas.
