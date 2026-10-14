# Revue statique indépendante des scripts de finalisation G040

La revue porte sur les quatre scripts présents dans ce dossier à leurs empreintes ci-dessous. Aucun des scripts cibles n’a été exécuté ; aucune compilation, génération, consultation Claude, mutation du registre ou mise à jour documentaire n’a été effectuée dans cette revue.

`finalize_registry.py` vérifie d’abord le certificat G040, le reçu global, la revue Luna et le registre G039 exact. Il remplace la dernière ligne d’obligations de FCL-075 par les revendications bornées au scope G040, ajoute les seules preuves liées et un seul jalon formel, et exige que les 261 autres affirmations, les 41 anciens jalons et les autres champs restent identiques. Les comptes finaux attendus sont 262 affirmations et 42 jalons ; FCL-075 et le goal intégral restent ouverts.

`update_state.py` exige le jalon registre précédent et compare les quatre documents à leurs empreintes G039 avant de préparer leurs sections. Il les met à jour avec le même résumé G040 et un marqueur manuscrit encore en attente. Ses textes maintiennent explicitement les obligations historiques et opérationnelles ouvertes et n’affirment ni minimalité de période ni limite inter-classes.

`finalize_manuscript.py` n’engendre ni ne compile le manuscrit. Il exige le certificat WSL 0.17, les empreintes source/PDF, la revue visuelle indépendante et les intégrations registre/état. Il préserve les enregistrements manuscrits antérieurs, ajoute les métadonnées 0.17, remplace le marqueur en attente et complète le README manuscrit local.

`verify_final.py` fournit des préconditions communes et une vérification finale fail-closed. Le correctif de préservation compare les 434 entrées compilées antérieures à leur copie G040 après réépinglage de `preserved_from` et `preserved_report_sha256` sur le reçu G039 ; la comparaison de tous les enregistrements avec cette transformation exacte a réussi en lecture seule. Le certificat porte 446 modules, donc 12 nouveaux. La vérification contrôle aussi les SHA des sources, objets et journaux archivés, l’inventaire de 2 830 déclarations, les 69 nouvelles, les 47 générateurs, les tentatives et leurs traces, les dépendances, le commit de base et les 4 976 fichiers historiques protégés. Elle relie les notes de session à l’intégrité G039 et inclut au reçu final les empreintes des notes de session, du checkpoint de goal et du plan de travail. Son seul effet final est d’écrire un nouveau `final_integrity.json`, après toutes les assertions d’intégration ; elle n’exécute pas Lean ni les générateurs.

Les quatre scripts sont bornés à des écritures locales prévues. L’unique réserve opérationnelle est que les mises à jour du registre et des documents sont des écritures directes, pas une transaction atomique : une interruption au milieu peut laisser un état partiel. Les marqueurs immuables, les empreintes préalables et les contrôles de stade font échouer une reprise incohérente, mais ne restaurent pas automatiquement les fichiers. C’est un risque de reprise maîtrisable, pas une erreur logique dans les états complets attendus.

La vérification finale valide l’empreinte du certificat et le code retour du JSON de revue globale, ainsi que la présence de sa note ; elle ne contrôle pas elle-même un champ `independent` ni les comptes de ce JSON. La revue globale Luna est donc conservée séparément avec son résultat et son SHA explicites.

Aucun défaut bloquant trouvé après le correctif de provenance G039. Ces empreintes définissent le périmètre de cette revue ; toute modification ultérieure d’un script invalide le contrat et demande une nouvelle revue statique.

## Empreintes des scripts examinés

- `experiments/general_class_positivity_finalization_20261014/finalize_manuscript.py` — SHA-256 `5153fce8811ab66e79114871665c467b014e46510f6f4036d31354dd7b2b78e3`
- `experiments/general_class_positivity_finalization_20261014/finalize_registry.py` — SHA-256 `f8765d5e21fdcaba188270bcfd499cd01cef512be9ba7b1ca809361128d62f74`
- `experiments/general_class_positivity_finalization_20261014/update_state.py` — SHA-256 `b08be2aa8d1c731bc767d609bbe52c809fdcff091a9cbadb3943cbb331dca2de`
- `experiments/general_class_positivity_finalization_20261014/verify_final.py` — SHA-256 `f89f3ade17c12985404fc46139169a1cb7ce72b9341367559fdc5919b243e1ff`

