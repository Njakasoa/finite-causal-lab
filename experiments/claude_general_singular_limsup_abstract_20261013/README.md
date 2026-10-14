# Consultation abstraite ciblée — limsup IG singulier

CLI WSL Claude Opus 5.5, effort High, un seul tour autorisé. Choix utilisateur conservé :45minutes strictes,plafond128000tokens par tour,aucun Batch ni relance automatique. Le processus est terminé : `TERMINAL_OK`, code retour0,778.080987s (12min58s),91662tokens de sortie déclarés dont77762thinking. Prompt abstrait uniquement, aucun fichier source joint, outils désactivés, répertoire de travail `/tmp`.

Le lanceur et la politique sont épinglés par empreinte dans `run.json`; `prepared_command.json`, `prompt.txt`, `result.json`, `stderr.log` et `response.md` sont conservés. Commande de lancement déjà exécutée une seule fois :

```text
python3 -B experiments/claude_cli_policy_20261013/run.py experiments/claude_general_singular_limsup_abstract_20261013 --execute
```

Ne pas relancer cette consultation. Elle est distincte du lot Claude liminf antérieur et ne fournit aucune prémisse au certificat Lean G037 ou au manuscrit0.14. La réponse est un plan ANALYTIQUE, pas une formalisation compilée ou un audit de nouveauté.

## Correction retenue après contre-revue

Root et Sol ont relu le noyau proposé de localisation par défaut AM–GM, régularisation sans inverse, densité affine rationnelle, transport et recovery. Sol a réfuté le corollaire exceptionnel affirmant une énergie finie pour tout B admissible d’après l’orthogonalité au seul noyau de B0. Un couplage peut avoir davantage de composantes. Le témoin T=2,m=4,r=2, décrit dans `sol_analytic_review.md`, vérifie Q_B(x)=0,delta dot x=-2 et J_B(delta,n*x)=n/2. La vérification exacte en fractions rationnelles est archivée dans `exceptional_kernel_counterexample.json` ; sa quantification universelle et son énergie infinie restent à formaliser en Lean. Aucun résultat scientifique non compilé n’est promu dans le registre.

Commande du contrôle exact déjà exécuté une fois :

```text
python3 -B experiments/claude_general_singular_limsup_abstract_20261013/check_exceptional_kernel_counterexample.py
```

Ce script refuse d’écraser son certificat existant. Quatre tailles sont contrôlées, q=16,17,100,1000000 ; la preuve analytique par identités linéaires n’est pas remplacée par cette liste finie. Les profils semés de la famille D de G037 doivent aussi être distingués de l’ensemble de TOUTES les graines de Claude, dont l’atteinte ne peut pas être supposée.

Prochaines obligations : formaliser le contre-exemple/noyau complet et la domination de l’énergie, transport des orientations, densité exacte, localisation du vrai supremum bords inclus, limsup à période suffisante et vraie limite de classe. FCL-073 causal, FCL-075 intégral, antériorité et reste du goal demeurent ouverts. Tout reste local, sans commit, push ou publication.
