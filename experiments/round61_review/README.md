# Revue indépendante61

Base dbe782d. Dossier propre Sol6.1Max, sans modification historique.

- `review.md` : avis favorable sur R61 et portée de l'exclusion du rayon.
- `t3_obligations.md` : raccord FD/TP/LC/SP/CK, cartes manquantes et test
  exact par stationnarité augmentée.
- `check.py`, `verification.json` : contrôle Fraction autonome par sommets,
  plus audit des restrictions linéaires archivées SC51/CK51.
- `commands.md`, `errors.md`, `manifest.json` : reproduction et provenance.

Rejeu conservant le rapport gelé :

```sh
python3 -B experiments/round61_review/check.py --output /tmp/round61_review_replay.json
```

Les deux faces CT29 ont exactement2et1sommets. La séparation de réponses
AL−AH est281/384>0, ce qui exclut toutes les échelles s>0 du rayon fixé,
même avec contrastes non saturés. Aucune recherche paramétrique n'est
effectuée. Les quatre cartes pures cube restent ouvertes ; leur étude
ultérieure ne modifiera pas ce dossier61 gelé.

La couvertureH0∪H1 reste conjecturale, la borne12 reste conditionnelle
et DG54 garde sa borne32. Le degré6 effectivement atteint reste établi
séparément. Aucun nouveau solveur universel ni résultat de formalisation.
