# Préparation du workflow G044 — Sol Max

Date : 14 octobre 2026. Fichiers réservés à cette tâche :
`generate_audit.py`, `verify.py` et la présente note. Les fichiers G043
certifiés restent inchangés. Aucun point d’entrée, rejeu, génération
d’audit, mutation du registre, document d’état ou goal n’a été exécuté.
La validation réalisée ici est une lecture statique et `ast.parse` des
deux scripts, sans les importer.

## Versions initialement préparées

- `generate_audit.py` :
  `702b5713c7fa16276baf18b5979383d5fd9af40835aec255c793b49a3ac51440`.
- `verify.py` :
  `ec815751eb57335118a773a35f24b553f6c1e44980dbad315565a5e28951452d`.

Origine : versions G043 certifiées, respectivement SHA-256
`7034003bab9e43d1fcb95acf534dcf888238bb3b8b1b2db69a7913ff49f142a6`
et `657556b3604c241e65d7eaacf86288f7f1c98d2d4f7647bc5be12418519adcf1`.
La base G044 fixe `314dedbb7ba518f6ffe9b3f455e9d40fea4d25da8afd11357854a6c2dc3ae3e0`,
le certificat G043 `f5325d9193a055f2aae879ae0ab45268dea98044f88cd6e46c447c21fe6633c9`
et son reçu final `b794efda4795f649709a5aae9107a049350a96fb301f43f476581794ebc0e24e`.

## Interface avec l’assemblage du root

Statut : `PASS_LEAN_GENERAL_D6_CLASS_CONSTANT_BRIDGE`.
Clé : `general_d6_class_constant_scope`. Inventaire accepté :
`ROOT_ACCEPTED_COMPILED_G044_INVENTORY`. Dossier : `validation_044`.
Le seul module de preuve est `GeneralD6ClassConstant`, suivi de l’audit
`GeneralD6ClassAudit`.

Les noms, comptes de théorèmes, comptes non théorèmes, hashes et rapports
propres proviennent de l’inventaire final ; aucun compte G043 8/71/36
n’est repris. `counts`, `non_theorem_counts_by_module`, `sources_sha256`
et `clean_compile_records` ont exactement la clé du seul module. Le
nouveau total non théorèmes peut être nul. Le nombre de théorèmes doit
être strictement positif et égal à la longueur de `declarations`.

La revue de recherche doit avoir les champs G043 habituels, avec
`source_count=1` et `theorem_declarations_count` égal au compte final.
Les sources et le hash de sa note sont recoupés. La revue workflow lie les
hashes des trois scripts actifs, y compris `integrate.py` écrit par le root.

Les deux nouveaux booléens requis vrais sont
`d6_class_constant_identification_formalized` et
`actual_general_variational_constant_identification_formalized`.
Les booléens `goal_complete`, `fcl073_full_claim_closed`,
`fcl075_full_claim_closed`, `novelty_established` et `external_publication`
restent faux dans ce lot. Les obligations restantes sont non vides.

## Préservation et compteurs

Le vérificateur épingle puis importe le helper G043 et appelle uniquement
`preservation(check_registry=False)`. Il ne lance pas l’ancien `--check`
strict. Le helper contrôle encore la chaîne historique ; les recoupements
G043 propres contrôlent les 2117 sources actives et snapshots, 487 objets
actifs et archivés, leurs logs, les 50 logs de génération, les 106 artefacts
post-validation, les sauvegardes d’intégration, notes et revues finales.
Les cinq documents d’état et le registre sont recoupés quand
`check_registry=True`.

Le snapshot de registre avant G044 est fixé à
`89fbb942377bc012118f0e98eaf20c31c38d3babf71d5b1d74dcc899442c6c20`,
avec 262 affirmations et 45 jalons. Le commit et les neuf dépendances G043
sont encore épinglés. Aucun reçu `pre_scope_physical_audit_followup` G044
n’est demandé : la base physique initiale est celle certifiée dans le
baseline G044.

`cumulative_prior_scopes` conserve les 34 scopes déjà imbriqués dans G043
et y ajoute son seul scope courant `general_private_tester_scope` ; la
fusion doit posséder exactement 35 entrées, sans conflit divergent.

Les comptes du nouveau certificat sont contrôlés : 489 modules, deux
modules fraîchement compilés, 51 commandes de génération, 487 anciens
objets et 2117 anciens inputs préservés. Le nombre total de théorèmes est
`3137 + N`, avec `N` tiré de l’inventaire. Le rapport stocke également
`new_compiled_non_theorem_declarations` depuis cet inventaire.

## Gel exhaustif et absence de cycle

`scope_inputs` impose le gel de tous fichiers existants dans le nouveau
lot, récursivement, sauf caches Python et la liste explicite exportée
`POST_CERTIFICATE_EXCLUSIONS` :

- `scope.json` ;
- `notes/session.md` ;
- `independent_check.json` ;
- `independent_global_review.json` ;
- `reviews/luna_global_review.md` ;
- `integration.json` ;
- `final_integrity.json` ;
- `independent_requirements_math_review.json` ;
- `reviews/luna_requirements_math_review.md` ;
- `completion_audit.json` ;
- `goal_completion.json` ;
- `integration_baseline/`, avec tous ses fichiers descendants.

Le root réutilise cette constante et le helper
`is_post_certificate_evidence(relative)` pour `prepare_scope.py`. Ce helper
traite explicitement les exclusions de sous-dossiers terminées par `/`.
Le scope
lui-même est ensuite figé comme input du certificat par `expected_inputs`.
Tous les autres scripts, notes, revues, snapshots de revue et essais de
développement doivent être présents dans `inputs_sha256`. Le manifeste
des essais doit encore être exhaustif, conserver les échecs et les trois
fichiers de chaque essai. Un input G043 ne peut pas être remplacé par une
autre empreinte.

Les reçus post-certificat restent exclus pour ne pas créer de dépendance
circulaire. Le futur intégrateur du root devra vérifier la revue globale
avant le registre, puis employer `preservation(False)` et les contrôles
d’artefacts après modification des documents, comme pour G043.

## Commandes et limites à relire

Le nouveau générateur conserve le parseur de commentaires G041 épinglé,
les contrôles de noms/imports/hashes, les interdictions source et un
`#check`/`#print axioms` pour chaque nouveau théorème. Sa génération refuse
un audit préexistant ; son `--check` lit seulement.

Le rejeu reste séquentiel, deux threads Lean, timeout de 540 s au plus par
commande, réserve temporelle et SIGALRM global de 590 s. Il conserve les
dossiers d’essai en cas d’échec. Le verrou partagé est externe. Commande
prévue, non exécutée ici :

```text
flock /tmp/finite_causal_lab_lean.lock python3 -B experiments/lean_general_d6_class_bridge_20261014/verify.py
```

Le futur contrôle indépendant pré-registre est `verify.py --check` dans
ce même nouveau lot. Le vérificateur recoupe désormais les JSON de
commandes archivés avec le certificat et contrôle les commandes Lean
exactes, leurs bornes de timeout/durée et les compteurs globaux de threads
et de processus. Il reconstruit les axiomes depuis tous les logs, conserve
les anciennes cartes exactement et refuse toute alerte ou erreur Lean.

À relire par le root/Luna avant gel : accord du schéma d’inventaire et des
revues, exclusions pré/post-certificat identiques, noms de module/audit,
comptes dérivés de l’inventaire final et liaison des comptes de la revue
globale/registre au certificat réel. Aucune validation mathématique G044
ni antériorité primaire n’est revendiquée par cette préparation de scripts.

## Relecture de l’intégrateur et versions finales remises

L’intégrateur du root, SHA-256
`7912b3177b3a38929fb93d6538c5f4a4cfc2e31246745275ab524fa40f1cd879`,
a été relu sans import ni exécution et sa syntaxe AST est correcte. Il
vérifie la revue globale pré-registre, ses comptes réels et son hash de
certificat. Une seconde revue Luna des exigences mathématiques originales
est requise : statut spécifique, indépendance, certificat exact, aucune
exigence mathématique non vérifiée, aucune réserve bloquante, hash de note
et objectif exactement égal au checkpoint. Le labo général et la nouveauté
restent explicitement ouverts. Les préconditions textuelles des statuts
FCL-073/075 ont été vérifiées par lecture du snapshot : chacune possède
exactement une entrée à remplacer.

Le contrôle final conserve les octets antérieurs des documents, vérifie
les seuls deltas autorisés, préserve les anciens jalons et le manuscrit,
puis enregistre le goal encore actif avec une mise à jour en attente.
Les futurs reçus `completion_audit.json` et `goal_completion.json` restent
post-certificat ; le root n’utilisera le changement de statut effectif
qu’après l’audit administratif réel.

Un conflit déterministe a été détecté puis résolu dans le vérificateur :
`integrate()` crée `integration_baseline/*` après certification, et
`final_check()` rappelle `scope_inputs()`. Sans exclusion du sous-dossier,
le contrôle exhaustif aurait réclamé des sauvegardes impossibles à geler
avant leur création. L’exclusion de préfixe et le helper commun résolvent
ce conflit sans retirer les hashes des sauvegardes du reçu final.

Versions antérieures conservées dans `reviews/` par inversion exacte des
patches appliqués, sans aucune exécution :

- `sol_initial_prepared_verify.py` correspond exactement au hash initial
  `ec815751eb57335118a773a35f24b553f6c1e44980dbad315565a5e28951452d`.
- `sol_before_integration_baseline_exclusion_verify.py` conserve la version
  intermédiaire avec les quatre nouveaux reçus exclus, avant exclusion
  du sous-dossier ; son SHA-256 est
  `ed08ee9b3e7e8ee047a2a4d1bab3d891ff4a787ed08f1fb10c32746da7114bbe`.

Versions finales à revoir et geler : générateur inchangé,
`702b5713c7fa16276baf18b5979383d5fd9af40835aec255c793b49a3ac51440` ;
vérificateur avec toutes exclusions post-certificat,
`0a595504c4b1bcb30079fe9f4f38fe268b7da5a77556c40cccdd57051123a784`.
Les trois scripts ont passé `ast.parse`. Aucun point d’entrée ou helper
de préservation n’a été exécuté par cette tâche. Aucune correction n’a été
faite au fichier `integrate.py` du root.
