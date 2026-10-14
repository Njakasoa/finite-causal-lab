# Revue mathématique indépendante G036

## Résultat du contrôle

J’ai exécuté une seule fois, sans rejeu ni recompilation :

```text
python3 -B experiments/lean_general_singular_liminf_20261013/verify.py --check validation_036
```

Le processus s’est terminé avec le code 0 et le statut `PASS_LEAN_GENERAL_SINGULAR_IG_LIMINF`. Le certificat vérifié est [verification.json](../lean_global_20261012/validation_036/verification.json), SHA256 `081b3272ab32d9b133ada111145dd85cafad29ea3f4e5e6cbaab8824fcaadab9`. Le mode `--check` lit les journaux, snapshots et binaires déjà produits ; il ne compile pas les modules et n’écrit pas un nouveau certificat.

Le certificat couvre 395 modules, 2 538 déclarations auditées, dont 82 nouvelles, et 14 recompilations fraîches (les 13 modules du lot plus l’audit). Il préserve les 381 modules compilés et les 695 entrées du jalon G035. Le SHA256 du certificat G035 indiqué dans le baseline, `195e01e3496238ae0bbd49a0d063b33f2016d6f260f7da3f711976c1cf78b69c`, correspond au fichier conservé. Le contrôle confirme aussi les 2 456 déclarations antérieures, les snapshots source et binaires archivés, et les 4 976 fichiers historiques protégés. Le rapport contient 43 contrôles de génération et 9 dépendances épinglées.

Les essais de développement archivés concordent entre le manifeste et le certificat : 77 essais au total, 43 réussis, 34 échoués ou expirés, et 231 fichiers de traces. Le contrôle vérifie la présence de chaque source et journal, leurs empreintes, l’indicateur `source_unchanged_during_compilation`, ainsi que l’alignement du dernier succès de chaque module sur la source active. Les échecs restent donc conservés et ne sont pas masqués par le statut final.

## Portée mathématique vérifiée

La portée abstraite est correctement conditionnelle aux prémisses explicites sur une suite le long d’un filtre non trivial avec `q → ∞` : convergence des puissances coordonnées à `1/m`, du tenseur pondéré à `B/m`, du résidu multiplié par `q` à `−c·δ/m`, de `evaluate(A,y)/q` à 1, et marges de `B` égales à 1. Pour chaque test centré fixe admissible, le théorème donne la limite normalisée. Si le vrai écart abstrait `q³(norm A − evaluate(A,y))` tend vers une limite finie `L`, la conclusion est bien `Φ(B,δ) ≤ L`. Si `Φ(B,δ)=+∞`, ce même écart tend vers `+∞`.

Le raccord GH est exact dans une portée plus étroite : `m,T,r` sont fixés et le choix `high` reste fixé le long du filtre, avec sa taille explicitée dans chaque mode. Le tenseur doit finalement appartenir au domaine GH naturel, avoir les marges `q/q+1` et le support des deux couches adjacentes ; les convergences cellule par cellule `A/q → B` et profil centré `→ δ` sont supposées. Le wrapper construit la racine et le potentiel de référence, puis dérive les prémisses abstraites, l’identité éventuelle `evaluate(integerToReal A,y_GH)=relaxedMinimum`, les contraintes de `B` et le centrage de `δ`. Le gap GH est donc exactement `q³(norm(integerToReal A) − relaxedMinimum)`, égal à partir d’un rang aux expressions avec `evaluate`.

Cette portée n’extrait pas de telles limites à partir de tous les minimiseurs et ne traite pas l’orientation variable. Le certificat garde `finite_energy_upper_bound=false`, `full_singular_limit=false`, `fcl073_full_claim_closed=false`, `fcl075_full_claim_closed=false` et `goal_complete=false`. Les graines générales par profil ou classe, le transport indépendant des orientations, la densité et la régularisation rationnelles, la récupération/limsup, l’atteinte de l’énergie minimale, la limite complète, ainsi que les obligations D6/FCL-071/NP53 et l’audit primaire d’antériorité restent listés comme ouverts. Je ne constate pas de fermeture indue du goal ni de surextension du raccord.

## Garde-fous de finalisation

J’ai relu les scripts sans les exécuter. `finalize_registry.py` exige que le registre courant soit encore identique octet pour octet à `registry_before.json`, vérifie le certificat et les indicateurs de portée, conserve 262 affirmations et les 37 vérifications antérieures, puis exige que seule FCL-075 change avant d’ajouter G036 comme 38e vérification. L’entrée ajoutée conserve explicitement les deux statuts FCL-073/075 complets et le goal à `false`.

`update_state.py` exige le certificat G036 et l’empreinte du registre déjà intégré ; ses assertions maintiennent la limite complète ouverte et ne changent pas le statut du goal. `finalize_manuscript.py` exige le certificat WSL 0.12 aligné sur G036 et les inventaires déclarés avant toute intégration. Enfin, `verify_final.py` recroise les empreintes G036/G035, les anciens artefacts, le registre et le certificat du manuscrit ; il impose explicitement le goal actif, `goal_complete=false`, et les deux claims complets ouverts. Ces scripts de mutation/intégration n’ont pas été lancés dans cette revue.

Cette revue atteste le contrôle local non recompilant et la cohérence de la portée enregistrée. Elle ne constitue ni une nouvelle compilation Lean, ni une preuve d’antériorité, ni une clôture générale de FCL-073 ou FCL-075.
