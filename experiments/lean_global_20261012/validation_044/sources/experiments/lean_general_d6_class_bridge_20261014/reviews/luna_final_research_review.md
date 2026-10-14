# Revue indépendante de recherche G044 — Luna Max

**Statut : `PASS_G044_INDEPENDENT_RESEARCH_REVIEW`.** Cette revue indépendante porte sur la source Lean compilée de G044 et sur sa portée mathématique exacte, avant le gel du scope global. Elle n’est ni le contre-contrôle du certificat global G044, ni l’audit de clôture de toutes les exigences mathématiques du goal; ces contrôles restent séparés.

## Matériel contrôlé

La source `formal/degree_six/DegreeSix/GeneralD6ClassConstant.lean` a l’empreinte SHA-256 `0d8b24c52115621bf39136b47ca98780c200cc0843aeaf1a18d49f5abf29bead`. L’inventaire accepté G044 annonce sept théorèmes publics et une définition explicite, `d6CommonClassProgression`. Le reçu de compilation ciblée a SHA-256 `46a535eedb26365417d42696dada9c992e2e1a45745acba3347b8ae9c887e200`, `returncode=0`, source inchangée, snapshot de même empreinte et journal vide. Luna n’a lancé ni Lean ni le replay.

## Vérification mathématique

La progression `q₀ + 45*P*n` est construite explicitement. Pour `P>0`, son pas est positif, elle tend vers l’infini et elle conserve à la fois la classe modulo `P` et la classe modulo `45`. Le théorème d’identification des gaps établit l’égalité, pour chaque `q : ℕ`, entre le gap général mis à l’échelle et la différence des vrais minima entier et relaxé D6. La limite historique est ainsi transférée sans changement de paramètre ou de facteur d’énergie.

Si une classe générale `s mod P` possède un témoin réel `q₀` commun avec `q₀ ≡ 7 mod 45`, la progression commune porte simultanément cette classe et l’hypothèse historique. L’unicité des limites réelles identifie alors la constante `C` de cette classe à `γ·pencilEnergy(θ)`. Le raisonnement n’identifie pas les classes incompatibles et ne suppose pas que leurs constantes coïncident.

Le théorème terminal appelle `gh_modular_global_class_asymptotics` avec les paramètres concrets `m=16`, `T=3`, `r=10` et leurs seules inégalités numériques. Cette construction fournit `D≥0`, la famille uniforme finie de profils centrés, un `P>0` satisfaisant la récupération, puis, pour chaque `s<P`, un profil semé, un optimiseur IG faisable, l’égalité d’énergie avec le vrai minimum variationnel EReal, une constante atteinte non négative et les limites pour toute suite divergente finalement dans la classe. Aucun optimiseur, profil optimal, période, constante de classe ou limite n’est ajouté comme hypothèse.

La compatibilité n’est pas vaculement imposée : pour le `P>0` construit, `q₀=7` et `s=7 mod P` donnent `s<P` et un témoin de compatibilité, puisque `q₀ mod 45=7`. La condition de compatibilité reste toutefois explicite dans l’énoncé général, comme elle le doit.

La substitution de la constante donne le gap `γE` et les deux déficits opérationnels `T·γE=3γE`, en utilisant les limites de la même famille et du même `P`. Le degré algébrique six est attaché à cette même valeur par le théorème D6 préexistant. Les hypothèses `θ∈(lower,upper)` et `thetaPoly(θ)=0` sont explicites; l’existence de la racine physique est établie dans le module D6 antérieur, et aucune donnée optimale n’est présupposée ici.

## Portée et limites

Cette source ferme le raccord des constantes D6 pour les classes compatibles dans cette spécialisation, avec les vrais minima, la récupération, la faisabilité et les deux limites opérationnelles. Elle n’établit ni une valeur commune pour toutes les classes, ni une période minimale, ni l’identité des témoins historiques précis IG.1/IG.2. Cette dernière identité historique reste une question distincte de l’énoncé existentiel suffisant utilisé ici. Les extensions de mémoire privée actualisée, de loi complète `Ω×paths`, d’horizon `T=0/1` et d’autres interfaces ne sont pas ajoutées au contrat original. Le labo général n’est pas résolu et aucune nouveauté n’est revendiquée.

Le certificat global G044 et la revue finale de couverture du goal ne sont pas encore présents à cette étape; ils ne sont pas inférés du seul reçu ciblé. Aucun blocage mathématique n’a été trouvé dans la source et la portée examinées.
