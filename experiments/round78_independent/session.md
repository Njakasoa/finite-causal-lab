# Session IC78 — 12 octobre 2026

Base transmise : acd38bb606b58a6e8be179be823313fb96eb2eb5. Auteur : agent
independent78, Sol6.1Max demandé par la racine. Aucun appel externe, nouvel
agent, contact, commit, push ou modification d'un fichier historique.
Toutes les écritures sont dans ce dossier. La racine maintient les suivis
globaux ; ils ne sont pas modifiés ici. Une seule expérience Python à la
fois, Python standard/Fraction, alarmes individuelles540s.

Lectures : AGENTS.md ; README/STATE/RESEARCH_QUESTION et leur contrat ;
IC76 reduction/model/pencil/local_obstruction ; SG77 cp_transport_connectivity ;
catalogue_alignment64 ; COX33 ; PB75. La PD est exploitée aux frontières
effectives, sans supposer que des colonnes déclarées nulles perdent leurs
égalités d'exposition. Aucune antériorité externe n'est auditée.

## Jalons et commandes

1. Recherche analytique initiale : différences catégorielles, identité PB
   et prix doux linéaires d'IC76. Pas de nouvel énoncé de convexité ou de
   rationalité ; D6 est explicitement conservé. Passage à la compatibilité
   entière des marges avant toute recherche de potentiels.
2. `python3 -B -` avec le payload conservé dans
   `initial_fm_interrupted.py` : Fourier–Motzkin exact global, paramètres
   max_rows100000, alarme540s ; interrompu volontairement au passage de85
   pour remplacer cette découverte lente. Exit130/KeyboardInterrupt ;
   aucune sortie finale JSON générée et aucun résultat non sérialisé utilisé.
3. Diagnostic ciblé exact sur8/27/28 : `margin_targeted.json`. Les
   certificats27/28 excluent seulement hard00 et hard10,t>1. Un premier
   message avait lu l'affichage des seules contradictions comme une
   couverture complète ; correction immédiate au message suivant. Ni27
   ni28 n'est inclus dans la proposition finale.
4. `python3 -B -m experiments.round78_independent.discover_margin_certificates --output experiments/round78_independent/margin_certificates.json`
   :4.238743897993118s,664obligations,163certificats Farkas directs ; aucune
   étiquette entièrement fermée par ces seuls certificats.
5. `python3 -B -m experiments.round78_independent.finite_profile_reduction --output experiments/round78_independent/finite_profile_reduction.json --max-enumerated-bound 24`
   :18.489263062016107s,51domaines à plafond prouvé,44énumérés à ce jalon,
  26videsCP,18avecCPmarginaux,7plafonds>24conservés non encore énumérés.
   Neuf étiquettes complètes fermées, dont16/17 ensuite simplifiées
   analytiquement sans plafond ni CP.
6. Preuve analytique16/17 : α+ρS≥1 et4ρ≤1−αS donnent
  3ρ≤s(p+q). Pour s− contradiction ; pour s+,
  3b0≤r/l+1<3, donc b0<1. Elle ne requiert aucun motif dur.
7. `python3 -B -m experiments.round78_independent.tighten_finite_bounds --output experiments/round78_independent/tightened_profile_reduction.json`
   :10.529983843996888s ; exactement les7plafonds non encore énumérés sont
   traités.63/64/71 ont K6, plafond17 ; quatre autres plafonds25/27.
   Tous gardent des profilsCPmarginaux. Le total devient25listesCPfinies
   exhaustives,159pinceaux. Les échecs à trouver un K entier plus petit
   sont conservés dans `attempts` et ne constituent aucune optimalité.
8. `python3 -B -m experiments.round78_independent.check_finite_stationarity --output experiments/round78_independent/finite_stationarity.json`
   :1.5683326309954282s ;275matrices de bord PD exactement,
  275circuits de bord non nuls,43singletons rejetés,61pinceaux sans racine
   intérieure,55racines rejetées exactement(50parx−z,5parw).
   Total18étiquettes exclues conditionnellement,136restantes.

La racine demande ensuite l'arrêt de toute nouvelle recherche jusqu'à la
contre-vérification indépendante. Cette demande est appliquée. L'agent
mixed75_review reconstruit les marges, la couverture664, les51plafonds,
les25listesCP et les159pinceaux séparément dans round78_review. Aucun de
ses fichiers n'est modifié ici.

## Rejeu et statut terminal du checkpoint

Interface préparée :

    python3 -B -m experiments.round78_independent.reproduce --output FILE_OR_DIRECTORY

Un seul processus, les4étapes séquentielles, plafond total540s, environ35s
attendus d'après les quatre durées ci-dessus. Le rejeu compare tous les
records scientifiques aux sorties canoniques et vérifie le manifeste.
Statut attendu `PASS` ; NON EXECUTE ici, la racine réserve son lancement
unique à la validation globale finale.
Le dossier de sorties doit être nouveau ; une collision de journal ou
de sous-dossier d'artefacts est rejetée pour préserver les exécutions.

Distinctions :16/17preuve analytique directe ;9exclusions marges+CP ;
18exclusions totales après stationnarité exacte. Les9sont incluses dans
les18, les2dans les9 ; aucune addition abusive des compteurs.214des664
obligations sont fermées,450sans plafond trouvé restent ouvertes.
Pas de théorème H0∪H1 uniforme, pas de nouveau point-selle causal,
borne universelle32 et degré maximal certifié6 inchangés. Nouveauté
historique et formalisation compilée non établies.

## Gel après contre-revue indépendante

La revue `experiments/round78_review/initial_independent/independent_verification.json`
est PASS en28.907774999010144s. Sans importer nos modèles ni les exécutables
historiques, elle reconstruit36domaines,260ordres,7800phases,664obligations,
les163Farkas, les51plafonds et toutes les énumérations CP par gcd/CRT.
Elle reconstruit aussi l'énergie primaire8catégories et les159pinceaux,
les275bords avec circuit non nul,43singletons,61absences de racine et
55échecs de branche(50x−z,5w). Les18cartes et136restantes concordent.

Sur demande explicite de la racine, les documents, la proposition
d'affirmation et le manifeste passent au statut
`FROZEN_REVIEWED_INDEPENDENT_OBSTRUCTIONS`. Aucun code mathématique,
certificat canonique ou énoncé scientifique n'est changé après le verdict ;
aucune nouvelle expérience n'est exécutée. Les empreintes finales sont
relatives à la racine du dépôt. Le rejeu autonome reste NON EXECUTE et
sa seule exécution est laissée à la validation globale finale de la racine.


## Réouverture des seules métadonnées après le gel final du relecteur

Le préflight initial de la racine, conservé dans
`experiments/round78/integration_failure_initial/failure.json`, a détecté
un unique écart parmi les37empreintes : le premier manifeste IC78 avait
épinglé `round78_review/independent.py` avant le gel final du relecteur.
Aucun rejeu mathématique global n'avait commencé. Sur autorisation explicite
de la racine, seuls le manifeste, le terminal et cette note sont actualisés ;
les anciens manifeste et terminal sont archivés byte-identiques sous
`freeze_history/initial_manifest_6c133a447d0d/`. Leurs SHA256 restent
respectivement `6c133a447d0da721fba8ec9d93a60d3a5fbece0d82e4f0edca7db576ed3571e4`
et `1d14fc122c2719a7acfcf7cf5b53464d9b008f5c0578d9e566c4b92623619563`.

La seule modification du code du relecteur est l'ajout, après la construction
de la liste des bords et avant le zip, de :

    assert len(endpoints) == len(old['endpoints']) == len(old['endpoint_PD_minor_lists'])

Elle détecte explicitement un bord ou singleton omis. Le relecteur confirme
que masses, polynômes, portée et conclusions sont inchangés ; cette assertion
avait déjà été éprouvée par sa mutation `singleton_endpoint_omitted`.
La suppression en mémoire de cette seule ligne restitue exactement
l'ancienne empreinte `bdde89f05b39abae6f7e2e9d5008fb7d31e5b3a361ee04bb88a41023e8dc4bc1`.
Le fichier final est épinglé à
`16aab09a96d2ecb63d732866e8a519c5acfbfd100b3ad4caeeec3a1387058890`,
et son manifeste final à
`54972acfacca05af473f6e1297d055f08d3c26f415bca352dfc3805fd58508e0`.

L'ordre de gel et les références sont consignés dans `freeze_repin.json`.
Aucun code mathématique ou certificat IC78 n'est changé ; aucune expérience
n'est relancée. Le statut reste
`FROZEN_REVIEWED_INDEPENDENT_OBSTRUCTIONS`, révision de gel2, et le rejeu
IC78 reste explicitement `NOT_EXECUTED`, attendu `PASS`, réservé à la racine.
Le nouveau manifeste est écrit en dernier, après les métadonnées corrigées.
