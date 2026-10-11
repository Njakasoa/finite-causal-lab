# SP51 — réduction stricte, une paire dure

Preuve : ../../proofs/single_pair_support_reduction.md.
Base locale07b583de96f03697749ddab4869eb40cb4fe0052 ; lots≤50 préservés.
ContratT3,k1,c,h>0,A4/S4,couche1 strictement dure, une seule paire
utilisable ; aucun postulatw=x. Voir la preuve pour interface, ordre,
préparations, quantificateurs, mémoires et limites.

Reproduction depuis la racine du dépôt, Python standard :

```bash
python3 experiments/round51_single_pair/build.py
python3 experiments/round51_single_pair/check.py
```

Pour rejouer sans modifier le rapport gelé :

```bash
python3 experiments/round51_single_pair/check.py --output /tmp/sp51-verification.json
```

Chaque commande fixe une alarme540s ; les calculs observés prennent moins
d'une seconde. Un seul processusPython à la fois pour ce lot. Le certificat
est déterministe ; le rapport de vérification contient une durée de mesure.
Aucun paquet, réseau, publication, paiement ni licence nouvelle.

Le constructeur produit les tableaux, le contrôleur distinct reconstruit les
marges, rangs, identités de collision, coefficients Bernstein et compléments,
puis rejette dix mutations. Leurs résultats ne remplacent pas la preuve
analytique universelle. La nouveauté historique et la rationalité générale
restent non établies. Les fichiers*review.md consignent deux contre-revues
externes au lot, effectuées sans modifier les fichiers root.
