# RF37 — faisabilité universelle rare/rare

Le lot certifie16 numérateurs génériques,48 changements de base et84 840
coefficients rationnels non négatifs, dont18 378 nuls. Il rejette33 mutations.
Il contrôle aussi quatre identités polynomiales de la ligne y de la matrice
complète : EY=(9m/2)Ry, sans échantillonnage.

`build.py` lit les polynômes root archivés et utilise une conversion
binomiale directe. `check.py` n'importe aucun module du dépôt : il
reconstruit Cramer et EY, homogénéise, puis ré-expanse les tables enregistrées.
Les métadonnées du domaine continu, les facteurs retirés, degrés, zéros,
normalisation et empreintes font partie des contrôles. Le fichier hérité
est préservé dans `check_inherited.py` avec son premier résultat exact.

```bash
python3 experiments/round37_feasibility/reproduce.py
```

La reproduction contrôle le manifeste, régénère dans un dossier temporaire,
compare les octets de certificate.json et verification.json puis supprime
uniquement ce dossier temporaire. Un seul enfant de calcul à la fois ;
chaque commande est bornée à moins de600secondes. Bibliothèque standard.
Les archives des tours≤36 restent inchangées.

La preuve analytique est `proofs/rare_feasibility.md`. La relecture de RC37
est dans `rc37_review.md`. Les384 contrôles root et les quatre témoins complets
sont des diagnostics séparés. Aucune grille ne sert de preuve universelle.
Nouvelle frontière : catégories absentes et moyennes strictement centrales.
Nouveauté, portée majeure et formalisation compilée non établies.
