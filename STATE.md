# État reprenable — 10 octobre 2026

**Objectif actif : « continuer jusqu’à ce qu’on a un percée majeur ».**
Ne pas clôturer cet objectif au seul motif qu’un jalon, une preuve interne ou
une reproduction réussit. Une avancée générale est obtenue, mais sa priorité
et son importance majeure restent à établir. Aucun blocage ni autorisation
manquante. Tous les travaux restent dans la cible C3, classique et diagonale.

## Résultat principal actuel

Pour tous n>m fixés, un simulateur globalement optimal de la répétition uniforme
à n symboles, parmi TOUS les transducteurs à m états, est une étoile équilibrée
à tout horizon suffisamment long. Il couvre exactement m masses diagonales
à 1/n et une masse partielle. Une équation scalaire monotone donne les biais.

Avec N=T−1, b=log(n/m), B=mb, son gain F_N=1−m/n−E est équivalent à

    [b exp(−1−B/2)/N] (B/N)^N.

Preuve : proofs/long_horizon_star.md. Revue indépendante dans la même session,
notamment du préfacteur, de la stationnarité et du cas limite sans rencontre
rare–plein. L’énoncé garantit l’existence d’un optimum réduit en étoile,
pas l’unicité de tous les noyaux. Seuil dépendant de n,m, non minimal.

Les paramètres sont réels dans la preuve ; les rationnels ont le même infimum.
Temps externe, noyaux joints émission/transition dépendant du temps, une seule
préparation uniforme, aucun historique ou aléa persistant gratuit. La mémoire
finale de l’expérimentateur reste illimitée. La bijection causale modulaire
transfère ces valeurs à UN Q pour TOUTES politiques adaptatives autorisées.
Aucune formalisation compilée ni extension quantique.

## Capacité et résultats complémentaires

- Forme normale universelle par partitions du dernier label :
  proofs/partition_refresh.md. Elle domine les diagonales, pas toute la loi.
- Optimum statique uniforme fermé pour tous n,m,T ; n=m+1 puis n=m+2 dynamiques
  résolus pour tous les horizons : proofs/round2_candidates.md,
  one_missing_state.md et round3_notes.md. Preuves antérieures conservées.
- n=m+3,T3 : (21 sqrt21−69)/(10(m+3)), avec obstruction de rigidité entre
  coupures et classification exhaustive de deux paires : round4_frontier.md.
- Coût C_P(d) convexe en émissions à partitions fixées ; dual exact
  somme w log d + H(w) + somme des entropies conditionnelles. Histogrammes
  entiers de partitions puis saturation initiale caractérisent l’optimum TV
  pour tous n,m,T. La partie combinatoire reste non convexe ; aucune complexité
  polynomiale uniforme annoncée : proofs/diagonal_capacity.md.
- Coût K diagonales pleines : K=mq+r, S=(m−r)q logq+r(q+1)log(q+1),
  C>=A=K exp(NS/K). Pour K>m,r>0, égalité ssi K divise Nr(q+1).
  Calendrier cyclique rationnel ; pour n=A, optimumTV=1−K/n.
  Preuve : proofs/entropy_capacity.md.
- Hors divisibilité, construction de coût <=1,061476 A ; à K,m fixés,
  C/A=1+O(1/N). Coût dynamique exponentiellement inférieur au coût statique
  lorsque K>m et m ne divise pas K : proofs/capacity_asymptotics.md.

## Vérification et archives

Commande unique : python3 reproduce.py. Python3.12 standard, sans installation.
Dernier résultat PASS en **4,873s** : **69 tests** (2,579s), **34 cas**,
**4 régimes étoile**, un certificat global sur **10 histogrammes**,
les **256 paires** initiales. Journal reports/round4_validation.log.

La borne globale entière à n5,m2,T3 vaut E>544681/1000000 ; le témoin
rationnel E<=525509/964800 donne un intervalle de largeur <10^-6.
La valeur exacte relève de la preuve analytique séparée.

Les quatre certificats de sélection d’étoile traitent (n,m,N)=(5,2,5),
(8,2,10),(12,2,14),(8,3,11). Ils prouvent les critères suffisants à ces
instances, ni la minimalité des horizons ni tous les horizons ultérieurs.
La liste complète des J de collisions pleines et les intervalles de racines
sont reconstruits et contrôlés par un programme indépendant.

Les constructions cycliques n8m3T3, n12m2T4, n24m4T4, n540m2T6 donnent
respectivement TV1/2,3/4,3/4,107/108. Lois complètes clairsemées recalculées.
Une erreur élevée est un benchmark d’impossibilité, pas une bonne approximation.

Empreintes des nouvelles archives :
- entropy_lower_bound.json : e9bab22afb59a453d85dcfad30bf3dc88c7270c04ea0837e4b3afceb430e5537
- capacity_examples.json : cc0f4f6335d6fe2a17b0940b0a3e99fd2a5e1b5c9af241bcd1a7f16837c1dfec
- star_regime_certificates.json : 982313809631819a3940571b72157e64f6de296f95fdb1c19c93d9cf1d65a10c
- cycle12_certificate.json : d8af841a25e42a2a535004c64ba83320aed45da409d40d47b9d8eca8838be555

Les anciens certificats sont inchangés. La reproduction compare les octets,
les sources et les dépendances nommées aux manifestes ; elle ne les réécrit
pas par défaut. Les propositions flottantes sont distinctes des vérifications
Fraction/entières. Le noyau src/finite_causal n’a pas changé. Les recherches
flottantes archivées n’ont trouvé aucun meilleur modèle ; aucun théorème
ne repose sur cet échec. Les critères ratés aux horizons antérieurs restent
archivés comme échecs de recherche, pas comme exclusions.

## Audit scientifique

Nouveauté candidate dans le périmètre audité uniquement. Le cas m1 est déjà
relié à la région diagonale de rang un de Kubjas–Rosen et Kahle et al.
Yang2023 fournit un précurseur de reset du dernier symbole sous KL prédictive.
Wu–Noé2010 donne une compression à borne TV locale.

Le programme géométrique et son dual sont des outils connus (Boyd–Vandenberghe,
Globerson–Jaakkola). Temme–Verstraete2010 signale explicitement la compatibilité
entre coupures ; les sMPS/NTT nonnegative sont équivalents, après normalisation
par masses suffixes, à la classe de transducteurs joints considérée. Leur borne
de troncature ne donne pas le seuil étudié : à n8,m3,T3 la troncature a TV5/8
contre notre optimum1/2. Cela exclut cette réduction précise, pas toute antériorité.

Sources et passages lus : literature/round4.md. Les résultats asymptotiques
et d’étoile éventuelle ont été développés APRÈS la dernière boucle primaire :
leur antériorité propre reste à approfondir. Revue mathématique de ces résultats
incluse en section9. Rapports : reports/round4_review.md, claims FCL-019 à025.
Audit initial des huit entrées et catalogue OpenAI conservé, commit consulté
fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb ; aucun audit exhaustif ni Lean compilé.

## Prochaine action précise

1. Faire une tentative bornée et contradictoire de réduction de la forme normale
   et du théorème d’étoile éventuelle aux travaux sMPS, NTT nonnegative, automates
   probabilistes et approximation de chaînes constantes. Lire les textes proches,
   pas seulement des résumés. Ne pas recommencer l’audit initial entier.
2. Tester une extension précise aux préparations non uniformes : le dual C_P(d)
   les accepte, mais le théorème des m plafonds égaux et le préfacteur actuel
   ne se transfèrent pas automatiquement. Commencer n3,m2 à poids inégaux.
3. Autre frontière concrète : horizons intermédiaires n5,m2,T4/5 et coût non
   divisible, en utilisant l’oracle entier ; ne pas annoncer une étoile globale
   parce que la recherche flottante n’a rien amélioré.
4. Envisager une formalisation ciblée du lemme de réduction ou du critère de
   capacité. Lean/lake absents ; aucune installation globale autorisée. Les
   certificats actuels sont conditionnels aux lemmes analytiques explicités.

## Dépôt et autonomie

Branche locale codex/first-milestone, Git isolé du parent, aucun distant.
Jalons précédents cedc528 puis28d0a81 ; prochain commit contient cette boucle,
identifié par git log -1. Patchs locaux reports/first-milestone.patch,
second-milestone.patch, third-milestone.patch hors suivi pour éviter
l’autoréférence. Aucun push, publication, contact, paiement, licence,
planificateur ni calcul de recherche laissé en arrière-plan.
