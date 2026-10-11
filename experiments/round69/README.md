# PL69 — réduction à trois contextes asymétriques

Le résultat principal et ses quantificateurs sont dans
proofs/pure_line_asymmetric_reduction_final.md. Les certificats sont rationnels,
avec masses nulles et matrices singulières admises. Les trois cas
114−,114+,115+,hard10,t>1,l≠r restent ouverts. Aucune percée majeure
ou nouveauté historique n'est revendiquée.

- certificate_below.json :290témoins sur14contextes, extraits des diagnostics68.
- check_below.py : contrôle sans recherche ; un témoin additionne les deux
  séparateurs complémentaires de la cellule6 de114−,hard10,t<1.
- check_marginal_identities.py :8identités depuis les marges indépendantes68.
- check_diagonal_resultant.py :35coefficients stricts de la famille diagonale
  restante, reconstruits depuis la matrice indépendante, avec inversion de base.
- integer_gap_probe.py : pilotes bornés et échecs conservés sur les3contextes
  résistants ; aucune conclusion uniforme tirée de leur échec.
- reproduce.py : replays en fichiers temporaires et comparaison de290empreintes.
- freeze.py,validate.py : gel après trois annonces favorables explicites,
  raccord réel du lanceur global, conservation historique hors six fichiers.

Les trois lots de contre-revue sont round69_analytic,round69_construct et
round69_certificate_review. Aucun manifeste leaf n'est lu avant sonGEL.
Chaque expérience Python est limitée à540s ;≤4processus de calcul.
Le seul promptClaude68 reste en attente de l'accord précis déjà demandé ;
timeout actif demandé :3600s, aucun envoi nouveau.
