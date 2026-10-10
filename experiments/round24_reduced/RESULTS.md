# Lot réduit (4,5,6)

Certificat exact et vérificateur indépendant réussis. Aucun balayage de
profils supplémentaire, aucune modification du lot antérieur gelé.

- Paramètre v≈3,59707423647 ; polynôme649v⁴−8064v³+20448v²−5184v+20736,
  irréductible modulo7, racine isolée dans(3,597,3,598).
- Énergie E≈52,4033740715007 ; polynôme minimal
  2025E⁴−406701E³+30389427E²−999141867E+12161336473, irréductible modulo2.
- Dual global sur54cellules,18masses positives,20cellules tendues.
- Primal unique : mineur20×20 de déterminant7 modulo23, v→8.
- CP réalisable dès q20 dans q2mod3 ; tenseurs entiers q20etq26 archivés.
- Bornes rationnelles de largeur<2^−100 ; sept corruptions rejetées.

Portée : énergie d'un profil fixé. Son coefficient IG est9E/512 ; la
constante globale de cette classe vaut zéro. Aucune nouveauté historique
ni formalisation compilée n'est revendiquée.

```bash
python3 -B experiments/round24_reduced/reproduce.py
```

La reproduction séquentielle régénère et compare les quatre artefacts
exacts : `certificate.json`, `rational_bounds.json`, `verification.json`,
`audit.json`. Chaque expérience est limitée à480secondes et un processus.
Les commandes individuelles figurent dans les sources et la note
`proofs/reduced_irrational_profile.md`. Les empreintes sont dans `manifest.json`.

Une commande préparatoire a été rejetée par l'auto-revue, qui a pris la
lecture du vérificateur antérieur pour une modification hors périmètre.
Aucun fichier antérieur n'a été modifié. Une création explicite de nouveaux
fichiers dans le seul répertoire autorisé a ensuite réussi ; détail conservé
dans `approval_review_rejection.md`.
