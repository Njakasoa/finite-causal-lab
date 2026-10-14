# Workflow local du manuscrit 0.19 — Sol Max

Date : 14 octobre 2026. Fichiers créés : `common.py`, `compile_wsl.py`,
`verify.py` et la présente note. Aucun manuscrit, brouillon, document
d’état, registre ou goal n’a été modifié par cette tâche. Aucun point
d’entrée, helper de préservation, rendu ou installation n’a été exécuté.
Les trois scripts ont passé uniquement une analyse de syntaxe `ast.parse`.
Ils restent non gelés jusqu’à leur revue indépendante.

Empreintes de la version remise :

- `common.py` : `d1d783a42cd834c3742dbf99348ba29619f0dab4a51d0154c0071f9ab7467a64` ;
- `compile_wsl.py` : `2f0b3d9c91f20a3d6418511b59ca4534b16067504b9a7f73f0ccb555aa8f450d` ;
- `verify.py` : `a234c64bbf1a7d440ccbc4ea12fce43b994d271ed4f587e71a9624eaad842cfc`.

## Préservation

`common.preservation(check_documents=True, check_registry=True)` épingle le
baseline `3557e197f321d5c56868d0e48957307effb67e4651ca04709d6743a6d6c38447`,
le certificat G044 `3443bcc7bd2ea2a109035a1a2c6e7685c88d029624682d29d16293d4ac55644b`
et son reçu final `f243b3633b4114a671a3a513ab4a69f3c9f139bbef6aa1dd2ce3a05ed20f160c`.
Le helper G044 est vérifié contre le hash de ses sources certifiées avant
son seul appel `preservation(check_registry=False)` ; aucun ancien
vérificateur strict `--check` n’est lancé.

Les recoupements portent sur les 2150 inputs G044 actifs et archivés,
489 objets actifs et archivés, leurs logs, les 51 logs de génération,
les artefacts post-validation et sauvegardes d’intégration G044, le commit
et les neuf dépendances. Les deux reçus du goal précédent restent épinglés.
Sont aussi contrôlés les 39 fichiers manuscrits préexistants, les 67
artefacts de certification 0.18, les 32 pièces manuscrites historiques
et leurs 254 artefacts de vérification. Source/PDF 0.18 et ses 196
identifiants sont préservés ; ses 43 pages restent la borne minimale.

Le snapshot de registre est fixé à
`3f7a762a8ab29aeceeb68b99a03abf08d6f3c4cfa0dbb93c81f4466fa16ebfc0`,
avec 262 affirmations, 46 jalons, 18 brouillons et 17 sorties.
Les cinq documents d’état et le registre actif sont contrôlés avant rendu
et installation. Après l’intégration scientifique gérée par le root,
`--check-installed` utilise la préservation physique avec les deux contrôles
de documents/registre actifs désactivés ; leurs snapshots et tous les
anciens artefacts restent vérifiés.

## Source et mapping Lean

`lean_identifier_map.json` a le statut
`ROOT_ACCEPTED_G044_MANUSCRIPT_019_LEAN_MAP` et une liste ordonnée
`new_declarations`. Chaque entrée contient :

```json
{
  "name": "DegreeSix.Namespace.public_theorem",
  "module": "DegreeSix.ModuleName",
  "source_sha256": "SHA-256 du fichier Lean certifié",
  "signature_sha256": "SHA-256 de la signature normalisée retournée par lean_signature"
}
```

Le module peut aussi être fourni sans le préfixe `DegreeSix.`.
`common.lean_signature(name,module)` retrouve le namespace et l’en-tête
effectifs du théorème/lemme dans la source G044 épinglée ; le parseur de
commentaires G041 est lui-même épinglé. La signature s’arrête à l’affectation
extérieure de preuve, en ignorant les affectations de binders et chaînes,
puis seul l’espacement est normalisé. Le hash se calcule avec
`common.text_sha(common.lean_signature(name,module))`.

Tous les identifiants doivent figurer dans la vraie carte des axiomes G044,
avec seulement les trois axiomes logiques admis. Les nouveaux identifiants
sont uniques et disjoints des 196 anciens ; leurs occurrences `\path{...}`
dans la source doivent suivre exactement l’ordre du mapping. Les 196
anciens restent uniques et dans leur ordre d’origine.

À la demande du root, le nouveau texte comporte quatre propositions et
quatre preuves reformulant des résultats déjà compilés. Elles sont
distinguées d’une nouvelle avancée de recherche. `protected_parts(source,
original=False)` exige donc 18 énoncés/17 preuves ; avec `original=True`,
il exige les 14/13 anciens. Les 27 anciens environnements doivent être
un préfixe littéralement identique de la nouvelle liste, et la bibliographie
de 15 références reste exactement identique. `source_check(path)` retourne
les compteurs séparés :

- `preserved_original_statements=14`, `preserved_original_proofs=13` ;
- `restated_compiled_statements=4`, `restated_compiled_proofs=4` ;
- `mathematical_statements=18`, `proofs=17`, `bibliographic_entries=15`.

Les labels doivent être uniques, les références TeX résolubles, et les
caractères de remplacement et échappements anormaux sont refusés.

## Release interne et consultation éditoriale

`root_release.json` contient les champs suivants :

```text
status = ROOT_RELEASE_G044_MANUSCRIPT_019
accepted_global_validation = true
baseline_sha256
lean_validation / lean_validation_sha256
reviewed_draft / reviewed_draft_sha256
lean_identifier_map / lean_identifier_map_sha256
claude_editorial_manifest / claude_editorial_manifest_sha256
target_source / target_source_sha256
workflow_scripts_sha256 = les trois scripts common/compile_wsl/verify
allow_candidate_render / allow_installation
new_mathematical_claims_authorized = false
external_publication = false
```

Les chemins sont relatifs au dépôt et ne peuvent en sortir. Les seuls
booléens d’action sont des gates automatiques internes, sans nouvelle
demande d’autorisation utilisateur. `release_identity()` conserve les
pins scientifiques et éditoriaux ; les deux flags d’action peuvent changer
entre rendu et installation sans modifier cette identité.

Le manifeste éditorial lié au release exige :

```text
consultation_status = TERMINAL_OK
terminal_run / terminal_run_sha256   (JSON avec status = TERMINAL_OK)
editorial_response / editorial_response_sha256
accepted_root_review / accepted_root_review_sha256
files_sha256 = tous fichiers archivés de consultation à préserver
```

Un refus préalable d’auto-review ou un appel encore `RUNNING` ne vaut pas
une consultation achevée. Le root a annoncé ensuite l’autorisation du
prompt précis, l’unique exécution et son achèvement ; cette tâche n’a ni
contacté Claude ni relancé le processus. La revue root non vide et les
résultats effectifs sont vérifiés par leurs hashes au moment du release.
Le brouillon et les fichiers de consultation hors de ce lot sont inclus
dans les hashes du futur certificat manuscrit.

## Rendu et archivage

Le Tectonic préexistant est fixé à 0.17.0 et au hash
`a98aa59ad5c1df39a6c9e56cbfc5088f2b11d6c179c0130b97998e4bd46a46da`.
Le JSON de toolchain historique est épinglé. Le rendu doit être sous WSL2,
avec `--untrusted --only-cached --keep-logs` et les trois variables de
cache historiques ; aucun téléchargement ou installation n’est effectué.

Un verrou non bloquant empêche deux rendus simultanés. Toute tentative
inachevée est examinée avant relance. Chaque commande réelle a son dossier
`attemptNNN` avec source, release, mapping, manifeste éditorial, commande,
console, log TeX, PDF éventuel, résultat et erreurs éventuelles. Le timeout
Tectonic est au plus 540 s et un délai global de 590 s inclut les vérifications.
Les timeouts tuent le groupe du processus avant de conserver le résultat.
Un résultat ou une erreur antérieurs ne sont pas écrasés.

## PDF et revues visuelles

PyMuPDF est déjà présent dans l’environnement et n’est importé qu’au
moment d’une opération PDF. Le texte extrait est normalisé NFKC, puis les
espaces sont retirés pour contrôler tous les identifiants ; les ligatures
`fi` ne provoquent donc plus le faux échec du pipeline 0.18. Sont contrôlés
les pages non vides, au moins 43 pages, les marqueurs G042/G043/G044 et
FCL-073/075, les caractères manquants, références non résolues et spans
hors page. Les occurrences d’overfull de la dernière passe TeX doivent
être incluses dans celles du dernier log 0.18 ; les reruns console ne
multiplient pas artificiellement ce compteur.

`pdf_preflight.json` est immuable pour un candidat donné. L’export crée
un dossier `visual_attemptNNN` sans changer les octets du PDF. Par défaut
toutes les pages sont exportées ; une sélection explicite doit couvrir
les pages nouvelles détectées par les identifiants et leurs voisines,
ainsi que la première et la dernière page.

Les deux revues sont `root_visual_review.json` et `luna_visual_review.json` :

```text
status = PASS_MANUSCRIPT_019_ROOT_VISUAL_REVIEW ou PASS_MANUSCRIPT_019_LUNA_VISUAL_REVIEW
reviewer, blocking_findings = [], root_accepted = true
independent = true pour Luna
source_sha256, pdf_sha256, candidate_check_sha256
review_note / review_note_sha256
visual_preflight / visual_preflight_sha256
reviewed_pages
```

Les pages revues doivent être présentes dans l’export hashé et couvrir
toutes les pages requises du candidat. Les deux revues concernent le même
source/PDF/candidat et des images inchangées. Les erreurs de vérification
sont archivées à part ; elles ne remplacent pas un check de candidat réussi.

## CLI prévue — non exécutée par cette préparation

```text
python3 -B experiments/manuscript_general_robustness_d6_sync_20261014/compile_wsl.py validation_044
python3 -B experiments/manuscript_general_robustness_d6_sync_20261014/verify.py validation_044 --candidate-check --attempt attempt001
python3 -B experiments/manuscript_general_robustness_d6_sync_20261014/verify.py validation_044 --review-pages --attempt attempt001
python3 -B experiments/manuscript_general_robustness_d6_sync_20261014/verify.py validation_044 --install --attempt attempt001
python3 -B experiments/manuscript_general_robustness_d6_sync_20261014/verify.py validation_044 --check-installed
```

`--pages` peut compléter `--review-pages`. L’installation locale ne copie
que le PDF vérifié vers `main_v0_19.pdf` et refuse de remplacer un PDF
différent. Le certificat est écrit une fois, avec les compteurs séparés,
la provenance de consultation, les snapshots, les revues et les records
`registry_draft`/`registry_output` destinés à l’intégration scientifique du
root. Cette tâche ne modifie elle-même ni registre ni documents d’état.

Aucune nouvelle formalisation mathématique, nouveauté ou publication n’est
revendiquée. Restent à effectuer la revue indépendante des scripts, les
gates de release sur les fichiers réels, le rendu et les revues du candidat.
