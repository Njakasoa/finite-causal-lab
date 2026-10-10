# Lot35 central — branche dure et stationnarité

Base1097859. Construction analytique et certificat polynomial exact,
Python standard/Fraction. Fichiers possédés : ce répertoire et
`proofs/central_hard_stationarity.md`. Aucun autre fichier antérieur
n’a été modifié, aucun commit ni sous-agent supplémentaire.

Le critère CH traite UNIQUEMENT la branche dure1000/P10, douce
triangle M2/P10, u=z,w=x. Une racine d’un polynôme critique de degré≤4
détermine le potentiel puis les trois paramètres de masses θ,η,κ.
La nonnégativité des masses donne le critère complet de point-selle
global sur cette branche. Aucune localisation universelle n’est supposée.

Pour l=3n,r=5n,fL=1/9,fH=14/15, le numérateur critique est strictement
positif sur λ∈[0,1], pour s=−1,n≥4 et s=+1,n≥5. Deux tableaux de vingt
coefficients Bernstein positifs certifient cette exclusion de branche.
Les sous-familles IG réelles ont respectivement n≡1 et2mod3.

Reproduction séquentielle depuis la racine :

```sh
python3 -B experiments/round35_central/reproduce.py
```

Le script contrôle les empreintes, régénère `derivation.json` et
`family.json` dans un répertoire temporaire, puis exécute `check.py`.
Chaque sous-processus est limité à580s ; un seul calcul tourne à la fois.
Les résultats sont comparés octet pour octet aux archives.

`derive.py` est le constructeur matriciel. Son interpolation seule
ne prouve pas l’identité universelle. `check.py` n’importe aucun autre
fichier du dépôt : il développe symboliquement les normes et produits
de paires en Q[n,n⁻¹,λ], les marges affines, les variations et les duals.
`family.py` construit le changement de base Bernstein. Le checker
vérifie ces identités indépendamment et rejette 23 mutations.

`failed_target.json` conserve la cible m40T3r25q19 abandonnée avant toute
recherche d’optimum global. `review_st.md` conserve la relecture de ST.
`RESULTS.md`, `runs.json` et `errors.md` séparent preuves, essais et
limites. Le manifeste exclut sa propre empreinte et les deux journaux
de reproduction. Aucun solveur flottant ou balayage de classes n’est utilisé.
