
## Reprise budget Sol — 14 octobre 2026

Travail attribué : seuls `GeneralCausalStateEmbedding.lean` et `GeneralCausalStateBudget.lean`, dans le nouveau lot local. Les modules G041, le registre, l’état et le manuscrit sont exclus de cette reprise. Aucun goal partagé modifié.

Les deux brouillons trouvés ont été gelés avant mutation dans `notes/reprise_budget_sol_1791938904159446949_*.lean` avec JSON d’empreintes. L’essai `model_sol_attempt_1791938513988385989` reste intact ; il signalait deux erreurs Lean (application de la rétraction et indice dépendant de préfixe) et quatre diagnostics de style. Les corrections ciblées sont en file sous `flock /tmp/finite_causal_lab_lean.lock`, tag `budget_sol`. Avant le lancement, aucun processus vivant ne portait ce module ; Stability était actif et FiniteSeedMinimax attendait le même verrou. Aucun double lancement.

Interface : horizon naturel T arbitraire pour le transport ; action choisie avant observation, politique comportementale conditionnelle au passé observable complet ; l’unique mémoire persistante du transducteur est l’état S. L’encodage est commun à tous labels, préparations et politiques. Le transport vers R fixe injection e et rétraction r, puis encode par map e et noyau par map (observation,e nouvel état) après lecture r. L’identité r(e(s))=s fait correspondre toutes les lois jointes de préfixes. Les états R hors image n’ajoutent aucune mémoire auxiliaire et ne sont jamais atteints depuis l’encodeur.

Le domaine de budget est la vraie somme dépendante `Σ k : Fin (m+1), Machine T L (Fin k.val) A L`. Pour L non vide, la normalisation de l’encodeur impose k>0 ; la tranche k=0 et le budget m=0 sont donc infaisables. Le padding finitement codé est construit depuis equivFin et castLEEmb, puis invFun, sans supposer l’optimalité. Les deux ensembles de valeurs worstcase (points et toutes préparations) doivent égaler exactement ceux du domaine Fin m ; leurs vrais infimums suivent par congruence de sInf. Formule et atteinte spectrales restent conditionnées par m>0, T≥2, card L=mq+r>0 et action neutre, comme G041.

Statut à ce stade : analyse statique seulement ; aucune nouvelle affirmation de compilation ou de nouveauté. Tous les essais seront conservés par le wrapper standard (j2, 540 s).

## Jalon compilé de la reprise budget Sol

Les 43 déclarations nouvelles sont compilées avec journaux finaux vides. Embedding final : essai `budget_sol_attempt_1791939139165233980`, 4.271 s, source SHA256 `466a0a6d50e6352a3f7daa73a90d4c8545180d782cfec02bc955e5d248793415`. Budget final : essai `budget_sol_attempt_1791939153867651611`, 2.919 s, source SHA256 `8e5469c66706624980f4c5c55d083372cb7129ccf0c99c516faa3fa00879b9e3`. Sources inchangées pendant compilation ; trois nouveaux essais de cette reprise, tous réussis, plus ancien échec conservé.

Résultats Lean : transport exact initial/avance/préfixe joint (tous T), mélange préparé joint, transcripts, préparation, erreurs et deux vrais worstcases ; padding de tout type fini card≤m par un seul encodeur/noyau ; exclusion budget zéro ; égalité exacte des ensembles de valeurs et vrais sInf du domaine Σ k≤m avec Fin m ; formule G041 et une machine commune atteignant simultanément les deux minimax. Quantificateurs, mémoires, hypothèses et limites dans `reviews/model_sol_review.md`. Inventaire des 43 déclarations et empreintes dans `reviews/model_sol_inventory.json`.

Sources gelées, disponibles pour revue indépendante et intégration globale. Aucun ancien fichier scientifique, goal partagé, registre, STATE ou manuscrit modifié par cette reprise.

## Revue indépendante du workflow

Revue statique de generate_audit.py et verify.py achevée sans exécution de leurs main/rejeu/--check. Les défauts initiaux sont archivés dans reviews/sol_workflow_review_preliminary.md ; les corrections root ont été contre-vérifiées, y compris les doublons internes aux journaux, l’union exacte des inputs archivés et l’exhaustivité du manifeste d’essais. Le contrôle pur du parseur final reproduit les2996 entrées G041 et rejette un doublon contradictoire. Rapport final sans constat bloquant pour ces deux versions : reviews/sol_workflow_review.md et JSON associé, copies exactes des scripts revus conservées. La contre-revue finale des3scripts (integrate.py inclus), le gel du scope/manifeste et l’exécution restent à Luna.

Un premier contrôle de figement a détecté le changement concurrent de verify.py et s’est arrêté sur empreinte avant écriture du rapport ; la copie du générateur déjà créée a été conservée. L’acceptation finale porte uniquement sur les versions épinglées dans la revue finale.
