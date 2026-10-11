# Source publique épinglée

Dépôt : https://github.com/openai/math.git
Commit : fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb
Copie : openai-math/(ignorée parGit du laboratoire).

La copie shallow/blob:none utilise les motifs de checkout_patterns.txt.
Elle matérialise10410 fichiers, dont8008TeX, et n’est pas un checkout complet
des133955 chemins de l’arbre amont. source_manifest.json contient les
empreintes des seuls fichiers matérialisés. Matérialisé ne signifie pas lu :
les sources effectivement inspectées figurent dans les deux audits Luna,
root_sources.json et public_provenance.json du lotClaude.

Commandes de récupération, à adapter seulement si la copie existe déjà :

```sh
git clone --depth 1 --filter=blob:none --sparse https://github.com/openai/math.git openai-math
git -C openai-math fetch --depth 1 origin fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb
git -C openai-math checkout --detach fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb
git -C openai-math sparse-checkout set --no-cone --stdin < checkout_patterns.txt
```

Aucun code tiers exécuté ou installé. Les fichiers LICENSE amont restent
avec cette copie ; la licence du laboratoire n’a pas changé. Le journal
complet des chemins, upstream_tree.txt, est conservé localement mais ignoré
parGit ; son SHA256 est enregistré dans source_manifest.json.
