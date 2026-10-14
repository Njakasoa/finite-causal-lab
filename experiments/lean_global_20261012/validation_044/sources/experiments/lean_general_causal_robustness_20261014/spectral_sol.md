# Rationalisation causale — Sol

Lot local commencé après le baseline Luna, SHA `c0190ba3e80598193d72674fe0f0d2c9d73c1eb6f2cd403149a9fbfe4bb953cd`.
Les sources, objets, registres, manuscrits et certificats G041 sont préservés.

## Interface et quantificateurs

Le modèle existant choisit une seule machine avant toute préparation et toute politique comportementale. À chaque tour, l’action précède l’observation. `S` porte la mémoire persistante ; l’horloge est externe. La loi jointe du préfixe observable et de l’état permet de comparer deux machines pour la même politique adaptative.

Objectif de stabilité : si chaque ligne d’encodeur a distance TV au plus `α` et chaque ligne de noyau TV au plus `β`, la distance des transcripts est au plus `α + T*β`, pour toutes politiques et toutes préparations. Aucune grille ni restriction aux politiques constantes n’entre dans cette borne.

`RationalDistribution d` signifie que chaque poids réel de `d` est le plongement d’un rationnel. `RationalMachine M` impose cette propriété aux encodeurs et aux noyaux de transition. Toutes les distributions restent exactement non négatives et de somme 1. La densité affine rationnelle compilée G039 fournit également la préservation exacte de chaque poids nul.

L’approximation d’une machine à tolérance de ligne `ε/(2*(T+1))` doit donner un seul approximant rationnel dont les transcripts sont uniformément à moins de `ε`. La suite du lot identifie les vrais infimums/supremums rationnels avec G041 par approximants arbitrairement fins ; aucune atteinte rationnelle générale n’est annoncée.

## État local

- `GeneralCausalStability.lean` compilé proprement, code 0, journal vide, 3.018 s ; SHA `2b0b963d3f5afbeccc40a09e8e96970a0e0554c38c8ef639fd0fa7cdd2d52cb5`. Essai `spectral_attempt_1791939203609067967_DegreeSix_GeneralCausalStability`.
- `GeneralCausalRationalApproximation.lean` compilé proprement, code 0, journal vide, 3.169 s ; SHA `838e6c4c294506629d1cad2bd8ea8ab2e95af31cfbadc46768ce9c4f047b62e7`. Essai `spectral_attempt_1791939214207795331_DegreeSix_GeneralCausalRationalApproximation`.
- `GeneralCausalRationalMinimax.lean` compilé proprement, code 0, journal vide, 3.069 s ; SHA `007f943227a6d31f3ed721fd41098228879581e26275251742c8168f50780866`. Essai `spectral_attempt_1791939270543165342_DegreeSix_GeneralCausalRationalMinimax`.

Le premier essai de stabilité garde son ambiguïté de nom `bind` et ses deux expirations déterministes d’élaboration. Le typage explicite du noyau d’ajout à l’historique et de l’indice `Fin T` réduit ensuite le temps à trois secondes. Deux essais de nettoyage gardent une erreur de placement de `omit` après un commentaire documentaire ; la version finale réorganise les instances au lieu de désactiver le linter. Tous les échecs et les versions compilées avec avertissement restent archivés.

Le premier essai du terminal rationnel conserve deux échecs de réécriture à travers un sous-type non réduit ; les deux `change` explicites de la version finale résolvent ces erreurs. Les trois interfaces finales totalisent 27 déclarations publiques (14, 5, 8), inventoriées dans `spectral_inventory.json`. Les trois journaux finaux sont vides, les sources sont inchangées pendant leurs compilations et leurs empreintes concordent avec les snapshots.

## Résultats compilés locaux

- `transcript_tv_le` et `preparation_tv_le` : borne uniforme `α + T*β` pour tout horizon naturel, toutes machines et mêmes types finis ; aucune hypothèse d’action neutre pour la stabilité.
- `exists_rational_distribution_approx` : approximation TV arbitraire, normalisation, non-négativité et support nul exacts.
- `exists_rational_machine_uniform_approx` : une seule machine rationnelle pour toutes politiques comportementales réelles et toutes lois de préparation réelles, avec support nul préservé ligne par ligne.
- `exists_rational_machine_near_spectral_optimum` : pour `m>0`, `T≥2`, `card L=mq+r>0` et une action neutre, un même approximant rationnel a son vrai supremum d’erreur au plus `1−M^(−T)+ε` et son pire succès constant au moins `M^(−T)−ε`.
- `rational_minimax_spectral_formula`, `rational_minimax_eq_real` : le véritable infimum rationnel du supremum sur toutes préparations et politiques vaut exactement le minimax réel G041.
- `rational_optimal_constant_success_spectral_formula`, `rational_optimal_constant_success_eq_real` : le véritable supremum rationnel du pire succès constant vaut celui des machines réelles G041.
- `rational_minimax_eq_one_sub_rational_optimal_success` raccorde les deux vrais objectifs rationnels.

Le statut reste **compilation locale propre, audit indépendant et gate global en attente**. La propriété rationnelle concerne les seuls poids des machines : aucune rationalité n’est imposée aux adversaires. Il ne s’agit pas d’un algorithme de grille ni d’une preuve d’atteinte rationnelle. Les variantes de graines, budgets d’au plus m états, historiques et antériorité ne sont pas acquises par ces trois modules.

Les noms ci-dessus désignent des sources de développement et ne valent pas encore certificat global ni clôture de FCL-073/075. Les tentatives sont archivées indépendamment par `compile.py` avec commandes, temps, codes retour et SHA.
