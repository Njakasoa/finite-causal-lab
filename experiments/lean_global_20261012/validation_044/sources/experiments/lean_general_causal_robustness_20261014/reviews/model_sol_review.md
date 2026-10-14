# Revue locale Sol du transport d’états et du budget — 14 octobre 2026

Les deux sources sont gelées et compilées. `GeneralCausalStateEmbedding` contient 22 déclarations publiques ; `GeneralCausalStateBudget` en contient 21. Inventaire exact avec lignes, SHA et essais correspondants dans `model_sol_inventory.json`. Les deux journaux finaux sont vides, donc aucun avertissement. Le contrôle textuel ne trouve aucun sorry, admit, native_decide, axiom ou unsafe. La revue globale indépendante des axiomes et de l’intégration reste à exécuter par l’orchestrateur ; cette note ne la remplace pas.

## Interface et quantificateurs

Le transport s’applique à toute machine de l’interface G041, sur des types d’état et d’observation finis, pour tout horizon naturel T. L’action comportementale est tirée depuis l’histoire observable avant l’observation et la mise à jour. Le noyau ne lit ni le label initial ni cette histoire. L’état transporté reste la seule mémoire persistante ; aucune graine, mémoire extérieure ou optimalité n’est ajoutée.

`stateEmbedding M e r` est défini avant les politiques/préparations. Son encodeur est map e et son noyau utilise r uniquement pour donner une définition valide aux états cibles hors image, puis map (observation, e nouvel état). L’hypothèse LeftInverse r e est explicite. La loi jointement distribuée du préfixe observable et de l’état privé est transportée par map (history × e), puis les lois marginales et préparées, y compris les lois jointes préparées, suivent exactement.

`padMachine` dérive Nonempty S de la normalisation d’un encodeur au label fourni. Il construit l’injection S→Fin m par equivFin suivi de castLEEmb ; invFun fournit la rétraction. `exists_pad_machine_all_laws` choisit une seule machine avant tous labels, longueurs de préfixe, politiques et préparations. La même construction vaut pour tout type fini S avec card S≤m.

## Domaine et vraies valeurs

`StateBudgetMachine` est la somme dépendante Σ k : Fin (m+1), Machine T L (Fin k.val) A O. Les tranches de budget inférieur restent présentes. Pour L non vide, la normalisation de l’encodeur impose k>0 ; le budget zéro est infaisable. Aucun énoncé spectral n’attribue une valeur opérationnelle au sInf réel d’un domaine vide.

Les inclusions des deux ensembles de valeurs sont explicites : padding pour les valeurs d’un budget inférieur, inclusion exacte de toute machine sur Fin m dans la somme. Les égalités des vrais infimums sont des congruences de sInf sur ces ensembles exactement égaux. Elles ne reposent pas sur une grille, une recherche bornée ou une hypothèse d’optimalité. Les valeurs des machines présentées sur tout autre type fini S de cardinal≤m appartiennent elles aussi aux ensembles de valeurs.

Formule et atteinte spectrales emploient exactement G041 : m>0, T≥2, card L=mq+r avec L non vide, réponse L→A→L et action neutre. La valeur est 1−1/(integerMinimum m T q r)^T. Le terminal `exists_budget_machine_spectral_worst` choisit une seule machine de budget exactement m avant toutes les préparations et politiques, atteint les deux vrais minimax et donne la borne TV uniforme. Aucun état supplémentaire n’est caché dans cette réalisation.

## Portée et limites

Les identités de transport et de budget sont valables pour tout T. Les nouvelles formules spectrales restent limitées à T≥2, conformément à G041. Cette contribution ne rationalise pas les noyaux réels, ne modifie pas l’interface idéale, ne retire pas l’action neutre et n’établit aucune nouveauté scientifique externe. L’antériorité primaire précise n’a pas été auditée dans cette tâche.

## Traçabilité

Les deux brouillons de reprise sont conservés dans notes/reprise_budget_sol_1791938904159446949_*.lean avec leur JSON. L’essai antérieur model_sol_attempt_1791938513988385989 reste intact. La réparation initiale a compilé dans budget_sol_attempt_1791938984110739369 ; l’ajout des corollaires a recompilé l’embedding dans budget_sol_attempt_1791939139165233980 (4.271 s), puis le budget dans budget_sol_attempt_1791939153867651611 (2.919 s). Chaque essai a snapshot, journal et JSON d’empreintes. Le wrapper impose j2, 540 s et le verrou partagé ; aucune source cible n’a changé durant sa compilation. Aucun commit, push, publication ni contact.
