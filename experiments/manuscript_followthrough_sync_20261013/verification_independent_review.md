# Contre-revue indépendante du certificat G029 — 13 octobre 2026

Revue **en lecture seule** de
`experiments/lean_general_followthrough_20261013/generate_audit.py`,
`verify.py`, `prepare_scope.py`, du certificat
`experiments/lean_global_20261012/validation_029/verification.json` et de
ses artefacts. Aucune compilation ni reprise du rejeu n'a été lancée pour
cette revue. Empreinte SHA-256 du certificat examiné :
`1352a39d5960144e1e65d1c8cd1fd46ce552205af13e6200c1cc7c3417d9acbd`.
Ce rapport se trouve hors des entrées gelées de G029.

## Conservation et recompilation

Les 466 clés de `source_sha256` de G028 figurent dans G029 avec **les mêmes
466 empreintes**. Leurs 466 fichiers courants et leurs snapshots G028
correspondent aussi à ces empreintes. Les 310 entrées `builds` de G028 sont
reprises avec les mêmes empreintes de journaux et d'objets `.olean` ; le
script `verify.py` contrôle en plus les objets courants et archivés avant
et après le nouveau rejeu. J'ai recoupé séparément les 4976 fichiers
historiques protégés par `baseline_sha256.json` : 4976 concordent. Sept
fichiers documentaires/registre sont exclus de ce dernier ensemble pour la
synchronisation autorisée ; les six artefacts manuscrits nommés dans
`baseline.json` sont contrôlés séparément. Le registre est comparé à
`registry_before.json` pendant le rejeu, avant finalisation.

G029 contient 322 modules : **310 objets préservés, non recompilés dans ce
lot**, et 12 compilations nouvelles. Les douze entrées nouvelles enregistrent
chacune la commande `lake env lean -j2 ... -o`, un code retour zéro et un
temps d'exécution ; leurs douze journaux et douze `.olean` archivés
correspondent aux empreintes du certificat. Elles comprennent onze modules
de preuve et `GeneralFollowthroughAudit`. Le rejeu les exécute
séquentiellement par `runner.run`, avec délai maximal de 540 s par commande.
La source figée a 496 entrées au total, soit les 466 de G028 et 30 entrées
propres au lot. Ces constats sont ceux des traces et artefacts G029, sans
prétendre à une seconde exécution indépendante de Lean pendant cette revue.

## Signatures, axiomes et générateurs

`generate_audit.py` utilise une liste **explicite** de onze modules de
preuve, ordonnée selon leurs imports locaux, puis extrait les déclarations
publiques commençant par `theorem` ou `lemma`. Le fichier
`GeneralFollowthroughAudit.lean` figé contient exactement 156 couples
`#check @…` / `#print axioms …`, dans le même ordre, sans doublon. Son
journal contient 156 réponses ; les seuls axiomes imprimés sont
`Classical.choice`, `Quot.sound` et `propext`. Les 1864 déclarations
antérieures conservent leurs audits G028 ; le total G029 est 2020. Une
inspection textuelle des onze sources ne révèle aucune autre déclaration
publique `theorem`/`lemma` omise par le motif du générateur ; ses théorèmes
`private` et ses définitions ne sont toutefois **pas** dans les 156 audits
nommés. Leur compilation et la recherche textuelle de trous restent des
contrôles distincts. Le statut « 156 théorèmes publics audités » est exact ;
« toutes les déclarations nouvelles auditées » serait trop large.

Les 36 contrôles de génération enregistrés ont code retour zéro et 36
journaux dont les empreintes concordent. Le générateur historique
`generate_general_pb_return_audit.py` courant et son snapshot G028 ont
l'empreinte identique
`7d1cca734a7dc4317b669e5139ed3d5f5c3095d6255188a5e1e5e454bbc6815f`.
G029 exécute **le fichier archivé** avec `--check` ; comme ce programme
calcule sa racine à partir de son propre emplacement, il contrôle les
sources et l'audit archivés de G028, non le répertoire Lean courant élargi.
Son journal rapporte 20 modules / 176 théorèmes historiques. Le nouveau
générateur contrôle séparément les onze modules / 156 théorèmes de ce lot.
La formulation « ancien générateur vérifié contre son snapshot » respecte
donc exactement ce qui a été fait ; elle ne signifie pas que le générateur
historique est relancé sur l'arbre courant.

La tentative préliminaire `preflight001` est conservée dans la session,
avec source, journal et JSON. Elle a échoué **avant** création d'un dossier
de rejeu : le glob initial des essais capturait aussi
`development_attempt_manifest.json`, puis cherchait sa clé `module`.
Le motif corrigé dans `verify.py` est `*_attempt_[0-9]*.json`. Le certificat
G029 suit ce correctif et archive 109 essais de développement, dont 47
échecs ou expirations, avec 327 fichiers source/journal/JSON.

## Limites des contrôles

Je ne relève pas de défaut bloquant dans la provenance examinée. Deux
limites de portée méritent de rester explicites :

1. `verify.py --check` revérifie les ensembles de modules et d'axiomes, les
   sources, journaux et objets, mais ne recalcule pas directement tous les
   champs narratifs du JSON (`freshly_recompiled_modules`,
   `new_audited_declarations`, la liste exacte des 36 commandes de
   génération, ou la mention du générateur historique). Je les ai recoupés
   contre le code du rejeu et les artefacts pour ce rapport. Un futur
   durcissement pourrait les asserter aussi dans `check()`.
2. Le certificat hérite des 310 objets déjà certifiés par G028 ; il ne
   prétend pas les recompiler dans G029. Le contrôle d'axiomes vise les
   théorèmes/lemmes publics extraits par le générateur, pas chaque définition
   ou lemme privé. L'audit d'antériorité et les obligations scientifiques
   laissées ouvertes dans `scope.json` restent hors de cette validation
   de compilation.

Conclusion de revue : les compteurs **466 / 310 / 12 / 156** et la
provenance du générateur historique sont étayés par les artefacts G029,
avec les limites précédentes et sans nouveau rejeu de ma part.
