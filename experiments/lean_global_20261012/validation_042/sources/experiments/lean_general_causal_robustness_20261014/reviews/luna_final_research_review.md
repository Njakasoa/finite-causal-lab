# Revue indépendante finale — robustesse causale générale

Date : 14 octobre 2026. Revue statique indépendante des sept sources finales du lot, des revues partielles Luna et inventaires Sol, ainsi que de `experiments/claude_private_tester_seed_abstract_20261014/root_review.md`. Aucun fichier antérieur au nouveau lot n’a été modifié. Aucun calcul Lean ni gate global n’a été relancé dans cette revue.

**Décision : PASS_G042_INDEPENDENT_RESEARCH_REVIEW.** Je n’ai trouvé aucun défaut mathématique ou de quantificateurs bloquant dans la portée ci-dessous. Les preuves Lean finales sont compilées selon leurs reçus archivés : pour chaque source, code retour 0, empreinte de la source inchangée durant compilation et journal vide. Cette lecture ne remplace pas le gate global ultérieur.

Le décompte correct est **70 théorèmes/lemmes + 22 définitions/abbreviations = 92 déclarations**. Les totaux par source, dans cet ordre, sont 19+15+14+3+6+6+7 théorèmes/lemmes; les anciens inventaires Sol qui additionnaient toutes les déclarations ne sont pas corrigés ici.

## Résultats vérifiés

`GeneralCausalStateEmbedding` transporte exactement la loi jointe préfixe-histoire/état par l’injection, puis conserve les lois de transcript, de préparation et les valeurs de pire cas. Le padding vers `Fin m` est choisi une fois à partir de la machine et de sa borne de cardinalité, avant tout label, préparation et politique; les états hors image n’interviennent pas dans la dynamique atteignable. La chronologie reste action depuis l’histoire observable, puis observation et mise à jour conjointes; l’état est la seule mémoire persistante de la machine.

`GeneralCausalStateBudget` définit réellement l’union dépendante des budgets `k ≤ m`. Avec `L` non vide, une machine à zéro état est impossible par normalisation de l’encodeur. Le padding établit l’égalité des ensembles de valeurs avec le problème sur `Fin m`, donc des vrais infimums; la formule spectrale et l’atteinte suivent pour `m>0`, `T≥2`, `|L|=mq+r` et une action neutre. L’atteinte utilise une machine commune d’état `Fin m` qui contrôle toutes les préparations et politiques.

`GeneralCausalStability` établit la contraction et l’induction sur la loi jointe préfixe/état. Pour des lignes d’encodeur et de transition distantes au plus `α` et `β`, la distance TV des transcripts est au plus `α+Tβ`, uniformément pour chaque préparation et toute politique comportementale adaptative réelle. La politique est évaluée sur la même histoire observable dans les deux machines, ce qui évite un terme d’erreur supplémentaire.

`GeneralCausalRationalApproximation` utilise des lois rationnelles non négatives et exactement normalisées. Chaque ligne est approchée avec son support nul préservé exactement. Un seul noyau rationnel commun approche toutes les lignes et donne une borne uniforme sur toutes les préparations réelles et toutes les politiques comportementales réelles; aucune grille d’adversaires n’est substituée au supremum.

`GeneralCausalRationalMinimax` définit les vrais infimum et supremum sur les machines rationnelles exactement normalisées. L’approximation uniforme arbitrairement précise et G041 donnent les mêmes valeurs spectrales pour l’infimum rationnel du pire cas TV et le supremum rationnel du succès constant. Les bornes en `ε` portent sur une machine rationnelle commune, mais aucune atteinte rationnelle exacte n’est affirmée. La portée spectrale conserve `m>0`, `T≥2`, `L` non vide, `|L|=mq+r` et l’action neutre de G041.

`GeneralCausalFiniteSeed` définit une vraie récursion jointe sur `K × (History × S)`. Le seed est tiré une fois indépendamment de la préparation et du tirage de l’encodeur, est conservé à chaque tour, sélectionne la politique conditionnelle, et n’est jamais passé à la machine. Le théorème de mélange est prouvé depuis cette récursion. `GeneralCausalFiniteSeedMinimax` prend le supremum sur toutes les tailles `k` et toutes les lois, politiques conditionnelles et préparations indexées par `Fin k`; la convexité TV donne la borne supérieure, et le seed ponctuel la borne inverse. Les vrais extrema/minimax héritent alors de G041. Le code ne prouve pas une représentation générale des mémoires privées mises à jour ni une réduction universelle de toute stratégie à une politique comportementale unique; ses commentaires et les revues Luna gardent ces obligations ouvertes.

## Consultation abstraite et frontière

La revue Claude fournie est auxiliaire et ne sert pas de prémisse Lean. Sa construction finie peut être lue sous la normalisation explicite de `μ` présente dans `Δ(D)`: les identités `W(vide)=1` et `Rπ=W` utilisent cette normalisation, même si la construction locale de `V` évite une division. Les références à Kuhn et Aumann n’établissent pas l’antériorité sans audit de textes primaires. Le cas mesurable, les seeds arbitraires et les mémoires privées mises à jour demeurent analytiques ou ouverts, non compilés par les sept sources.

Restent également ouverts l’identité spectrale aux horizons `T=0/1`, les variantes d’interface et les objectifs sans action neutre, les profils/énergies historiques et les obligations FCL-071, NP53.2–6, hauteur, Presburger, corps minimal et exigences pondérées. Aucun résultat ici n’établit nouveauté ni antériorité externe. Le goal intégral reste actif.

## Traçabilité des sources finales

Les sept empreintes examinées sont consignées dans `independent_research_review.json`. Le baseline local est `c0190ba3e80598193d72674fe0f0d2c9d73c1eb6f2cd403149a9fbfe4bb953cd` et le snapshot du registre est `b8ae554bbbfdef0256acbd4a29b593f4e522c5a60ef119926fb6e20252548e31` (262 affirmations, 43 jalons formels au baseline G041). Le manuscrit 0.18 et son PDF de 43 pages restent intacts. Aucun audit primaire extérieur n’a été fait pour cette revue; aucun résultat de la réponse Claude n’est adopté comme preuve compilée.
