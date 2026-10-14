# Contre-revue indépendante de la provenance G030

13 octobre 2026. Relecture en lecture seule des scripts du lot GH et du
certificat final `experiments/lean_global_20261012/validation_030/verification.json`.
Cette note est hors du lot de sources figées G030. Aucune compilation Lean,
preuve, publication ou modification du registre n'a été effectuée pendant
cette revue.

## Empreintes examinées

| Pièce | SHA-256 |
|---|---|
| `experiments/lean_general_gh_20261013/generate_audit.py` | `f572fee90e9ca9bbce3556cec4738d3bf45269044b68c0d389f4126593f4beb4` |
| `experiments/lean_general_gh_20261013/verify.py` | `232b46b55102ef4eda56c2a140674a5c366445baeaf9a8a23fc436e108fe9b6f` |
| `experiments/lean_general_gh_20261013/prepare_scope.py` | `6464e1c117fd14b72372786ee39d256121ee27a17399ef90dbc13196f01e19b2` |
| `experiments/lean_global_20261012/validation_030/verification.json` | `1830a1dad5dc1d89c9936a24eeafc689e58ca2890708385cd0306c51ed24796b` |

Le certificat porte le statut
`PASS_LEAN_GENERAL_GH_RELAXED_MINIMUM` et indique
`goal_complete=false`. Son `source_sha256` contient 526 entrées. G029
en contenait 496 ; `preserve()` recalcule leurs empreintes dans l'arbre
local **et** dans leurs snapshots G029, puis contrôle 4 976 fichiers
historiques protégés, les artefacts manuscrits gelés et le commit de
base. Les exceptions explicites concernent les fichiers de bilan qui
doivent évoluer au jalon, dont `README.md`, `STATE.md` et
`reports/claims.json`. Le registre avait encore 31 entrées
`formal_verifications` lors de cette revue.

## Construction et audit

`generate_audit.py` fixe huit modules de preuve GH, les ordonne selon
leurs imports et génère `GeneralGHAudit.lean` avec un `#check` et un
`#print axioms` pour chacun de leurs théorèmes et lemmes publics. Les
85 noms trouvés sont distincts. Cette portée est précisément celle des
déclarations `theorem`/`lemma` publiques de ces huit modules ; les
définitions et preuves privées ne sont pas comptées dans ces 85
signatures, bien que les modules entiers soient compilés. L'ordre de
rejeu comprend ces huit modules et l'audit, soit neuf recompilations.

`prepare_scope.py` exige les fichiers de preuve et les notes de revue,
ainsi que sept noms de théorèmes centraux ; il fige leurs 20 empreintes
dans `scope.json`. Il contrôle les triplets de chaque essai de
développement et crée un manifeste de 47 essais (26 succès, 21 échecs ou
timeouts, 141 fichiers). Sa portée distingue valeur et atteinte GH.1,
supremum et maximum scalaire uniques, des obligations encore ouvertes :
structure nécessaire de **tous** les minimiseurs, critère entier GH.5
et raccord opérationnel général.

`verify.py` préserve les 322 objets compilés de G029 et leurs journaux
avant de recompiler les neuf modules. Le rapport final compte
331 objets, 2 105 déclarations auditées au total, dont 85 nouvelles ;
son ensemble de modules nouveaux correspond exactement aux neuf noms
générés. Les neuf recompilations ont code retour zéro ; l'audit public
relève uniquement `propext`, `Classical.choice` et `Quot.sound`. La durée
totale déclarée est 47,980 s, dont 45,053 s pour le lot de neuf modules.
Le lanceur prévoit un seul processus Lean simultané, `-j2` et 540 s par
compilation.

Les 36 commandes de génération G029 sont conservées et une commande GH
fixe est ajoutée, soit 37 commandes réussies. La commande de l'ancien
générateur dynamique PB pointe explicitement vers son script archivé
dans le snapshot `validation_028/sources`, déjà utilisé par G029 ; le
nouveau générateur GH est vérifié par `generate_audit.py --check`. Le
contrôle `verify.py --check` réaffirme les compteurs, les commandes,
les empreintes des logs et objets, et recalcule les axiomes depuis les
journaux pour les comparer au JSON. Il a été exécuté **sans compiler** :
code retour zéro, SHA de vérification identique à celui ci-dessus.

La contre-revue n'a repéré aucune incohérence de provenance dans les
pièces examinées. Elle ne transforme pas les obligations GH ouvertes en
résultats compilés, et ne constitue pas un audit d'antériorité.
