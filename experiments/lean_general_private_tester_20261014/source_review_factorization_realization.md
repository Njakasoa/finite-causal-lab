# Revue scientifique partielle — factorisation et réalisation par tables

Date : 14 octobre 2026  
Relectrice : Luna Max  
Statut : revue de portée et de validité mathématique du source; elle ne constitue pas une revue globale du lot. Aucune compilation n’a été relancée.

## Sources inspectées

- `formal/degree_six/DegreeSix/GeneralCausalPolicyFactorization.lean` — SHA-256 `f4cf395e935d02b7845f7c02bf3fd5c01f504bd015291ddd849e77f9876d6294`.
- `formal/degree_six/DegreeSix/GeneralCausalTableRealization.lean` — SHA-256 `5a165f10a70a6733a254245cc3cee5e20b2c949a9d2c14aa984bd34d169d5f62`.
- Définitions importées contrôlées en lecture : `GeneralCausalModel.lean`, `GeneralCausalExecution.lean` et `CausalFiniteProbability.lean`.

## Modèle effectivement formalisé

À chaque temps `t`, l’action est tirée de `π t h` à partir de l’histoire publique complète `h : Fin t → A × O`. Ensuite seulement, la machine tire le couple `(observation, état suivant)` depuis `M.transition t s a`. L’encodage initial dépend du label `i`; le seul état persistant de la machine est `S`, le temps étant externe. Le testeur conserve l’intégralité des actions et observations passées. Cela formalise l’ordre action puis observation et le perfect recall du testeur dans ce modèle à horizon fini.

## Résultat de factorisation

Le coefficient `realizationWeight π k h` est le produit des probabilités des actions affichées dans `h`, chacune évaluée au préfixe public correspondant. Le coefficient `environmentWeight M i k h s` somme les poids de tous les chemins d’états de la machine qui auraient émis les observations affichées si les actions de `h` avaient été imposées. La récurrence préserve le noyau joint `Observation × State`; elle ne remplace pas une loi conditionnelle sur une histoire observée, qui pourrait être de probabilité nulle.

Le théorème `prefixLaw_factorization` établit exactement

`prefixLaw M π i k (h,s) = realizationWeight π k h * environmentWeight M i k h s`.

La sommation sur l’état courant donne `transcriptLaw_factorization`; la sommation sur les labels avec la loi normalisée `ρ` donne `preparationLaw_factorization`. Le facteur du testeur est séparé et ne dépend ni de `M`, ni de `i`, ni de `ρ`.

## Réduction d’une loi de tables à une politique comportementale

Pour une loi finie normalisée `μ` sur les politiques déterministes complètes, `tableCompatible d k h` signifie que la table `d` prescrivait chacune des actions déjà inscrites dans `h`. `compatibleWeight μ k h` est la masse des tables compatibles; `compatibleActionWeight μ t h a` est la masse compatible qui prescrivait ensuite `a`.

La preuve établit `∑ a, V(t,h,a) = W(t,h)`, `0 ≤ V ≤ W`, puis construit une politique par `V/W` lorsque `W>0`. Aux histoires de masse nulle, elle choisit le témoin explicite `a0 : A`. L’identité `W·π=V` reste vraie à masse nulle, car `V=0` y est démontré; aucune division par un poids d’environnement ou par une probabilité d’histoire conditionnelle n’intervient. Par récurrence sur la longueur, le poids de réalisation de la politique obtenue est exactement `W`.

Pour une table déterministe, `realizationWeight_deterministic_eq_indicator` donne l’indicatrice de compatibilité. La somme des lois causales de ces tables est donc `compatibleWeight·environmentWeight`, et `prefixLaw_policyFromTables` montre l’égalité exacte des lois conjointes observables-histoire/état pour la politique construite et le tirage privé d’une table. Les corollaires donnent les marginales transcript et préparation. La politique est définie à partir de `μ` et `a0` seulement; les théorèmes la réutilisent pour tout `M`, tout label `i` et toute loi `ρ` du même modèle.

## Conditions et portée

- La loi `μ` est une vraie `Distribution` finie : non-négativité et normalisation sont des données explicites. La normalisation est nécessaire au poids initial compatible égal à 1.
- Aucun `Nonempty O` n’est ajouté dans ces résultats. La construction exige le témoin `a0 : A` pour définir le repli aux histoires nulles; c’est un témoin d’action, pas une hypothèse d’observation non vide.
- L’égalité traite les lois de préfixe sur `History × S`, puis leurs marginales. Elle ne prétend pas représenter un état privé mis à jour du testeur.
- La factorisation/réalisation prouve l’équivalence comportementale d’une loi finie sur des tables complètes. L’extension d’une graine arbitraire à valeurs dans un espace mesurable est auditée dans une note distincte; les extrema mesurables, la réalisation produit Task B et la loi terminale conjointe demeurent hors de cette revue partielle.

## Conclusion provisoire

Pour le modèle précis `Machine`/`Policy` ci-dessus, la factorisation et la réduction des mélanges finis de tables à une politique comportementale commune sont mathématiquement cohérentes, y compris aux histoires nulles et pour les lois conjointes préfixe/état. Je n’ai pas relevé de lacune dans les identités examinées. Ce constat porte sur les sources et hypothèses listées; il ne constitue ni une preuve d’antériorité ou de nouveauté, ni une revue des conséquences minimax encore en cours. La compilation annoncée des deux sources n’a pas été vérifiée à nouveau ici.
