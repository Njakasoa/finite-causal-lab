# Relecture root — consultation abstraite sur le liminf singulier

La consultation autorisée a transmis uniquement le problème mathématique abstrait de3151octets (aucun fichier/code privé), après rejet par auto-review d’une commande proposant six sources Lean. Le lanceur central a terminé en174.47780626399617s, rc0, statut TERMINAL_OK, num_turns=1. Usage déclaré22295tokens de sortie dont13882thinking ; plafond128000par tour, High et délai2700s respectés. Aucun appel outils/web. Aucun processus de consultation à relancer.

Réponse SHA256 `479f11a3fbe02e1b475b7afd6a308a5a92d5f61d588467882a7631e3a448da3e`. Cette relecture est analytique préparatoire ; elle n’est pas un certificat Lean et n’est pas une dépendance du lot G035.

## Noyau retenu comme plan à formaliser

Sous les hypothèses abstraites exactes (A_n≥0, q_n→∞, références y_n strictement positives et normalisées, A_n/q_n→B, y_n→m^(−1/T), λ_n/q_n→1 et q_nR_n→−cδ/m), le test centré pondéré w_n, de tailleq_n^(−2), puis réellement normalisé par mode, conduit à la forme

`−c δ·u/m − Q_B(u)/(2m)`.

Les marges unitaires de B sont explicites dans le problème abstrait ; la future application doit les déduire des vraies marges de A et prouver la formule exacte du résidu depuis les degrés GH. Les propositions de Claude ne prouvent pas ce raccord applicatif.

Le développement fini du produit a un reste ≤2^Tη³ ; le binôme du normaliseur a un reste ≤2^Tη³ après annulation exacte de son terme linéaire. Pour η≤2^(−T), la correction inverse par mode est contrôlée par l’identité géométrique des puissances de sa vraie racine positive. La constante `K_T=T(T+2)2^T+4(T+1)^2` et la constante assemblée `G_T=2^T+K_T+2^T(T²/2+K_T)` donnent un reste scalé ≤8G_T‖u‖∞³(λ_n/q_n)/q_n². Le calcul des puissances de q est cohérent. T=2 a un reste de produit d’ordre≥3 exactement nul.

La contribution du normaliseur est −(T−1)‖u‖²/(2m). Les marges unitaires donnent `Q_B(u)=(T−1)‖u‖²−2∑_e B_e∑_(s<t)u_su_t`, donc le coefficient demandé est correct. La substitution u=(m/T)x donne exactement les coefficients IG −c/T et−m/(2T²).

La domination par la vraie norme vaut pour chaque test admissible. Ainsi tout point d’adhérence fini de l’écart scalé domine la valeur étendue du supremum ; si celui-ci vaut+∞, la suite d’écarts scalés diverge vers+∞. Cela ne prouve ni une limite complète à énergie finie, ni un limsup, ni l’atteinte d’un optimum.

## Réserve précise sur l’extension non demandée du §7

La caractérisation supplémentaire du noyau utilise un minimumα>0 sur la sphère unité de K⊥. Si K⊥={0}, cette sphère est vide : ce cas doit être traité séparément (la condition δ⊥K implique alors la valeur0 sur l’espace tangent). Cette lacune de rédaction ne touche pas la construction du test ni la borne de cluster des §1–§7 initial. Ne pas intégrer cette caractérisation comme démontrée/compilée sur la seule base de la réponse.

## Prochain lot Lean

Après gel G035 : produit fini avec restes publics pour T arbitraire, normalisation pondérée réelle et limites, puis application à la vraie référence GH et aux degrés centrés. Conserver supports singuliers, groupes hauts indépendants et toute suite naturelle divergente. Audit des axiomes, compilations avec snapshots et contre-revue requis avant mise à jour de FCL075. Limites supérieures, régularisation rationnelle, graines/profils par classe, atteinte, positivité des classes, correspondance D6 et pont causal restent des obligations séparées du goal intégral.
