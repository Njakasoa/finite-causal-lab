# Revue36 — borne des contrastes à y=0

Lot gelé après vérification exacte. Propriété exclusive de ce répertoire ;
aucun fichier du lot HO ou des boucles antérieures n'a été modifié.

Résultat acquis : sur le domaine fermé rare/rare μ1,μ2≤1, f,g≥0,
l,r≥3, 1/2≤l/r≤2 et s=±1, les quatre expressions Woodbury x,z,u,w
du point critique restreint à y=0 sont strictement supérieures à1/4.
L'équation stationnaire restante en y et la localisation globale ne sont
pas résolues par cette revue. Voir `review.md` pour les hypothèses exactes.

- Seize polynômes reconstruits par le système de Cramer non normalisé.
- Seize identités complètes par réexpansion de la base Bernstein.
- 2400 coefficients rationnels, minimum10, aucun coefficient nul ou négatif.
- 21 mutations distinctes rejetées.
- Tentative1/3 : les12 coefficients négatifs archivés sont reproduits par
  homogénéisation indépendante. Cet échec ne réfute pas la borne1/3.
- Aucune nouvelle instance IG, aucune grille, aucun appel à un solveur.

Le constructeur initial dure0,1263s et le checker avec mutations1,7243s
sur ce poste. Les durées exactes, commandes et sorties sont conservées
dans `commands.json`. Chaque processus a une limite550s ; exécution
séquentielle, bibliothèque standard et `Fraction` uniquement.

Reproduction depuis la racine :

```bash
python3 experiments/round36_gap_review/reproduce.py
```

La régénération utilise un répertoire temporaire et exige l'identité des
octets du certificat et du rapport. `manifest.json` empreinte toutes les
sources et archives de ce lot, à l'exclusion du manifeste lui-même.
