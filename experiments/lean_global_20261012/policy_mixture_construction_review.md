# Revue locale — réduction exacte des testeurs indépendants

Revue de l’auteur, 13 octobre 2026. Aucun tiers ou sous-agent sollicité. Huit modules de preuve nouveaux et un audit ; 34 théorèmes supplémentaires. Aucun des 292 fichiers d’entrée gelés au jalon018 n’est modifié. Le rapport final du rejeu intégral, et lui seul, valide ce jalon.

## Interface et quantificateurs

Les lois `Distribution` restent des probabilités réelles finies normalisées, sans positivité stricte exigée. Le modèle comporte exactement trois tours, avec action avant observation et historique complet des couples précédents. L’encodeur reçoit le label une fois ; le noyau reçoit uniquement le temps externe, l’état courant et l’action. Toute mémoire persistante de la machine reste dans son type d’état. Les tirages privés frais de la machine et les tirages du testeur sont indépendants.

Pour tous types finis Action, Observation et State, toute machine M, tout label i et toute politique comportementale π, le théorème `transcript_policy_mixture` donne

    transcriptLaw M π i = bind (policyMixture π) (fun d => transcriptLaw M (deterministicPolicy d) i).

La loi `policyMixture π` est définie avant de choisir M ou i et ne dépend que de π. Les trois tables indépendantes assignent une action à chaque historique possible de leur tour, même de probabilité nulle. Leurs poids sont des produits finis des noyaux d’action. La normalisation, toutes les marginales et l’identité d’évaluation d’une table sont démontrées. L’assemblage des tables et les développements des transcripts relient le mélange aux lois originales, sans redéfinir celles-ci par le résultat souhaité. Les échanges entre tirages indépendants sont prouvés par permutation des sommes finies.

La borne TV utilise le même mélange de tables pour deux machines, avec éventuellement des types d’état différents. La source idéale randomisée n’est pas supposée être une masse de Dirac. Aucune division par la probabilité d’un historique, ni hypothèse de support positif, n’intervient.

## Graines persistantes du testeur

`FiniteSeededTester` définit une exécution jointe : la graine ξ est tirée selon ρ indépendamment de `initialLaw M i`, puis reste dans une composante appartenant au testeur. À chaque tour, le testeur exécute la table d(ξ) sur son historique. Le noyau original de M n’a aucun argument ξ et aucun état supplémentaire. Une identité démontrée depuis les noyaux de cette exécution ramène la loi finale au mélange des transcripts à programme fixé.

`FiniteMeasureProjection` accepte tout type Ξ muni d’un espace mesurable et toute mesure μ avec `IsProbabilityMeasure μ`, sans finitude de Ξ. Le programme f vers un type fini D doit satisfaire explicitement `∀d, MeasurableSet (f ⁻¹' {d})`. Le poids de d est μ.real de sa fibre ; normalisation et identité

    ∫ξ g(f ξ) dμ = Σd projection(μ,f)(d) * g(d)

sont démontrées. L’intégrabilité est déduite des indicatrices mesurables, des constantes et de la probabilité totale finie. Aucun contenu de mesure externe ou hypothèse implicite sur la mesurabilité des fibres n’est ajouté.

`MeasurableSeededTester` définit la loi de transcript par projection sur les programmes finis et prouve que chacune de ses probabilités est l’intégrale de la probabilité obtenue en exécutant le programme fixé. Cela couvre les graines infinies indépendantes observables seulement à travers leur programme déterministe à trois tours. Il ne s’agit pas d’une formalisation de tout langage de programmation interactif ; l’interface du testeur est la fonction mesurable vers les tables complètes.

## Valeur maximale D6

Pour tout q naturel, Label=Action=Observation=Fin(16q+10), State=Fin16. Le cas q=0 est inclus. Pour toute machine M, les théorèmes de `CausalDeterministicReduction` prouvent :

- l’erreur maximale comportementale est le supremum fini des erreurs déterministes ;
- un label i et une table d atteignent exactement cette valeur ;
- chaque testeur à graine indépendante finie ou mesurable a une erreur inférieure ou égale à cette valeur ;
- pour tout espace probabilisé fixé, le programme constant d est mesurable et atteint cette valeur ; le supremum sur tous les programmes à fibres mesurables est donc égal au supremum comportemental original.

Les non-vacuités et bornes sont démontrées ; aucun supremum vide ou non borné n’est utilisé. L’ensemble des tables peut être très grand mais sa finitude suffit, sans l’énumérer numériquement. La graine reste une ressource privée du testeur, jamais une graine commune externe donnée à l’encodeur et au simulateur. Cette distinction préserve la réserve historique FCL036.

L’égalité porte sur les valeurs maximales. Ce jalon ne construit pas de politique comportementale reproduisant chaque mélange de tables fixé pour chaque machine. Cette construction inverse n’est pas nécessaire à l’égalité prouvée, qui utilise une majoration uniforme et un programme constant atteignant la borne.

## Vérification et conservation

Le vérificateur reprend les 195 modules du rapport018 contrôlé par empreinte, puis ajoute les neuf nouveaux modules, dans l’ordre de dépendance. Il contrôle 27 générateurs avec `--check`, neuf dépendances Git figées et 1125 déclarations auditées. Les seuls axiomes admis sont `propext`, `Classical.choice` et `Quot.sound`. Les sources, journaux et objets compilés sont contrôlés par empreinte. Deux lots séquentiels sont chacun limités à 590 secondes ; chaque compilation à 540 secondes, un processus Lean et deux threads. La durée cumulée peut dépasser dix minutes.

Les échecs de développement sont conservés : sens d’une égalité de Dirac, produits finis, instances DecidableEq, réécritures dépendantes, composition de projections et ancien nom déprécié de somme d’intégrales. La tentative357 a été interrompue après 147,706s pour diagnostiquer une inférence de sous-type trop coûteuse ; la tentative358 avec limite réduite et profil de commandes a identifié le terme. L’annotation explicite du type du programme supprime l’ambiguïté. Les placeholders d’élaboration dans les journaux échoués ne sont pas des preuves acceptées. La tentative342 de CausalTableExecution a été lancée prématurément avant validation de FiniteTableLaw ; elle a échoué sur un objet absent. L’incident est archivé dans `policy_mixture_dependency_order_issue.json`. Toutes les dépendances ont ensuite été recompilées proprement avant le rejeu séquentiel.

Les 292 entrées du jalon018, les 4976 fichiers historiques protégés, toutes les 262 affirmations scientifiques et les 21 anciennes entrées formelles sont préservés. Le registre ajoute seulement un jalon formel après réussite. Manuscrit et PDF restent inchangés, tout en local.

## Obligations ouvertes

Purification de l’encodeur et forme normale causale par calendriers ; formule spectrale ν(A)⁻³ avec composantes et cellules nulles ; transport des actions modulaires et identité ε_q=1−M_q⁻³. Les limites inverses cubiques tensorielles ne sont pas encore des limites de succès causal. Dérivées/hessienne explicites, autres conséquences arithmétiques et de rigidité et rattrapage intégral des affirmations historiques restent ouverts. Les énoncés D6 à trois tours et seize états ne ferment pas les résultats historiques sur tous les formats IG. Aucune priorité historique nouvelle n’est établie.
