# Contrôle indépendant du certificat G035

Date : 13 octobre 2026. J’ai exécuté une fois, sans rejeu ni recompilation :

```bash
python3 -B experiments/lean_general_scalar_second_order_20261013/verify.py --check validation_035
```

Résultat : code retour `0`, statut `PASS_LEAN_GENERAL_SECOND_ORDER_AND_IG_RECOVERY`. Le rapport vérifié est `experiments/lean_global_20261012/validation_035/verification.json`, SHA-256 `195e01e3496238ae0bbd49a0d063b33f2016d6f260f7da3f711976c1cf78b69c`.

Le contrôle a confirmé 381 modules au total, 2456 déclarations auditées dont 42 nouvelles, 8 modules fraîchement recompilés au rejeu G035, 373 modules G034 conservés, 666 entrées antérieures préservées et 42 contrôles de génération. Le rapport indique `goal_complete=false` et `verification_kind=PRESERVED_G034_AND_FRESH_SECOND_ORDER_IG_REPLAY`. Le mode `--check` a contrôlé le certificat et les empreintes des entrées compilées/archivées ; il n’a pas relancé Lean.

Le champ `source_sha256` du JSON contient 695 chemins gelés. C’est le compte du rapport certifié ; il diffère du nombre 694 mentionné dans le message annonçant le résultat. Le contrôle indépendant passe avec le contenu effectivement inscrit dans le certificat.

Cette note est hors du lot G035 gelé. Elle ne modifie ni preuves, scopes, scripts du lot, registre, `STATE.md` ni goal. La contre-revue du manuscrit/PDF 0.11 reste à faire lorsque son certificat final sera disponible.
