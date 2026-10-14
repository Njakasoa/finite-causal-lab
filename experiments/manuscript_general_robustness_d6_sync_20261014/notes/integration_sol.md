# Préparation du script de finalisation 0.19-local — Sol

14 octobre 2026. Ce travail crée seulement `finalize.py` et la présente note. Le script n’a pas été exécuté. Aucun registre, document d’état, certificat, manuscrit ou goal n’est modifié par cette préparation.

Le baseline SHA-256 `3557e197f321d5c56868d0e48957307effb67e4651ca04709d6743a6d6c38447` et `registry_before.json` SHA-256 `3f7a762a8ab29aeceeb68b99a03abf08d6f3c4cfa0dbb93c81f4466fa16ebfc0` sont requis. Le certificat installé doit avoir le statut `PASS_WSL_MANUSCRIPT_V0_19_ROBUSTNESS_D6_SYNC`. `common.preservation(check_documents=False, check_registry=False)` contrôle physiquement G044 et tous les anciens manuscrits avant et après les mutations autorisées, sans relancer les anciens contrôles stricts incompatibles avec le nouveau registre documentaire.

La source réelle est contrôlée par `common.source_check` : signatures Lean compilées et empreintes G044, ancien préfixe littéral de 14 énoncés et 13 preuves, 15 références, anciens 196 identifiants dans leur ordre. Le compte final confirmé par le parent est 23 identifiants nouveaux, soit 219 au total ; 21/217 était une prévision remplacée. Les quatre énoncés et quatre preuves ajoutés sont des reformulations de résultats déjà compilés, total 18/17. Le PDF est contrôlé physiquement par son empreinte certifiée ; le nombre de pages vient de la vérification installée, sans nouveau rendu.

Lectures : état courant README/STATE/RESEARCH_QUESTION, README formel et manuscrit, baseline/registre, fonctions `common.py` et certificat défini par `verify.py`, revue du delta et rédaction réelle de `new_sections_draft.tex` / `frontier_draft.tex`, assembleur `create_draft.py`. Le brouillon et ses compteurs 23/219 ont été confrontés au périmètre. La quatrième proposition garde le témoin d’intersection modulo P et 45, les constantes γE et 3γE, le même q et aucune égalité pour les classes incompatibles. Les cinq anciens corps documentaires seront préservés littéralement ; de nouveaux liens courants en tête pointeront vers 0.19. Les liens de l’ancienne rubrique historique 0.18 resteront exacts pour cette archive.

Commande future, exclusivement après installation et revues :

`python3 -B experiments/manuscript_general_robustness_d6_sync_20261014/finalize.py --root-decision experiments/manuscript_general_robustness_d6_sync_20261014/root_finalization_decision.json`

Le nom du fichier de décision peut être différent ; il doit rester relatif au dépôt. Schéma requis :

```json
{
  "status": "ROOT_ACCEPTED_MANUSCRIPT_019_FINALIZATION",
  "allow_finalization": true,
  "verification": "experiments/manuscript_general_robustness_d6_sync_20261014/verification.json",
  "verification_sha256": "SHA-256 du certificat installé",
  "baseline_sha256": "3557e197f321d5c56868d0e48957307effb67e4651ca04709d6743a6d6c38447",
  "registry_before_sha256": "3f7a762a8ab29aeceeb68b99a03abf08d6f3c4cfa0dbb93c81f4466fa16ebfc0",
  "finalizer_sha256": "SHA-256 de finalize.py figé avant installation",
  "source_sha256": "SHA-256 main_v0_19.tex selon verification",
  "pdf_sha256": "SHA-256 main_v0_19.pdf selon verification",
  "reviews_sha256": {
    "experiments/manuscript_general_robustness_d6_sync_20261014/root_visual_review.json": "SHA-256",
    "experiments/manuscript_general_robustness_d6_sync_20261014/luna_visual_review.json": "SHA-256"
  },
  "new_mathematical_claims_authorized": false,
  "external_publication": false
}
```

Des revues supplémentaires peuvent être liées dans `reviews_sha256`. La décision doit correspondre aux empreintes physiques du certificat, du script, de la source et du PDF. Les deux revues visuelles doivent être celles du certificat installé ; reçus, notes, préflight et images sont vérifiés. Le script et la présente note doivent être figés d’abord, puis inclus dans `verification.artifacts_sha256` lors de l’installation. Toute modification ultérieure est refusée par empreinte.

Toutes les préconditions passent avant les mutations. `finalization_baseline/` reçoit les copies physiques des cinq documents et du registre. Le registre reçoit exclusivement les deux entrées `verification.registry_draft` / `verification.registry_output` en append ; ses autres champs, ses 262 affirmations et 46 jalons sont conservés. Les cinq documents reçoivent un dernier jalon court en tête. `finalization.json`, `notes/session_finalization.md` et `final_integrity.json` relient avant/après, source/PDF et toutes les pièces du certificat. Le script refuse une finalisation précédente, même partielle ; aucune seconde entrée n’est ajoutée automatiquement.

Le reçu terminal Claude archivé a été lu : `TERMINAL_OK`, Claude Opus 5.5 High, outils désactivés, un tour, plafond 128000, délai 2700 s, 447,94 s ; 55 595 tokens de sortie dont 38 817 de réflexion. Le manifeste et l’acceptation éditoriale du parent sont requis par empreinte. Aucun nouvel appel n’est lancé.

Frontière stable G044 : 489 modules, 3144 déclarations auditées ; priorité et nouveauté non établies. Les témoins exacts IG.1/IG.2, mémoires privées mises à jour, mesure complète Ω×paths, T=0/1 spectral, autres interfaces, FCL-071 historique, NP53.3–6, hauteur, Presburger, corps minimal et exigences pondérées restent ouverts. Le script n’effectue ni rendu, nouvelle science, ancien contrôle strict, commit, push, publication, contact ni mise à jour de goal. L’installation du manuscrit ne signifie pas achèvement du goal.

Validation de préparation : analyse syntaxique Python passée sans import ni exécution de finalize.py. Relecture statique du schéma contre `verify.py` et des mutations prévues ; aucune finalisation n’est autorisée par cette seule note.
