# Revue indépendante finale de recherche — G043

Statut : `PASS_G043_INDEPENDENT_RESEARCH_REVIEW`  
Relectrice : Luna Max  
Date : 14 octobre 2026

## Portée examinée

J’ai relu les huit sources Lean finales de G043, leurs hypothèses de modèle et leurs dépendances mathématiques directes. Les huit empreintes sont reprises dans `independent_research_review.json`. Chaque source vivante a aussi été rapprochée d’un reçu de compilation réussi portant la même empreinte, un snapshot identique, `source_unchanged_during_compilation = true` et un journal vide. La compilation n’a pas été relancée pour cette revue. Le parseur source G043, qui retire les commentaires imbriqués et contrôle les déclarations, compte 71 théorèmes/lemmes uniques au total : 9, 19, 4, 4, 9, 10, 11 et 5 selon l’ordre des huit sources. Aucun `sorry`, `admit`, `axiom`, `native_decide` ni `unsafe` n’a été trouvé.

## Modèle et factorisation causale

Le modèle utilise une histoire publique complète `h : Fin t → A × O`. À chaque étape, le testeur choisit une action à partir de cette histoire; ensuite la machine émet l’observation et met à jour son état via un noyau sur `O × S`. Le label de préparation ne sert qu’à l’encodage initial. L’état `S` est la seule mémoire persistante de la machine, avec le temps externe; le testeur conserve toutes les actions et observations passées. L’ordre action puis observation et le perfect recall sont donc explicites.

`GeneralCausalPolicyFactorization` sépare le poids d’une histoire préfixe en un produit des probabilités d’action du testeur et un poids environnemental interventional obtenu en imposant les actions inscrites dans l’histoire. Le second facteur somme les chemins de la mémoire de la machine tout en gardant le noyau joint observation/état. Ce n’est pas une loi conditionnelle sur une histoire observée, donc la factorisation reste valable quand le poids d’action d’une histoire est nul. La sommation sur l’état, puis sur le label avec une préparation normalisée, donne les facteurs transcript et préparation. Le facteur du testeur ne dépend ni du simulateur, ni du label, ni de la préparation.

## Task A : mélange initial de tables vers une politique commune

`GeneralCausalTableRealization` définit la masse `W` des tables déterministes compatibles avec les actions déjà observées et la masse `V` des tables compatibles qui choisissent l’action suivante. La normalisation `∑ₐ V = W` permet de poser `π = V/W` lorsque `W > 0`; à masse nulle, un témoin d’action `a0 : A` fournit le repli. Le lemme `W·π = V` couvre aussi ce cas nul sans diviser par un poids environnemental ni par une probabilité conditionnelle d’histoire. Par récurrence, le poids de réalisation de `π` est `W`.

La loi de tables d’entrée est une véritable distribution finie normalisée. Le calcul de la masse d’une histoire montre que son mélange causal est égal à la loi de la politique construite, d’abord sur le préfixe conjoint histoire/état puis sur le transcript et toute préparation `ρ`. `π` dépend seulement de la loi initiale sur les tables et du repli `a0`; les mêmes théorèmes la fixent avant tout choix du simulateur, du label ou de la préparation. Les hypothèses de cardinalité n’exigent pas `Nonempty O` dans les modules de factorisation et de réalisation; le repli utilise le témoin d’action `a0`.

## Graine mesurable : intégrales des lois conditionnelles réelles

`FiniteMeasureDistribution` définit le pushforward fini par les mesures réelles des fibres mesurables de `f`. L’intégrabilité de `ω ↦ K(f ω)(x)` est dérivée du caractère fini et mesurable de cette fonction et de `0 ≤ K(d)(x) ≤ 1`, borne qui découle de la normalisation de chaque loi conditionnelle. Le théorème intégral égale ensuite l’intégrale à la mixture par pushforward; la non-négativité et la normalisation de la loi intégrée sont prouvées. `FiniteDistributionMeasure` construit en retour une vraie mesure finie par somme de Dirac pondérées et retrouve exactement la distribution finie initiale.

`GeneralCausalMeasurableTester` utilise ces résultats pour définir les lois du préfixe, du transcript et de la préparation comme intégrales des vraies lois causales conditionnelles à la table choisie par la graine. L’égalité avec la loi pushforward finie est une conclusion de la preuve, pas la définition de départ. Les lois considérées sont les marginales observables après intégration du seed, et pour les préfixes la loi conjointe histoire/état. Aucun espace-produit `Ω × paths` n’est introduit comme définition de la loi. Le testeur ne reçoit ni machine, ni label, ni état; la même mesure de seed est intégrée dans les deux machines, ce qui formalise le seed indépendant dans ce modèle.

## Task B : politique comportementale vers table indépendante

`GeneralCausalTableProduct` donne une loi produit normalisée sur toutes les coordonnées des tables de décision, y compris celles qu’une exécution donnée ne visitera pas. Les nœuds effectivement visités ont des temps distincts; le lemme de cylindre pour une application injective donne donc exactement le produit des probabilités comportementales sur les actions du chemin, sans hypothèse de positivité. Le poids de compatibilité de cette loi produit est le poids de réalisation comportemental. En le combinant avec la factorisation, le module obtient l’égalité exacte de la loi préfixe/état, du transcript et de toute préparation entre la politique et son unique table seed indépendante.

Cette direction établit l’inclusion inverse de Task B pour les tables contingentes finies. Elle ne repose pas sur une grille ou une approximation flottante et ne choisit pas la loi des tables après avoir vu le simulateur.

## Extrema mesurables et ordre des quantificateurs

`MeasurableSeedCase` contient un type de seed dans l’univers déclaré `Type u`, sa tribu et sa mesure de probabilité, un testeur à coordonnées mesurables et une préparation séparée. Pour un simulateur fixé, `measurableSeedWorstCaseError` est le vrai `sSup` de toutes les valeurs de ces cas; `measurableSeedMinimaxError` est le vrai `sInf` de ces supremums sur les machines. Le théorème d’égalité des ensembles de valeurs montre dans les deux sens que chaque cas mesurable a la même erreur qu’une politique comportementale et que chaque politique/préparation apparaît déjà comme un cas mesurable à graine finie. Les résultats sur les préparations ramènent ensuite le supremum aux préparations ponctuelles. L’ordre reste donc : un même simulateur est fixé, puis l’adversaire choisit le seed, le testeur et la préparation.

La formule spectrale et l’atteinte minimax sont transportées par égalité des valeurs, en reprenant le simulateur commun de la preuve précédente. Le simulateur optimal n’est pas choisi après le seed ou le testeur. Les résultats spectraux utilisent leurs hypothèses explicites, notamment `0 < m`, `2 ≤ T`, la cardinalité des labels et l’action neutre requise.

## Domaine rationnel, union des budgets et loi terminale

`GeneralCausalRobustTerminal` définit l’infimum sur la véritable union des `StateBudgetMachine` de tailles `k ≤ m`, avec la propriété `RationalMachine` qui impose des poids rationnels à chaque ligne d’encodage et de transition tout en gardant chaque loi exactement normalisée. La borne supérieure provient d’une machine rationnelle à budget exact `m`, obtenue arbitrairement près du minimax spectral réel; la preuve donne un même choix avant tous les seeds et préparations, et une garantie uniforme pour les testeurs mesurables. Elle ne prétend pas qu’un minimiseur rationnel est atteint.

Pour la borne inférieure, chaque machine de budget `k ≤ m` est complétée à `m` états par padding, qui préserve le pire cas; la borne spectrale s’applique alors et le pire cas mesurable est identifié au pire cas comportemental. Cela prouve l’égalité de la vraie infimum rationnelle sur l’union des budgets avec la valeur spectrale et l’infimum réel au budget `m`. L’approximation rationnelle et le padding sont deux arguments distincts, sans supposer que le padding de l’optimiseur soit rationnel.

## Limites conservées

La preuve traite les testeurs représentés par une graine initiale qui fixe une table déterministe complète, ainsi que les lois marginales obtenues en intégrant cette graine. Elle ne formalise pas une dynamique générale de mémoire privée mise à jour; la possibilité de représenter toutes ces dynamiques par le modèle actuel reste ouverte. Aucune loi jointe complète `Ω × paths` n’est définie ni revendiquée. Les univers de seed dans le vrai supremum sont ceux du `Type u` déclaré. Enfin, cette revue établit la cohérence des résultats formalisés et de leurs hypothèses, mais ne constitue pas un audit des textes primaires ou une conclusion de nouveauté. L’obligation générale sur les graines privées et les mémoires mises à jour demeure explicitement ouverte.

## Conclusion

Pour le périmètre G043 relu, je ne relève aucune lacune bloquante. Les réductions passent par des lois normalisées et des identités exactes aux histoires nulles; les intégrales sont celles des vraies lois conditionnelles; les tables produit ont des coordonnées indépendantes; les extrema sont définis par les `sSup`/`sInf` réels demandés et l’ordre du choix du simulateur est préservé. L’approximation rationnelle au budget exact et la borne par padding couvrent séparément l’infimum sur tous les budgets `k ≤ m`. La revue reste limitée aux objets formalisés ci-dessus et ne ferme pas les obligations sur mémoire privée mise à jour, construction d’une loi jointe seed/parcours ou nouveauté.
