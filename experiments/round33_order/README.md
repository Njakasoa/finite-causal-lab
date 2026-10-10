# Boucle33 — contre-exemple global à l'ordre faible

Une seule classe nouvelle, choisie par une inversion analytique de rang2 :
m28,T3,r10,q93 modulo135. Pas de découverte flottante, pas de grille.

Le certificat est un vrai optimum GLOBAL grâce à PB. Toutes les huit
catégories sont positives. Son potentiel optimal unique sur U vérifie
x−u=z−w=627/901876>0. Les deux moyennes de marques sont inférieures à1 :
la conclusion ne réfute pas l'ordre dans le régime central de CM.

- `build.py` : candidat analytique, masses et dual rationnels complets.
- `check.py` : vérificateur indépendant, aucun import du dépôt/solveur.
- `certificate.json` : populations, potentiel,13masses, dual, graine CP,
  arbre de connexité et inversion2×2.
- `verification.json` : contrôles exacts et20mutations rejetées.
- `RESULTS.md` et `runs.md` : résultats, portée et commandes conservées.
- `freeze.py`, `manifest.json`, `reproduce.py` : empreintes et reproduction
  séquentielle déterministe, sans découverte à refaire.

Preuve : `proofs/canonical_contrast_order.md`, identifiant COX.

```bash
python3 -B experiments/round33_order/reproduce.py
```
