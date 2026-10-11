# Complément73 — sources publiques et garde-fous de transfert

Deux audits LunaMax distincts et une contre-revue Claude Opus5.5High ciblée.
Clone sparse public au commit fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb ;
aucun contenu interne transmis à Claude, outils désactivés, timeout3600s.
Le prompt privé68 reste séparé et non envoyé.

Ce lot approfondit140/mémoire,373/Monge,374/Brenier et un sous-certificat087.
Il complète `reports/openai_math_audit.md` sans le remplacer. La présence de
sources et de comparateurs Lean ne signifie pas compilation ou validation
indépendante des théorèmes globaux. Voir reports/round73_openai_math_audit.md.

Reproduction de nos seuls petits contre-exemples exacts :

```sh
python3 -B -m experiments.round73.check_transfer_guards --output /tmp/round73_guards.json
```

Ce calcul n’utilise ni code ni package du dépôt tiers. Les entropies sont
rationnelles en bits pour les lois dyadiques sélectionnées. Aucun balayage
ni nouveau certificat d’exclusion des trente cartes mixtes restantes.
