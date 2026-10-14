# Workflow local des deux PDF de revue 0.1

Ce lot prépare seulement la compilation et sa certification. Aucun PDF n'a été
compilé ni installé par cette préparation. Les sources visées sont
`manuscripts/lab_review/main_v0_1.tex` et
`manuscripts/lab_review/supplement_v0_1.tex`, chacune en un seul fichier TeX.
Les deux PDF sont des artefacts locaux de revue scientifique anonyme en
anglais ; aucune soumission ou publication externe n'est autorisée. Les fichiers
du workflow antérieur en français sont conservés sous
`history/workflow_french/` avant cette adaptation.

## Release interne à écrire après achèvement des sources et de Claude

`experiments/lab_scientific_review_20261014/root_release.json` doit avoir les
champs suivants ; tous les chemins sont relatifs à la racine du dépôt et toutes
les empreintes sont SHA-256 hexadécimales exactes.

```json
{
  "status": "ROOT_RELEASE_LAB_REVIEW_0_1",
  "language": "en",
  "baseline_sha256": "a8b95c09c85ef5c71591203bdc1e3f5efef1e32add4c24e7f9ddee859efcc1a4",
  "math_validation_sha256": "3443bcc7bd2ea2a109035a1a2c6e7685c88d029624682d29d16293d4ac55644b",
  "prior_verification_sha256": "cfeb55c3a63647999908c41e63337b4ceda792879515e49b23d74e4525a45a52",
  "prior_final_integrity_sha256": "e0fe40be41eb2a63b828ed35810412697147509b5b6f2f661f950b8e1f18c0fb",
  "prior_goal_receipt_sha256": "8b9df725df5d8c82231043085e10087aa47c7bf4b8fa342343feb10fe4a343dd",
  "sources": {
    "main": {"path": "manuscripts/lab_review/main_v0_1.tex", "sha256": "..."},
    "supplement": {"path": "manuscripts/lab_review/supplement_v0_1.tex", "sha256": "..."}
  },
  "catalogue": "experiments/lab_scientific_review_20261014/scope/inventory_sol.json",
  "catalogue_sha256": "...",
  "claude_manifest": "experiments/lab_scientific_review_20261014/claude_consultation_manifest.json",
  "claude_manifest_sha256": "...",
  "evidence_sha256": {"chemin_relatif_artefact_immuable": "sha256"},
  "workflow_scripts_sha256": {"chemin_relatif_des_quatre_fichiers_de_ce_workflow": "sha256"},
  "allow_candidate_render": true,
  "allow_installation": true,
  "new_mathematical_claims_authorized": false,
  "external_publication": false
}
```

`evidence_sha256` doit comprendre au minimum le certificat
`examples/certificate.json`, `catalogue_english.json`, le rapport
`source_validation_english.json` (statut
`PASS_ENGLISH_REVIEW_SOURCE_VALIDATION`, `language: "en"`, empreintes des deux
sources finales, 262 affirmations, 10 familles, 18 énoncés, 17 preuves et 219
identifiants Lean), le catalogue de correspondance des 262 FCL,
le manifeste Claude et les quatre fichiers qu'il désigne. Le champ
`catalogue` vaut `scope/inventory_sol.json`, conservé avec ses 262 entrées.
`workflow_scripts_sha256` comprend exactement
`common.py`, `compile_wsl.py`, `verify_pdf.py` et cette note.
Épingler en outre `finalization.py`, `catalogue.json`, les deux nouveaux
audits primaires et `reviews/claude_scientific_review.json` dans
`evidence_sha256` avant la release ; le certificat PDF inclura alors leurs
empreintes. Le champ `catalogue` de la release désigne
`scope/inventory_sol.json` (structure `claims`) ; `catalogue.json` apporte
la présentation en dix familles (structure `entries`).

Le manifeste Claude est un JSON avec
`consultation_status: "TERMINAL_OK"` et les quatre paires chemin/empreinte
`terminal_run`/`terminal_run_sha256`,
`prompt_authorization`/`prompt_authorization_sha256`,
`editorial_response`/`editorial_response_sha256`,
`accepted_root_review`/`accepted_root_review_sha256`.
Le reçu `terminal_run` doit lui-même porter `status: "TERMINAL_OK"`,
`tools_enabled: false` et `automatic_relaunch: false`. Le manifeste ne peut
pas remplacer un processus Claude encore en cours ou expiré. Les champs de
release `allow_*` sont des décisions internes sur un résultat concret, pas une
autorisation de publication. Les deux peuvent être vrais dès la release ; les
revues restent obligatoires avant installation.

## Contrat structural et commandes

Le contrôle des sources interprète les **commandes LaTeX comme un AST lexical**
(commentaires et environnements verbatim écartés, groupes `{}` imbriqués
parcourus). Il n'infère pas les affirmations depuis une occurrence brute dans
une chaîne. Le main contient `\title{...}`, `\maketitle` et des titres de
section portant « application », « profile » et « contract ». L'auteur est
absent, vide ou « Anonyme »/« Anonymous » ; le champ auteur des métadonnées
PDF doit également rester anonyme. Le supplément
contient exactement une occurrence structurée par identifiant `FCL-001` à
`FCL-262`, et exactement une par identifiant Lean déjà audité dans le PDF
0.19 (219 noms), sous `\path{...}`, `\texttt{...}` ou `\claimtag{...}`. Pour
les noms Lean, `\path{DegreeSix....}` est recommandé. Les macros
`\input`, `\include`, `\subfile`, `\bibliography`, `\addbibresource` et
`\includegraphics` sont exclues afin de conserver la source monolithique.
Les labels doivent être distincts et toute référence locale pointer vers un
label de la même source. Ce parseur ne prouve pas la sémantique de TeX.

Après écriture de la release, depuis la racine du dépôt sous WSL2 :

```bash
python3 -B experiments/lab_scientific_review_20261014/compile_wsl.py validation_044
python3 -B experiments/lab_scientific_review_20261014/verify_pdf.py validation_044 --candidate-check
python3 -B experiments/lab_scientific_review_20261014/verify_pdf.py validation_044 --review-pages
```

Le rendu utilise l'exécutable Tectonic 0.17.0 et le cache local déjà épinglés,
`--untrusted --only-cached`, sans shell escape. Il snapshotte les deux sources
avant le premier processus, compile main puis supplément, une tentative par
document et par lancement, 540 secondes maximum chacune et 590 secondes
pour l'ensemble. Une défaillance arrête la séquence et garde source, commande,
console, log TeX, PDF éventuel, résultat et traceback ; aucun réessai
automatique. Un `render.lock` évite deux rendus simultanés.

Le contrôle du candidat exige, séparément pour chaque PDF, zéro nouveau
overfull (ici zéro avertissement total), zéro glyphe manquant, zéro référence
ou citation indéfinie, zéro label dupliqué et zéro erreur TeX fatale. Après
extraction Unicode NFKC, il vérifie du texte sur chaque page, aucun segment
hors page, les 262 tags FCL et 219 noms Lean dans le supplément, et les mots
du contrat éditorial anglais « application », « profile », « contract » dans
le main. Les minima 10 pages (main) et 45 pages
(supplément) sont des seuils de couverture de ce livrable, non des preuves
scientifiques ; les 45 pages correspondent au PDF 0.19 archivé. Les 219
identifiants sont la liste exacte de sa vérification, les 262 tags celle du
registre figé. L'export visuel crée une image pour **chaque** page des deux
documents.

## Revues visuelles et certificat

Deux fichiers séparés sont attendus avant installation :
`reviews/root_visual_review.json` et `reviews/luna_visual_review.json`,
statuts respectifs `PASS_LAB_REVIEW_VISUAL_ROOT` et
`PASS_LAB_REVIEW_VISUAL_LUNA`. Schéma minimal commun :

```json
{
  "status": "PASS_LAB_REVIEW_VISUAL_ROOT",
  "reviewer": "root",
  "independent": false,
  "blocking_findings": [],
  "external_publication": false,
  "documents": {
    "main": {
      "source_snapshot": ".../attempt001/main/main_v0_1.tex",
      "source_sha256": "...",
      "candidate_pdf": ".../attempt001/main/main_v0_1.pdf",
      "pdf_sha256": "...",
      "candidate_check_sha256": "...",
      "visual_preflight": ".../visual_attempt001/visual_preflight.json",
      "visual_preflight_sha256": "...",
      "reviewed_pages": [1],
      "contact_manifest": ".../reviews/root_contacts.json",
      "contact_manifest_sha256": "...",
      "full_resolution_pages": [1],
      "review_note": ".../reviews/root_main.md",
      "review_note_sha256": "..."
    },
    "supplement": {"mêmes_champs": "..."}
  }
}
```

Dans les vrais fichiers, `reviewed_pages` est **la liste complète** exportée
pour le document et les deux objets `documents` ont tous les champs. Le
`contact_manifest` référence, pour chaque document, les planches de contact
qui couvrent toutes les pages dans l'ordre et leurs empreintes ; les pages
indiquées dans `full_resolution_pages` ont été revues en pleine résolution.
Les notes de revue indiquent aussi la fidélité au TeX anglais : ordre et
lisibilité des quatre figures dans le main, formules, hypothèses, renvois,
langue des titres et des légendes, index des 262 affirmations et des 219
identifiants dans le supplément. Les planches établissent une revue de mise
en page de toutes les pages, pas une relecture mot à mot de chaque passage.
Luna
utilise `reviewer: "luna"` et `independent: true`. Le précontrôle visuel
lie les deux sources, PDF, empreinte du contrôle candidat et empreintes de
toutes les images. Chaque revue doit pointer vers ce précontrôle et des notes
non vides. La vérification accepte un précontrôle visuel commun aux deux
relecteurs ou deux exports distincts, chacun lié aux mêmes candidats.

Ensuite seulement :

```bash
python3 -B experiments/lab_scientific_review_20261014/verify_pdf.py validation_044 --install
python3 -B experiments/lab_scientific_review_20261014/verify_pdf.py validation_044 --check-installed
```

L'installation copie les deux PDF dans `manuscripts/lab_review/` et écrit un
unique `verification.json` contenant les deux enregistrements de brouillon
et les deux enregistrements de sortie à **ajouter ultérieurement** au registre,
versions `0.1-review-main` et `0.1-review-supplement`. Le reçu porte aussi
`language: "en"` et lie le rapport de validation des sources anglaises par
empreinte. Le workflow n'effectue
pas cet ajout, ne modifie pas les documents d'état, et ne finalise pas le goal.
Le certificat épingle les sources et PDF archivés, tous les fichiers de
tentative, les revues, images, preuves et reçus 0.19/G044 nécessaires. Le
fichier `verification.json` et `render.lock` sont exclus de leur propre table
d'empreintes. Le futur `--check-installed` contrôle les archives sans exiger
que les documents d'état, le registre actif ou les sources de travail gardent
leur contenu du jour d'installation.

## Intégration documentaire, après les deux PDF installés

`finalization.py` prépare un ajout strictement append-only de deux brouillons
et deux sorties au registre : 19/18 deviennent 21/20, tandis que les 262
affirmations et 46 vérifications formelles restent identiques. Il ajoute un
petit jalon à `README.md`, `STATE.md`, `RESEARCH_QUESTION.md` et
`formal/degree_six/README.md`, puis crée
`manuscripts/lab_review/README.md` en anglais. Les quatre jalons des documents
actifs restent des comptes rendus en français, mais indiquent expressément
que l'article et le supplément PDF sont en anglais et que le main comprend
quatre figures vectorielles. Le README historique
`manuscripts/degree_six/README.md` est vérifié et archivé, **sans
modification**, car il figure aussi dans les 42 manuscrits gelés de la
baseline. Les quatre corps antérieurs et le registre avant mutation sont
copiés dans `finalization_baseline/` avant remplacement.

```bash
python3 -B experiments/lab_scientific_review_20261014/finalization.py --check
python3 -B experiments/lab_scientific_review_20261014/finalization.py --integrate
python3 -B experiments/lab_scientific_review_20261014/finalization.py --final-check
```

`--check` et `--final-check` sont en lecture seule ; un second `--integrate`
sur un reçu final déjà valide ne réécrit ni registre ni documents. Le
`final_integrity.json` lie les empreintes avant/après, les sauvegardes, les
sources et PDF archivés, les 125 artefacts 0.19, les 42 manuscrits
historiques et G044. Les contrôles anciens qui exigeaient la stricte
égalité des documents/du registre avec leur état avant insertion ne sont
pas relancés après cette insertion ; le contrôle de préservation 0.19
épingle encore physiquement les autres archives. Le finaliseur construit
une liste explicite d'artefacts stables : aucun fichier de stdout ouvert,
temporaire ou `render.lock` ne participe au hachage. Aucune mise à jour du
goal, formalisation Lean, publication ou contact externe n'est effectuée.
