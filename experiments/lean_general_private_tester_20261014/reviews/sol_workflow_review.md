# Revue statique complémentaire Sol Max — workflow G043

Date : 14 octobre 2026. Aucun point d’entrée des trois scripts n’a été
exécuté, aucun script relu n’a été importé et aucune preuve n’a été modifiée.
La syntaxe des trois sources a été validée par `ast.parse` uniquement.
Le scope et l’inventaire n’étaient pas encore gelés lors de cette revue.

Les versions relues sont archivées séparément dans ce dossier sous
`sol_workflow_analyzed_generate_audit.py`, `sol_workflow_analyzed_verify.py`
et `sol_workflow_analyzed_integrate.py`. Le reçu
`sol_workflow_review_evidence.json` fixe leurs SHA-256 et les faits lus dans
le certificat G042. Ces copies conservent les versions initiales même si
le root corrige ensuite les sources actives.

## Défauts à traiter avant le gel

### SOL-WF-01 — P1 : mauvais chemin de note dans le reçu final

Version relue de `integrate.py`, lignes 138–139. Le champ `session_notes`
pointe sur `experiments/lean_general_causal_robustness_20261014/notes/session.md`,
mais `session_notes_sha256` est calculé sur `HERE/notes/session.md`, donc
sur le nouveau lot. Le reçu associerait un chemin ancien à l’empreinte
d’un autre fichier. Le prochain vérificateur, suivant le garde-fou actuel
`sha(file(final['session_notes'])) == final['session_notes_sha256']`,
rejetterait cette chaîne, et la note G043 ne serait pas désignée correctement.

Correction requise : faire désigner le nouveau lot par les deux champs.
Le root a confirmé ce défaut et annoncé sa correction pendant la revue ;
la présente observation porte sur la copie initiale archivée, pas sur une
validation de la source corrigée.

### SOL-WF-02 — P2 : écrasement des scopes historiques déjà imbriqués

Version relue de `verify.py`, lignes 338–340. `report = dict(prior)` conserve
d’abord `prior['preserved_prior_scopes']`, mais l’affectation suivante le
remplace par les seuls champs top-level dont le nom finit par `_scope`.
Le G042 effectif contient 33 scopes dans `preserved_prior_scopes`, et un seul
scope top-level : `general_causal_robustness_scope`. La construction G043
ne garderait donc que ce dernier dans son champ de scopes préservés.

Les certificats historiques restent présents et protégés par leurs hashes :
ce défaut ne détruit pas leurs octets. Il supprime cependant 33 scopes de
la métadonnée cumulative G043, sans qu’aucun invariant de `check_artifacts`
détecte cette perte.

Correction requise : fusionner le dictionnaire déjà imbriqué avec les
scopes top-level déplacés, en refusant tout conflit de clé divergent ;
faire contrôler cette fusion exacte par le vérificateur hors ligne.

### SOL-WF-03 — P2 : comptes publiés insuffisamment reliés au certificat

Version relue de `verify.py`, lignes 258–264, et `integrate.py`, lignes 24–25,
76–82 et 133–135. Le vérificateur calcule les comptes de modules et de
théorèmes depuis l’inventaire, mais ne fixe pas explicitement les valeurs
attendues 8 nouveaux modules de preuve et 71 théorèmes. L’intégrateur écrit
ensuite en dur 487/3137/71/9/50. La revue globale doit déclarer ces mêmes
chiffres, mais `evidence()` ne compare pas ces chiffres déclarés aux champs
effectifs de `r`. Le total de 36 déclarations non théorèmes est lui aussi
écrit en dur sans contrôle contre un inventaire non théorèmes dans ces
trois scripts.

Aucune erreur de compte actuel n’a été constatée : les sources et la revue
de recherche disponibles annoncent bien 8 modules et 71 théorèmes. Le
défaut concerne l’invariant qui devra empêcher une divergence ultérieure
entre certificat, revue, registre et documents.

Correction requise : contrôler explicitement les comptes finaux attendus
dans `check_artifacts`, comparer `review['counts']` aux champs effectivement
vérifiés de `r`, et contrôler le compte non théorèmes depuis l’inventaire
final. Dériver les champs d’intégration du certificat ainsi vérifié évite
une seconde source de vérité.

## Garde-fous présents et cohérents dans les versions relues

- La préservation fixe les hashes de `baseline.json`, du certificat G042,
  de son reçu final et du snapshot de registre 262/44. Les 1986 inputs,
  478 objets actifs et archivés, logs et 49 contrôles G042 sont protégés.
- Le seul helper de l’ancien vérificateur invoqué est
  `preservation(check_registry=False)`. Aucun ancien `verify.py --check`
  n’est lancé. Les 49 commandes héritées sont des contrôles de génération,
  auxquels s’ajoute le contrôle du nouvel audit pour atteindre 50.
- Les 4976 fichiers historiques sont encore contrôlés par le helper
  historique épinglé ; le commit et les neuf dépendances restent fixés.
- Les inputs de scope ne peuvent remplacer un input G042 par une autre
  empreinte. Les sources, rapports de compilations propres, snapshots et
  logs sont contrôlés ; l’ensemble des fichiers d’essais de développement
  est comparé exhaustivement au manifeste et à l’ensemble gelé.
- Le générateur repart du parseur historique épinglé, reconstruit tous les
  noms de théorèmes, vérifie les hashes et l’ordre des imports, puis produit
  un `#check` et un `#print axioms` pour chaque théorème. Son mode `--check`
  ne réécrit pas l’audit et le mode de génération refuse une source existante.
- Les nouveaux modules et l’audit sont rejoués dans l’ordre après une
  comparaison exacte de l’ensemble des sources Lean. Aucun ancien objet
  n’est recompilé ; les 478 objets et logs acquis sont copiés et vérifiés.
- L’audit des axiomes est reconstruit depuis tous les logs, comparé à la
  carte enregistrée, sans doublon et avec seulement `propext`,
  `Classical.choice` et `Quot.sound`. Les anciens axiomes sont comparés
  exactement et les diagnostics `warning:`/`error:` sont refusés.
- Le rejeu conserve des dossiers d’essai distincts avant renommage final,
  impose 540 s au plus par commande, deux threads Lean, une compilation
  séquentielle et un délai global SIGALRM de 590 s. Le verrou partagé
  reste à prendre par la commande appelante, comme pour les compilations
  de développement.
- La séparation pré/post-certificat évite le cycle principal : la revue
  globale indépendante n’est pas requise dans les inputs pré-certificat,
  puis l’intégration la vérifie avant toute mutation de registre. Le
  contrôle final utilise `preservation(False)` et `check_artifacts`, sans
  tenter de rejouer le `--check` pré-registre après mutation du registre.
- L’intégration contrôle les quatre documents d’état contre G042 avant
  insertion, sauvegarde les octets antérieurs, préserve le README du
  manuscrit et limite les modifications d’affirmations à `FCL-073/075`.
  Le contrôle final vérifie ces deltas, les anciens jalons et le registre
  262/45. Il ne ferme ni l’objectif intégral ni la nouveauté externe.

## Points à verrouiller dans l’assemblage du scope encore absent

Ces points ne sont pas des omissions constatées d’un scope existant,
puisque `prepare_scope` est une tâche séparée du root.

1. La liste obligatoire de `scope_inputs()` est un minimum. Elle ne force
   pas elle-même l’inclusion de toutes les notes de sous-agents, revues
   Sol, revues de source et reçus physiques. Le scope assemblé doit geler
   tous ces éléments pré-certificat, dont les nouvelles copies de scripts
   de cette revue, avec des exclusions explicites pour la note de session
   finale et les artefacts post-certificat.
2. Les futurs `verification.json`, revue globale, `integration.json` et
   `final_integrity.json` ne doivent pas être requis comme inputs du
   certificat qu’ils dépendent de vérifier. Le scope doit être gelé après
   les corrections et la revue indépendante des scripts, puis avant le rejeu.
3. Les comptes des instances, structures, définitions et abréviations
   compilées doivent préciser la convention conduisant au total 36.
4. Le contrôle hors ligne vérifie davantage les octets des nouveaux builds
   que leur métadonnée : il n’impose pas actuellement la commande Lean
   exacte, `timeout_seconds ≤ 540`, ni les threads et durées annoncés dans
   chaque nouveau rapport. Les commandes réellement exécutées sont fixes
   dans le script relu. Vérifier également ces métadonnées serait un
   renforcement utile avant gel, sans nouvelle compilation requise.

Avis sur les versions initiales : ne pas les geler sans correction de
SOL-WF-01 et traitement de SOL-WF-02/03. Aucun rejeu, aucune intégration
et aucune mutation de registre n’ont été effectués par cette revue.
Les sources Lean Product et Terminal restent compilées et inchangées.

## Addendum : corrections du root relues

Les différences des trois scripts actifs ont été relues contre les copies
initiales, puis leur syntaxe a été revérifiée sans import ou exécution.
Versions corrigées archivées sous `sol_workflow_corrected_*.py` et reçu
`sol_workflow_recheck.json`.

- `generate_audit.py` est inchangé, SHA-256
  `7034003bab9e43d1fcb95acf534dcf888238bb3b8b1b2db69a7913ff49f142a6`.
- `verify.py`, SHA-256
  `657556b3604c241e65d7eaacf86288f7f1c98d2d4f7647bc5be12418519adcf1`,
  fusionne désormais les scopes historiques déjà imbriqués avec le scope
  top-level G042, refuse les conflits divergents et impose la même fusion
  dans `check_artifacts`. Il fixe huit modules, 71 théorèmes et 36
  déclarations non théorèmes dans l’inventaire, avec accord du scope.
- `integrate.py`, SHA-256
  `6086c89cd1238d1fccd5b17c1b3e99c1cb892cd37c562449a6a3f3a1245cf863`,
  désigne la note de session G043, compare les comptes de la revue aux
  comptes réels du certificat puis aux valeurs attendues et contrôle le
  total non théorèmes de l’inventaire.

SOL-WF-01, SOL-WF-02 et SOL-WF-03 sont résolus dans ces versions. Aucun
défaut bloquant supplémentaire n’a été trouvé. Les points d’assemblage du
scope et de contrôle additionnel des métadonnées restent ceux décrits
plus haut ; ils ne constituent pas de nouveaux échecs observés.
Le scope/inventaire final et la revue Luna des scripts demeurent à
effectuer par le root. Les empreintes des sources Lean Product et Terminal
ont été recontrôlées et restent celles de leurs compilations propres.
