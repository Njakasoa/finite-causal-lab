# Raccord explicite des constantes D6 / générales — Sol

14 octobre 2026. Fichier propre : `formal/degree_six/DegreeSix/GeneralD6ClassConstant.lean`.

Lectures : AGENTS.md et état courant README.md/STATE.md/RESEARCH_QUESTION.md ; audit `experiments/general_goal_closure_audit_20261014/sol_scope_review.md` ; signatures des modules `GeneralTensorD6Identification`, `IntegerMinimumLimit`, `GeneralCausalClassLimits` et données des classes GH.

Construction : progression naturelle q₀+(45P)n, divergence pour P>0, deux congruences exactes ; égalité terme à terme des vrais gaps 16/3/10 et historiques ; transfert de la limite historique puis unicité réelle sur la progression commune. Le terminal extrait D, famille uniforme finie, P positif et récupération nulle directement du terminal causal général, puis transporte les témoins effectivement ensemencés et les trois limites des mêmes données. Le degré six est attaché par `DegreeSix.pencil_constant_degree`.

Portée : θ dans l’intervalle isolant et `thetaPoly.aeval θ=0` sont explicites. L’égalité est restreinte aux s<P tels qu’il existe q₀ avec q₀%P=s et q₀%45=7. La normalisation est γ·pencilEnergy θ, les deux limites opérationnelles valent 3γ·pencilEnergy θ. Aucun changement d’échelle de q, aucune descente à IG.1 précise ni identification complète des dictionnaires profils/énergies. Aucune nouveauté ni période minimale revendiquée. Aucun ancien fichier, registre ou certificat modifié.

Compilation : deux essais archivés par `compile.py`, verrou partagé, j2, délai 540 s ; deuxième essai réussi sans avertissement et sans sortie. La source reste figée pendant chaque compilation ; chaque snapshot, log et JSON sont conservés, échecs compris.

Premier essai : échec archivé (3,069 s), source `dec0c3978258e695be4ed0f9e9880e4aa2e9f30fd7f8143394168df82b7eab9f`, snapshot `sol_attempt_1791945889536380009_DegreeSix_GeneralD6ClassConstant.lean`. Les noms historiques lower/upper/thetaPoly/pencilEnergy/pencil_constant_degree sont dans `DegreeSix`, tandis que gamma est dans `DegreeSix.Coupling` ; correction de ces qualifications uniquement. Tous les lemmes de progression et l’identité du gap ont passé ce premier essai.

Deuxième essai : PASS, 2,969 s, snapshot et reçu `sol_attempt_1791945958272475715_DegreeSix_GeneralD6ClassConstant.{lean,log,json}`. Source inchangée pendant compilation. SHA-256 source : `0d8b24c52115621bf39136b47ca98780c200cc0843aeaf1a18d49f5abf29bead` ; log vide : `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` ; objet `.olean` : `c3767238fe788b0f2537c4aa1965a025ad6f5eff2a1219dfa70b31ed5b1e7ad2`.

Commande locale exacte : `flock /tmp/finite_causal_lab_lean.lock python3 -B experiments/lean_general_d6_class_bridge_20261014/compile.py DegreeSix.GeneralD6ClassConstant --tag sol`. Shell bash sans login, exécution locale autorisée, aucune opération réseau. Aucun sorry/admit/native_decide/unsafe ni nouvel axiome mathématique ajouté ; une définition et sept théorèmes nouveaux. La compilation du module est établie ; le rejeu global, l’audit des axiomes et l’intégration au certificat restent confiés au parent.
