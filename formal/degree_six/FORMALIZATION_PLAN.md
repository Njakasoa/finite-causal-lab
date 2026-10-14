# Objectif de rattrapage formel — 12 octobre 2026

Instruction de l'utilisateur : finir PB global et le raccord asymptotique,
formaliser intégralement l'avancement avant de reprendre les recherches,
puis formaliser en parallèle avant chaque commit de recherche. Tout reste local.
L'objectif n'est pas réduit à un nombre de modules ni au prochain jalon.

## Critères de fin

1. PB compare effectivement tout profil admissible au profil canonique,
   avec ses quantificateurs et marges, sans hypothèse d'accessibilité
   `ProfileMoves` et sans borne artificielle sur une recherche de profils.
2. Un théorème Lean porte sur les véritables minima entiers du manuscrit
   et prouve `q³ (M_q − λ_q) → C` sur toute la classe `q ≡ 7 mod 45`.
   Les tests de Taylor, la domination, la stabilité, les extractions et
   les suites de récupération doivent être démontrés pour ces objets.
   Un théorème supposant ces conclusions sous d'autres noms ne suffit pas.
3. Le contrat causal et les conséquences annoncées sont raccordés aux
   objets formels. Les autres affirmations historiques démontrées du labo
   restent dans le périmètre du rattrapage ; elles ne deviennent pas
   formalisées par la seule compilation du noyau D6.
4. Les sources finales sont recompilées, les dépendances figées contrôlées,
   les axiomes de tous les théorèmes audités et les travaux historiques
   préservés. Aucun `sorry`, nouvel axiome ou `native_decide`.
5. Registre, état et notes distinguent les preuves écrites, les contrôles
   exacts et les théorèmes compilés. L'antériorité reste un audit de textes,
   pas une proposition dont Lean pourrait établir la priorité historique.

## Point 1 : PB global

| Obligation | État et preuve |
|---|---|
| Agréger support, marges de chaque couche et dual | Compilé : `PopulationAggregation` |
| Lever uniformément, y compris catégories absentes | Compilé : `PopulationLift` |
| Contrôler tous les potentiels, égalité des énergies EReal | Compilé : `PopulationEnergy`, `PopulationEquivalence` |
| Réplication et quotient pour toute borne finie | Compilé : `PopulationReplication.replication_certificate_iff` |
| Relier ces interfaces au couplage canonique physique | Compilé : `PopulationD6` |
| Identifier les énergies physiques centrées et le dual non restreint pour les profils généraux | Compilé et audité : `PopulationCentering`, charges centrées et marges normalisées explicites |
| Symétrie entre modes, mélanges rationnels et terminaison des transferts | Compilé et audité : `PopulationModes`, `PopulationTermination`, `PopulationInvariants` ; chaîne construite sans borne de recherche |
| Effacement des dénominateurs et réalisation des populations entières | Compilé et audité : `PopulationDenominators`, `PopulationRealization`, `PopulationFirstPhase` ; couplage étiqueté réel, pas cellules entières CP |
| Équilibrage des degrés dans chaque bloc du clone | Compilé et audité : `LabelComparison`, `IntegerBlockBalancing`, `LabelBlockBalancing`, `CloneBlocks` ; bornes et sommes de degrés conservées |
| Justifier deux niveaux consécutifs et la divisibilité des comptes marqués | Compilé et audité : `BalancedBlockCounts`, `D6BlockArithmetic`, `D6PartitionCounts` |
| Identifier le quotient équilibré au profil canonique et conclure PB pour tous les profils CP | Compilé et audité : quotient, `PopulationGlobalPB`, `LabelGlobalPB`, `PhysicalGlobalPB`, `GlobalPBMain` ; tous profils sous conditions CP explicites, sans accessibilité supposée |
| Déduire les conditions CP des vrais plans et atteindre le minimum global réalisé | Compilé et audité : `LayerMoments`, `PlanProfileConditions.realized_global_profile_minimum`, pour tout q≥97, q%45=7 |
| Construire CP pour tout profil satisfaisant les conditions | Compilé et audité : FiniteAssignment, BinarySchedule, IntegerSchedule, CentralIntegerConstruction, ProfileConstruction ; équivalence pour tout profil réel D6 et tout q%45=7, comptes nuls inclus, raccord aux vrais tenseurs entiers |

La réplication compilée est une équivalence constructive de certificats à
seuils `R` et `sR`, pour tout `R` réel et tout entier `s>0`. Elle ne suppose
ni existence d'un minimiseur ni finitude de tous les concurrents. Elle ne
doit pas être citée comme une identité déjà formalisée entre deux infima
EReal qui n'ont pas encore été définis dans cette interface.

## Point 2 : limites des normes tensorielles

| Obligation | État |
|---|---|
| Définir norme ℓ3, domaine entier, relaxation et minima | Compilé et audité : TensorNorm, TensorContinuity, TensorDomains, TensorMinima ; maxima et minima atteints, marges entières préservées, λ_q≤M_q |
| Caractériser le maximiseur scalaire réel et le relier au raccord `45/128` | Compilé et audité : ScalarMaximum, ScalarParameter ; existence, unicité, maximum global et limite de la suite construite sans stationnarité supposée |
| Équilibrer les véritables marges sans augmenter la norme | Compilé et audité : TensorPermutation, TensorMarginBalancing, TensorBalancedDegrees ; terminaison, six marges q et dix q+1 par mode, minimum relaxé atteint dans ce sous-domaine |
| Identifier le vrai minimum relaxé au quotient scalaire | Compilé et audité : TensorTwoLevelTest, TensorScalarLower, TensorWeightedNorm, TensorReferenceWeighted, TensorRelaxationScalar ; égalité exacte pour tout q≥6, norme réelle de référence et λ_q/q→1 |
| Raccorder les plans entiers CP aux véritables tenseurs et contrôler la norme par les marges | Compilé et audité : TensorPlanBridge, TensorBounds |
| Construction entière uniforme et erreurs de cellules/degrés | Compilé et audité : MixedBinarySchedule, VariableIntegerSchedule, UniformRoundingArithmetic, UniformFloorTensor, UniformResidualRepair, UniformReferenceRemainder, UniformRoundedTensor ; tout q≥7200, marges exactes, positivité q/7200, erreurs<2880 |
| Majoration entière préalable uniforme de la norme en q⁻³ | Compilé et audité : TensorIntegerNormUpper.integer_norm_gap_upper ; tous les q≥7200, C0 exact du manuscrit, véritable minimum entier et vraie relaxation |
| Courbure globale et contrôle du bord des simplexes | Compilé et audité : TensorGlobalCurvature, domaine fermé entier, trois vecteurs indépendants, constantes14155776 et83165184 |
| Localisation de tous les maximiseurs à limite centrale positive | Compilé et audité : TensorMaximizerLocalization, TensorPositiveSequence ; constante κ construite depuis la limite, distance cubique O(q⁻²), intériorité finale uniforme |
| Développement de λ_q autour de la moyenne q+5/8 | Compilé et audité : ScalarReferenceExpansion ; erreur≤2/q, limite q(λ_q−q−5/8)=2025/16384 |
| Offsets des marges totales de tous les quasi-minimiseurs | Compilé et audité : TensorOneModeTest, MarginPerturbation, TensorMarginVariance, TensorNearMarginOffsets, NearMarginOffsetFamily ; famille finie commune pour tous les q≥6 et K≥0, sans centralité supposée |
| Lissage effectif et famille finie commune | Compilé et audité : TransferWindowEnergy, TensorSmoothingHistory, TensorSmoothingRealization, FiniteSmoothingWords, NearIntegerSmoothing ; longueur≤24N², opérateur effectif, tous les tenseurs proches et q≥6 |
| Adjoint, matrices bistochastiques, défaut cubique et test ramené | Compilé et audité : TensorSmoothingAdjoint, TensorSmoothingMatrices, CubicMixing, WeightedCubicDefect, StochasticCubicDefect, SmoothingScalarTest ; ordre correct, coefficient positif commun, frontière incluse, véritable λ_q |
| Normalisation indépendante et seuil uniforme de perte cubique | Compilé et audité : TensorProfileNormalization, ScalarLevelGap, CubicNormGapExclusion, StochasticLevelLoss ; modes nuls inclus, écart≥45/(1024q) pour q≥40 |
| Absence de mélange entre niveaux et groupes initiaux construits | Compilé et audité : NoCrossLevelMixing, NearNoCrossSmoothing, SmoothingMarginMatrix, StochasticLevelPartition, SeparatedGroupMargins, NearSeparatedGroups ; tous les tenseurs proches, seuil uniforme, comptes six/dix et sommes 6q,10(q+1) |
| Centralité de tous les tenseurs proches dans leurs groupes dérivés | Compilé et audité : LayerChordDefect, NoncentralNormGap, NearIntegerCentrality ; cellule extérieure entière ⇒ perte≥(45/1024)²/(4q²), tous les vrais minimiseurs inclus |
| Équilibre individuel de tous les tenseurs proches | Compilé et audité : WeightedPerturbationAlgebra, TensorModePerturbation, NearModeResidualBound, CentralTypeResidual, ScalarDegreeIntervals, NearIndividualBalance ; résidus²≤131072K/q², saut entier≥1/8, seuil commun |
| Alignement canonique et deux couches effectives | Compilé et audité : CanonicalGroupAlignment, CanonicalCentralLayers ; permutations construites, norme/masse/marges conservées, aucune positivité des cellules ajoutée |
| Bornitude et famille finie des profils de première couche | Compilé et audité : FirstLayerStability, FiniteFirstLayerProfiles ; δ²≤33554432K, grille exacte de pas1/45, famille commune indépendante de q |
| Compacité, sous-suites et identification des marges limites | Compilé et audité : CentralLayerCompactness, IntegerMinimizerExtraction, LayerLimitFeasibility ; couches et gap réels extraits conjointement, profil constant et marges limites exactes |
| Expansion exacte des vrais tenseurs en amplitudes et reste cubique | Compilé et audité : TensorAmplitudePolynomial, TensorAmplitudeTestLimit ; identité exacte, contrainte des cubes et reste cubique explicite |
| Normalisation indépendante des vrais tests et correction asymptotique | Compilé et audité : CubeNormalizerLimit, TensorAmplitudeCentering, TensorAmplitudeTestNormalization ; admissibilité déduite, correction du produit de trois facteurs démontrée |
| Limites scalaires et résidu stationnaire dans les tests | Compilé et audité : ReferenceAmplitudeLimits ; cubes et produits→1/16, q·résidu→−(45/2048)δ, sous-suites divergentes incluses |
| Amplitudes des vrais maximiseurs, compacité et centrage limite | Compilé et audité : MaximizerAmplitudes, PositiveMaximizerCompactness ; q²(p/y−1) borné, κ et borne de profil déduits, centrage imposé par les trois contraintes de cubes |
| Identité exacte normalisée et valeur limite des vrais maximiseurs | Compilé et audité : UnitAmplitudeRescaling, UnitAmplitudeLimits, CentralMaximizerValueLimit ; reste cubique explicite et tendant vers zéro, aucune limite de Taylor supposée |
| Majoration et vraie limite de norme à limite centrale positive | Compilé et audité : PositiveCentralGapUpper, CentralFiniteEnergyLimit, PositiveCentralEnergy ; borne de toute la suite, finitude énergétique déduite, q³(ν(A_q)−λ_q)→γ·energy(C,δ) |
| Dérivées/hessienne explicites dans les coordonnées cubiques | Ouvert ; le raccord de limite précédent utilise une identité polynomiale exacte et ne revendique pas une formalisation de ces dérivées |
| Minoration variationnelle par les vrais tests | Compilé et audité : CentralAmplitudeLowerTests, LayerLimitFeasibility ; energy(C,δ)≤L/γ, faisabilité limite déduite, cellules limites nulles incluses |
| Extraction des vrais minimiseurs et profil constant | Compilé et audité : CanonicalMinimizerSequence, FiniteProfileSubsequence, CentralLayerCompactness, IntegerMinimizerExtraction ; choix des minimiseurs, sous-suite strictement croissante, profil exactement constant, compacité conjointe des couches et du vrai gap |
| Conditions CP des vrais profils entiers | Compilé et audité : CanonicalProfileFeasibility ; bornes de degrés, centrages de mode et haut déduits, RealizesProfile et PB raccordés |
| Minoration asymptotique sur toute la classe q≡7mod45 | Compilé et audité : IntegerGapClusterLower, IntegerGapGlobalLower ; pour tout ε>0, finalement q³(M_q−λ_q)>γE_*−ε ; aucune hypothèse structurelle ou de convergence dans l’énoncé final |
| Approximation positive rationnelle du candidat | Compilé et audité : RationalCouplingData, RationalPositiveApproximation ; paramètres rationnels dans l’intervalle, régularisation rationnelle, borne énergétique arbitrairement proche |
| Effacement des dénominateurs et récupération entière au profil exact | Compilé et audité : RationalCouplingIncrement, ExactProfileRecovery ; D=45m, graine de résidu et incréments naturels, masse/support/marges et profil exact pour tous les indices |
| Convergence de toute la récupération et majoration des vrais minima | Compilé et audité : ExactProfileRecoveryLimits, IntegerGapGlobalUpper ; numérateur fini divisé par q, pas de restriction à un seul résidu, tous les grands q≡7mod45 |
| Limite globale sur toute la classe de congruence | Compilé et audité : IntegerMinimumLimit ; q³(M_q−λ_q)→γE_θ pour les vrais minima, seuil ε commun et toute suite divergente dans la classe, degré minimal exactement six |
| Positivité des vrais minima et premier ordre entier | Compilé et audité : TensorMinimumFirstOrder ; positivité pour tout q, M_q/q→1 sur tous les paramètres |
| Factorisations et deux limites tensorielles inverses cubiques | Compilé et audité : InverseCubeAlgebra, TensorInverseCubeLimits ; limites3C sur toute la classe D6, seuil ε commun ; aucune interprétation causale supposée |
| Lois finies et sémantique causale à trois tours | Compilé et audité : CausalFiniteProbability, CausalThreeRoundModel ; lois normalisées, action puis observation, état unique, transcript complet, TV et mélanges de préparations |
| Définition indépendante du minimax causal D6 | Compilé et audité : CausalD6Contract ; inf machine commune puis sup labels/politiques comportementales, seize états, bornes0/1 ; réduction des graines persistantes encore ouverte |
| Réduction opérationnelle, formule spectrale et identification du succès à M_q⁻³ | Ouvert ; non déduite de la seule définition du modèle causal |
| Autres conséquences arithmétiques et de rigidité, rattrapage historique intégral | Ouvert ; les deux limites inverses cubiques seules ne ferment pas ce périmètre |

## Discipline pour la suite

- Ne pas reprendre les pistes de nouveaux supports tant que ce rattrapage
  n'est pas achevé.
- Toute avancée de recherche suivante vient avec son énoncé Lean et une
  preuve compilée avant le commit. Ne pas remplacer cette obligation par
  un test Python, un solveur ou une compilation sans correspondance avec
  l'énoncé scientifique.
- Utiliser le rejeu complet courant, qui refuse les modules Lean non
  enregistrés, et l'étendre lorsque la chaîne s'allonge. Préserver les
  tentatives échouées, sources, commandes et empreintes.
- Ne pas marquer l'objectif terminé tant qu'une obligation explicite reste
  ouverte, même si les sous-lemmes disponibles compilent.

Le rejeu intégral validation_003 passe :61modules,416déclarations auditées dont68nouveaux théorèmes, sans avertissement,sorry ni nouvel axiome. Les62entrées du jalon précédent restent inchangées. PB D6 est désormais compilé pour tous les profils sous conditions explicites et tous les profils réellement réalisés, y compris contre les couplages singuliers et infinis.

Prochaine étape concrète : définir la norme multilinéaire ℓ3, le domaine entier et la relaxation conservant les marges entières ; démontrer leurs extrema. Puis stationnarité scalaire effective, courbure, stabilité, Taylor, compacité et récupération pour les suites tensorielles du manuscrit. La construction CP générale et le rattrapage historique restent dans le périmètre. Détails : experiments/lean_global_20261012/tensor_limit_obligations.md.

Dernier jalon :validation_004 PASS,71modules,500déclarations auditées dont84nouveaux théorèmes. Les objets et extrema du point2 sont définis et compilés ; le point2 complet reste ouvert. Prochaine étape : contraction de la norme sous équilibrage et identification du minimum relaxé au quotient scalaire. Les bornes d’ordre q⁻³, la stabilité, Taylor, la récupération et le reste du rattrapage demeurent des obligations.

Dernier jalon :validation_005 PASS,75modules,524déclarations auditées dont24nouveaux théorèmes. L’équilibrage des marges est réalisé par de véritables tenseurs avec contraction de norme et termine sans borne de recherche. Le minimum relaxé est atteint à marges q/q+1, avec six bas/dix hauts dans chaque mode. L’égalité avec le quotient scalaire reste ouverte : prochaine étape, test à deux niveaux et norme exacte du tenseur central. Le point2 complet et le rattrapage historique restent ouverts.

Dernier jalon :validation_006 PASS,81modules,561déclarations auditées dont37nouveaux théorèmes. L’identité scalaire de la vraie relaxation est close pour q≥6. Prochaine étape : majorant entier préalable uniforme d’ordre q⁻³, puis courbure et stabilité globale. Le point2 complet, CP général, réduction causale, conséquences et rattrapage historique restent ouverts.

Dernier jalon :validation_007 PASS,87modules,583déclarations auditées dont22nouveaux théorèmes. CP pour tous les profils D6 est clos. La construction entière préalable pour tous les q≥7200 et les estimations du point2 restent à formaliser ; prochain travail, arrondi et réparation des marges. Le raccord causal, les conséquences et le rattrapage historique restent ouverts.

Dernier jalon :validation_008 PASS,95modules,629déclarations auditées dont46nouveaux théorèmes. Construction arrondie et réparée sur tous les q≥7200, comptes nuls inclus, close. Prochaine étape : courbure globale jusqu’au bord et gradient résiduel pour le majorant de norme en q⁻³. Point2 complet, raccord causal, conséquences et rattrapage historique ouverts.

Dernier jalon :validation_009 PASS,107modules,686déclarations auditées dont57nouveaux théorèmes. Courbure globale au bord, tangente centrale exacte et majorant effectif C0/q³ clos. Stabilité, Taylor, extraction, récupération, limite tensorielle complète, raccord causal et rattrapage historique ouverts.

Dernier jalon :validation_010 PASS,116modules,725déclarations auditées dont39nouveaux théorèmes. Localisation de tous les maximiseurs pour limite centrale positive et première étape globale de stabilité des marges closes. La structure centrale équilibrée de tous les tenseurs proches et les profils de première couche restent ouverts, avant Taylor, extraction, récupération et limite complète. Objectif intégral actif.

Dernier jalon :validation_011 PASS,128modules,790déclarations auditées dont64nouveaux théorèmes et une instance de finitude. Lissage effectif fini, adjoint et matrices bistochastiques, défaut cubique et test scalaire ramené sont clos. L’exclusion asymptotique des mélanges entre niveaux n’est pas encore compilée ; structure centrale équilibrée, profils de première couche, Taylor, extraction, récupération et limite complète restent ouverts. Objectif intégral actif.

Dernier jalon : validation_012 PASS, 142 modules et 852 déclarations auditées dont 62 nouveaux théorèmes. Séparation uniforme, groupes initiaux six/dix et leurs sommes de degrés, centralité de tous les tenseurs proches dans ces groupes sont clos. L’alignement canonique et l’équilibre individuel restent ouverts, puis profils de première couche, Taylor, extraction, récupération et limite complète. Objectif intégral actif.

Dernier jalon : validation_013 PASS, 153 modules et 911 déclarations auditées dont 59 nouveaux théorèmes. Stabilité structurelle uniforme et finitude des profils de première couche closes. Taylor/hessienne, limites singulières, extraction compacte, faisabilité limite, récupération et limite complète restent ouvertes. Objectif intégral actif.

Dernier jalon : validation_014 PASS,162modules,959déclarations dont48nouveaux théorèmes. Tests inférieurs effectifs clos, sans hypothèse de Taylor ou de domination. Faisabilité limite, extraction, majoration et récupération restent ouvertes ; objectif intégral actif.

Dernier jalon : validation_015 PASS, 171 modules et 983 déclarations dont 24 nouveaux théorèmes. Extraction réelle, faisabilité et CP limites, minoration globale closes. Majoration à limite positive, récupération et limite complète restent ouvertes ; objectif intégral actif.

Dernier jalon : validation_016 PASS, 180 modules et 1014 déclarations dont 31 nouveaux théorèmes. Majoration et vraie limite de norme à couplage central positif closes, avec finitude énergétique déduite. Récupération entière et limite complète des minima restent ouvertes ; objectif intégral actif.

Dernier jalon : validation_017 PASS, 188 modules et1056déclarations dont42nouveaux théorèmes. La vraie limite tensorielle complète D6 est close ; raccord causal, conséquences, hessienne explicite et rattrapage historique restent ouverts. Objectif intégral actif.

Dernier jalon : validation_018 PASS,195modules et1091déclarations dont35nouveaux théorèmes. Limites inverses cubiques tensorielles et fondations causales closes ; raccord spectral causal, graines persistantes, hessienne explicite et rattrapage historique restent ouverts. Objectif intégral actif.

## Lean : graines indépendantes et testeur déterministe maximal — 13 octobre 2026

**La réduction exacte des testeurs est compilée.** Pour toute politique comportementale à trois tours, Lean construit une loi sur les tables déterministes, dépendant seulement de cette politique. Pour toute machine et tout label, le transcript complet est exactement le mélange de ses transcripts déterministes selon cette même loi. Les tables incluent tous les historiques, même ceux de probabilité nulle.

Une exécution explicite conserve la graine privée finie dans la mémoire du testeur, avec indépendance vis-à-vis de l’initialisation et des tirages de la machine. Tout espace probabilisé de graine, même infini, est également couvert pour un programme vers les tables dont toutes les fibres sont mesurables : la loi projetée et l’identité intégrale des probabilités de transcript sont démontrées. La machine reçoit toujours seulement temps, état et action.

Pour tout q naturel, y compris 0, et toute machine D6 à seize états, **sup comportemental = maximum déterministe = sup des programmes à graine indépendante**, pour tout espace probabilisé fixé. Un label et une table déterministe atteignent la valeur ; une graine constante les réalise. Il s’agit d’une égalité des erreurs maximales, sans construction revendiquée d’une politique comportementale équivalente à chaque mélange fixé.

Le [rejeu intégral](../../experiments/lean_global_20261012/validation_019/verification.json) valide **204 modules et 1125 déclarations auditées, dont 34 nouveaux théorèmes**, en deux lots bornés (375.578 s et 459.418 s). Aucun avertissement, sorry, admit ou nouvel axiome dans le rejeu accepté. Les 292 entrées du jalon018 et les 4976 fichiers historiques protégés sont conservés. Vingt-deux jalons formels ; toujours 262 affirmations scientifiques.

**La réduction spectrale opérationnelle reste ouverte.** Restent forme normale causale, optimalité spectrale avec composantes et zéros, transport des actions et identification ε_q=1−M_q⁻³, dérivées/hessienne explicites, conséquences arithmétiques/de rigidité et rattrapage exhaustif des affirmations historiques. Courbure au bord, majorant universel q⁻³, PB global D6 et vraie limite D6 restent compilés. Objectif intégral actif ; manuscrit/PDF inchangés, priorité historique non établie. Tout local, sans commit ni publication.

| Obligation | État |
|---|---|
| Tables aléatoires et marginales | Compilé : FiniteDistributionCalculus, FiniteTableLaw |
| Mélange commun des transcripts comportementaux | Compilé : CausalTableExecution, CausalPolicyMixture ; loi indépendante de la machine et du label |
| Exécution à graine persistante finie | Compilé : FiniteSeededTester ; aucune mémoire ajoutée à la machine |
| Graine sur espace probabilisé quelconque | Compilé : FiniteMeasureProjection, MeasurableSeededTester ; fibres mesurables explicites, identité intégrale |
| Égalité des erreurs maximales et atteinte déterministe D6 | Compilé : CausalDeterministicReduction ; tout q, toute machine, tout espace de graine indépendant |
| Représentant comportemental de chaque mélange fixé | Non construit ; non requis pour l’égalité des valeurs maximales démontrée |
| Forme normale, formule spectrale et ε_q=1−M_q⁻³ | Ouvert ; prochaine obligation opérationnelle |

## Lean : forme normale causale et réalisation des calendriers — 13 octobre 2026

**La forme normale causale aux actions constantes est compilée.** Lean relie d’abord la probabilité du transcript original à la somme exacte des chemins d’états cachés. Pour toute machine sur des alphabets finis et un type d’état fini non vide, un encodeur déterministe et des redirections après émission donnent une même machine calendaire qui améliore simultanément les succès de tous les labels. Le succès calendaire est le produit exact de trois poids d’incidence.

L’élagage déplace les émissions hors bloc vers un représentant du bloc occupé, sans division. Il conserve la normalisation, augmente tous les poids utiles et couvre les blocs de masse initiale nulle. Les blocs vides gardent une ligne arbitraire normalisée. Aucune mémoire ni lecture du label n’est ajoutée aux transitions.

Pour tout q naturel, y compris 0, toute machine D6 admet un calendrier supporté dont les erreurs aux actions nulles sont label par label inférieures ou égales aux siennes. Tous les succès calendaires sont au moins 1−son erreur maximale originale. Le calendrier donne un vrai tenseur naturel de masse16q+10 ; réciproquement tout tenseur de ce domaine est réalisé par une bijection entre labels et cellules avec leurs multiplicités.

Le [rejeu intégral](../../experiments/lean_global_20261012/validation_020/verification.json) valide **213 modules et 1157 déclarations auditées, dont 32 nouveaux théorèmes**, en deux lots bornés (375.425 s et 485.603 s). Aucun avertissement, sorry, admit ou nouvel axiome dans le rejeu accepté. Les 307 entrées du jalon019 et les 4976 fichiers historiques protégés sont conservés. Vingt-trois jalons formels ; toujours 262 affirmations scientifiques.

**La formule spectrale et le transport contrôlé restent ouverts.** La domination prouvée ici concerne les actions constantes, en particulier nulles ; elle n’affirme pas encore une domination pour toutes les politiques. Restent atteinte spectrale sur supports singuliers, transport causal des actions et identification ε_q=1−M_q⁻³, dérivées/hessienne explicites, conséquences arithmétiques/de rigidité et rattrapage exhaustif des affirmations historiques. PB global D6, courbure au bord, majorant universel q⁻³ et vraie limite D6 restent compilés. Objectif intégral actif ; manuscrit/PDF inchangés, priorité historique non établie. Tout local, sans commit ni publication.

| Obligation | État |
|---|---|
| Expansion exacte et maxima des émissions | Compilé : CausalConstantExecution, CausalEmissionBounds |
| Machine calendaire et élagage fermé | Compilé : CausalCalendarMachine, CausalBlockPruning, CausalNormalForm ; tous labels simultanément, blocs nuls/vides inclus |
| Garantie D6 depuis l’erreur maximale originale | Compilé : CausalD6NormalForm ; tout q, actions nulles, seize états conservés |
| Calendrier et tenseur naturel dans les deux sens | Compilé : CausalCalendarTensor, CausalCalendarRealization ; masse exacte, multiplicités et bijection des labels |
| Formule spectrale, supports singuliers, transport des actions et ε_q=1−M_q⁻³ | Ouvert |

## Lean : optimalité spectrale des calendriers et minoration causale — 13 octobre 2026

**La valeur spectrale des calendriers est compilée, supports singuliers inclus.** Pour tout ensemble fini non vide de labels et trois fonctions de blocs dans Fin16, A compte exactement leurs intersections avec multiplicité. Une même famille de vraies lois normalisées, supportées sur chaque bloc occupé, garantit à chaque label un produit de poids au moins ν(A)⁻³. Toute autre famille normalisée a au moins un label dont le produit est au plus ν(A)⁻³. La norme est le vrai maximum sur trois profils indépendants non négatifs de somme des cubes1, coordonnées nulles comprises.

La borne nécessaire utilise une identité AM–GM cubique et la normalisation des lignes, sans hypothèse de support. Pour l’atteinte, une variation additive et sa normalisation cubique donnent une condition nécessaire valable au bord. La positivité et les équations de stationnarité de chaque vrai maximiseur d’un tenseur strictement positif sont démontrées. Les poids d’incidence proposés sont complétés en lois sans diminuer les poids utiles. La régularisation positive rationnelle, la compacité des lignes et la continuité de la vraie norme traitent ensuite cellules nulles, supports disjoints, blocs vides et arêtes parallèles. Aucun label ni état supplémentaire n’est introduit.

Tout tenseur entier D6 est ainsi réalisé spectralement, pour tout q naturel, y compris0. Depuis les vrais transcripts aux actions nulles, Lean prouve également **1−M_q⁻³≤d6WorstCaseError(q,M)** pour toute machine, puis **1−M_q⁻³≤ε_q** pour le minimax original. Ce sont des minorations opérationnelles ; l’égalité n’est pas encore conclue.

Le [rejeu intégral](../../experiments/lean_global_20261012/validation_021/verification.json) valide **225 modules et1214déclarations auditées, dont57nouveaux théorèmes**, en deux lots bornés (384.542 s et 521.319 s). Aucun avertissement, sorry, admit ou nouvel axiome dans le rejeu accepté. Les322entrées du jalon020 et les4976fichiers historiques protégés sont conservés. Vingt-quatre jalons formels ; toujours262affirmations scientifiques.

**Restent le transport contrôlé des actions et l’inégalité opérationnelle opposée**, nécessaires à ε_q=1−M_q⁻³ et à l’interprétation causale des limites inverses cubiques. Dérivées/hessienne explicites, autres conséquences arithmétiques/de rigidité et rattrapage exhaustif des affirmations historiques restent également ouverts. PB global D6, courbure au bord, majorant universel q⁻³ et vraie limite D6 restent compilés. Objectif intégral actif ; manuscrit/PDF inchangés, priorité historique non établie. Tout local, sans commit ni publication.

| Obligation | État |
|---|---|
| Borne spectrale sur le domaine fermé | Compilé : CausalCalendarSpectralBound ; toutes lois normalisées et profils au bord |
| Vrais maximiseurs positifs et équations de stationnarité | Compilé : TensorAdditiveVariation, TensorCellBasis, TensorPositiveStationarity |
| Construction des poids normalisés sur les labels originaux | Compilé : CausalIncidenceCompletion, CausalPositiveSpectralCalendar |
| Régularisation, compacité et supports singuliers | Compilé : TensorPositiveRegularization, CausalEmissionCompactness, CausalCalendarSpectralAttainment |
| Valeur spectrale exacte et réalisation D6 | Compilé : CausalCalendarSpectralOptimality ; tout q naturel, y compris0 |
| Minoration du vrai pire cas et du minimax original | Compilé : CausalD6SpectralLowerBound |
| Transport contrôlé, majoration opérationnelle et égalité ε_q=1−M_q⁻³ | Ouvert |
| Dérivées/hessienne explicites, conséquences et rattrapage historique intégral | Ouvert |

## Lean : minimax causal D6 atteint et limites opérationnelles — 13 octobre 2026

**Le minimax causal original est identifié et atteint pour tout q naturel, y compris 0 : ε_q=1−M_q⁻³.** Une machine commune est construite à partir d’un vrai minimiseur entier et d’un calendrier spectral optimal. L’encodeur lit le label une fois ; les trois noyaux reçoivent seulement temps externe, état courant et action. Ils tirent une proposition z, émettent z+a modulo 16q+10, puis mettent à jour l’état à partir de z. Toute mémoire persistante reste dans Fin16.

L’identité du transcript complet est compilée sous chaque table déterministe adaptative : l’injectivité de la réponse impose trois propositions égales au label pour le transcript idéal, dont la probabilité est exactement le produit des poids d’incidence. La réduction des testeurs déjà compilée donne la majoration du vrai supremum comportemental. Elle rejoint la minoration du jalon021 ; un choix de machine optimale, indépendant des préparations et testeurs, atteint l’infimum.

Le supremum sur toutes les préparations mélangées et son minimax sont égaux aux versions ponctuelles originales. Une même machine optimale garantit la borne pour toutes les politiques comportementales, tous les espaces de graine privés indépendants finis ou probabilisés à fibres de tables mesurables, et tous les mélanges de préparations. Aucune graine partagée avec le simulateur n’est introduite.

Le succès s_q est défini par 1−ε_q, puis prouvé égal à M_q⁻³. Il est strictement positif et q³s_q→1 sur tous les q. Les déficits relatif q⁴(1−s_q/λ_q⁻³) et absolu q⁷(λ_q⁻³−s_q) tendent vers 3γ·pencilEnergy(θ) sur toute la classe q≡7 mod45, pour θ dans l’intervalle isolant et thetaPoly(θ)=0. Un seuil ε commun et toutes les suites divergentes finalement dans la classe sont couverts. λ_q⁻³ reste une référence tensorielle ; aucun modèle causal relaxé distinct n’est affirmé.

Le [rejeu intégral](../../experiments/lean_global_20261012/validation_022/verification.json) valide **233 modules et 1252 déclarations auditées, dont 38 nouveaux théorèmes**, en deux lots bornés (382.808 s et 545.030 s). Aucun avertissement, sorry, admit ou nouvel axiome dans le rejeu accepté. Les 341 entrées du jalon021 et les 4976 fichiers historiques protégés sont conservés. Vingt-cinq jalons formels ; toujours 262 affirmations scientifiques.

**L’objectif intégral reste actif.** Le raccord causal D6 est clos ; restent dérivées/hessienne explicites, autres conséquences arithmétiques/de rigidité et formalisation exhaustive des affirmations historiques, notamment formats IG généraux, autres nombres de tours/états, exigences pondérées et anciennes conjectures réfutées. PB global D6, courbure au bord, majorant universel q⁻³ et vraie limite de degré six restent compilés. Manuscrit/PDF inchangés, priorité historique non établie ; tout local, sans commit ni publication.

| Obligation | État |
|---|---|
| Historiques contrôlés et injectivité de la réponse | Compilé : CausalControlledHistory, CausalD6ControlledCalendar |
| Loi du transcript sous toute table adaptative | Compilé : CausalControlledCalendar ; trois propositions, action avant observation |
| Minimax original atteint, tout q y compris 0 | Compilé : CausalD6OperationalMinimax |
| Une machine pour toutes préparations et graines privées indépendantes | Compilé : CausalD6OptimalMachine |
| Supremum et minimax sur toutes les préparations mélangées | Compilé : CausalD6PreparationMinimax |
| Succès causal et limites inverses cubiques | Compilé : CausalD6OperationalLimits ; λ reste une référence tensorielle |
| Dérivées/hessienne explicites, conséquences et rattrapage historique intégral | Ouvert |

## Lean : vraies dérivées, hessienne et limite du Laplacien — 13 octobre 2026

**Les vraies dérivées de Fréchet d’ordres un, deux et trois du fonctionnel probabiliste sont compilées sur l’ouvert positif.** Le raccord p=x³ identifie exactement son maximum sur trois simplexes fermés à la vraie norme tensorielle, coordonnées nulles incluses. Les tableaux dérivés sont identifiés aux itérées réelles de fderiv par égalités locales, pas seulement définis par leurs coefficients attendus.

Le monôme d’exposants 1/3 possède la formule hessienne négative en trois différences et les coefficients troisièmes 10/27, −2/27 et 1/27. Pour A≥0, a>0 et a≤p_ri≤1, les normes opératorielles sont majorées par **2·masse(A)/a²** et **10·masse(A)/a³** ; pour la masse 16q+10, les bornes sont explicites en q. Aucun support connexe ni cellule strictement positive n’est requis. Les identités de dérivation elles-mêmes admettent des tenseurs réels signés.

La hessienne normalisée converge en norme opératorielle sous convergence cellulaire de A/q et convergence du point probabiliste vers1/16. Au point uniforme, sa forme bilinéaire vaut **−16/9·bilinear(B,z,w)=−16/9·dot(laplace B z,w)**. Le point scalaire de référence effectivement construit converge vers l’uniforme et reste dans [1/32,1] pour q≥6. Le raccord vaut le long de tout paramètre naturel divergent et de toute limite de couches, singulière comprise, sans positivité des cellules limites.

Le [rejeu intégral](../../experiments/lean_global_20261012/validation_023/verification.json) valide **244 modules et 1335 déclarations auditées, dont 83 nouveaux théorèmes**, en trois lots bornés. Aucun avertissement, sorry, admit ou nouvel axiome accepté. Trente et un générateurs, neuf dépendances épinglées, 372 entrées gelées ; les 356 entrées022 et 4976 fichiers historiques sont conservés. Vingt-six jalons formels ; toujours 262 affirmations scientifiques.

**Restent le gradient résiduel en coordonnées, les coefficients matriciels détaillés et le reste de Taylor sur les segments réellement admissibles**, puis les conséquences arithmétiques/de rigidité et le rattrapage historique intégral, notamment les formats généraux hors D6. La courbure au bord reste prouvée par AM–GM ; aucune dérivabilité aux coordonnées nulles n’est affirmée. Objectif intégral actif ; nouveauté non établie. Manuscrit/PDF et HEAD conservés ; tout local, sans commit ni publication.

## Lean : gradient résiduel et matrice hessienne en coordonnées — 13 octobre 2026

**Le gradient résiduel et la matrice de la vraie hessienne sont compilés dans les 48 coordonnées probabilistes.** La base, son expansion et le raccord du vrai gradient aux marges pondérées sont démontrés pour tout tenseur réel et toute amplitude strictement positive. Sous support central, marges totales q+highIndicator, t≥1 et stationnarité scalaire explicites, le gradient est la somme de scalarQuotient(q,t)/3 et du résidu (1−t)t^(1−3σ)δ/3 ; l’exposant est entier et peut valoir −2. Au point scalaire construit pour q≥6, cette constante vaut λ_q/3. La constante s’annule sur toute direction centrée séparément dans chaque mode.

Les dérivées d’une cellule jusqu’à l’ordre trois s’annulent dès qu’une coordonnée différentiée en est absente. Les formules premières et secondes sont explicites ; deux coordonnées distinctes d’un même mode donnent un coefficient hessien nul sur tout l’ouvert positif. Au point uniforme, la diagonale vaut −32/9 fois la marge totale, les coefficients entre modes valent 16/9 fois la marge des deux sommets, et la diagonale d’un couplage faisable vaut −32/9. Les identités acceptent des poids réels signés.

Les coefficients hessiens normalisés convergent au point de référence construit le long de tout paramètre naturel divergent sous convergence cellulaire normalisée, limites singulières comprises. Sous support central et marges éventuellement exacts et convergence des erreurs de première couche vers δ, le vrai gradient résiduel multiplié par q converge vers **−15δ/128**. Ces hypothèses sont distinctes de celles des seules limites hessiennes.

Le [rejeu intégral](../../experiments/lean_global_20261012/validation_024/verification.json) valide **250 modules et 1371 déclarations auditées, dont 36 nouveaux théorèmes**, en trois lots bornés. Aucun avertissement, sorry, admit ou nouvel axiome accepté. Trente-deux générateurs, neuf dépendances épinglées et 383 entrées gelées ; les 372 entrées du jalon023 et 4976 fichiers historiques sont conservés. Vingt-sept jalons formels ; toujours 262 affirmations scientifiques.

**Taylor sur les segments réellement admissibles reste ouvert**, ainsi que les conséquences arithmétiques/de rigidité et le rattrapage historique intégral hors D6. Les dérivées sont prises dans l’ouvert positif ; la courbure globale au bord conserve sa preuve AM–GM. Objectif intégral actif, nouveauté non établie. Manuscrit/PDF et HEAD conservés ; tout local, sans commit ni publication.

## Lean : Taylor sur les segments admissibles et raccord énergétique réel — 13 octobre 2026

**Taylor est compilé pour le vrai fonctionnel probabiliste sur les segments réellement admissibles.** La régularité de tout ordre sur l’ouvert positif, les trois dérivées scalaires et le reste de Lagrange avec facteur 1/6 sont démontrés. Pour A≥0, a>0 et deux extrémités dans [a,1], le vrai reste d’ordre deux satisfait |R|≤5·masse(A)·‖d‖³/(3a³). Les trois normalisations et les bornes coordonnées sont conservées sur tout le segment.

Les essais p*+q⁻²h, h fixe centré par mode, appartiennent finalement aux simplexes avec coordonnées dans [1/64,1] ; leur distance exacte est q⁻²‖h‖. Sous couches non négatives centrales, marges totales exactes q+highIndicator, erreurs de première couche bornées par R≥0 et minorant κq sur chaque cellule centrale, κ>0 fixé, les vrais maximiseurs entrent finalement dans le même intérieur et leur distance à p* est majorée par √K/q². Le seuil est déduit de la localisation globale ; aucune intériorité du maximiseur n’est supposée.

Sous masse 16q+10, intérieur commun et déplacement O(q⁻²), **q³R→0** le long de tout paramètre naturel divergent. Les vrais maximiseurs et les essais ont chacun leur corollaire. Pour les essais, sous couches éventuellement non négatives et centrales, marges exactes, convergence des erreurs vers δ et des cellules normalisées vers C, le gain du vrai fonctionnel multiplié par q³ tend vers **−15·dot(δ,h)/128−8·quadratic(C,h)/9**. Pour h=−135u/2048, u centré par mode, cette limite est **γ·objective(C,δ,u)**, γ=2025/524288. Les limites singulières ou non connexes sont admises ; le minorant strict des cellules centrales appartient uniquement au résultat de localisation des maximiseurs.

La [validation gelée](../../experiments/lean_global_20261012/validation_025/verification.json) couvre **261 modules et 1417 déclarations auditées, dont 46 nouveaux théorèmes**. Les 250modules du certificat 024 sont conservés avec leurs sources, journaux et empreintes d’artefacts ; les 11 nouveaux modules sont recompilés dans le rejeu de cette extension. Les artefacts compilés des 261 modules sont archivés. Aucun avertissement, sorry, admit ou nouvel axiome accepté. Trente-trois générateurs, neuf dépendances épinglées,399 entrées gelées ;383 entrées antérieures et 4976 fichiers historiques conservés. Vingt-huit jalons formels ; 262 affirmations scientifiques inchangées.

**Les douze obligations D6 de calcul différentiel de la liste sont désormais compilées.** L’objectif intégral reste actif : les formats IG généraux, autres nombres de tours/états, exigences pondérées, conversion des anciennes normalisations, conséquences arithmétiques/de rigidité et contre-exemples historiques restent à formaliser dans leurs signatures complètes. Aucune dérivée aux coordonnées probabilistes nulles n’est affirmée ; la courbure globale au bord conserve sa preuve AM–GM. Nouveauté non établie. Manuscrit/PDF et HEAD conservés ; tout local, sans commit ni publication.

## Lean : fondations PB générales et premières conséquences arithmétiques — 13 octobre 2026

**Les fondations PB sont compilées pour des types finis arbitraires de modes, labels, catégories et couches.** Les vrais suprema/infima EReal, la convexité, l’homogénéité, les mélanges effectifs, la descente entière terminante, les invariants, la dilation, la réplication, la réalisation des populations et le quotient des blocs sont démontrés. L’égalité des énergies de populations et étiquetées inclut +∞ et les catégories absentes. Le raccord aux potentiels centrés exige explicitement des modes/labels non vides, des charges centrées, des marges totales unitaires et horizon≥cardMode. Le minimum est atteint sous modes non vides et faisabilité non vide ; sa finitude n’est pas supposée. Comptes canoniques, somme quadratique et pentes IG sont dérivés avec leurs cas dégénérés.

**PB général complet reste ouvert.** Il faut encore assembler le retour au profil canonique et sa réalisation CP éventuelle pour tous m,T,r. Les 19 premières conséquences arithmétiques compilées établissent l’irrationalité de la valeur de degré six, le degré des corps qu’elle engendre et la séparation du vrai écart normalisé à tout rationnel fixé. Les divisibilités des corps contenant la valeur supposent explicitement son appartenance et la dimension finie ; l’appartenance depuis les cellules d’un couplage optimal, la borne uniforme de hauteur et les conséquences Presburger restent ouvertes.

Le [certificat](../../experiments/lean_global_20261012/validation_026/verification.json) couvre **289 modules et 1688 déclarations auditées, dont 271 nouveaux théorèmes**. Les 261 modules de025 sont conservés avec sources, journaux et objets certifiés ; les 28 nouveaux modules sont fraîchement recompilés. Aucun avertissement, sorry, admit ou nouvel axiome. Neuf dépendances épinglées, 34 générateurs et 433 entrées gelées ; 399 entrées antérieures et 4976 fichiers historiques protégés sont conservés. Le registre garde 262 affirmations scientifiques et atteint 29 jalons formels. Trois contributeurs internes ont construit/relu des fichiers distincts.

Le manuscrit **0.3-local** et son PDF WSL de 23 pages présentent la carte formelle jusqu’à026 et les obligations encore analytiques. La version0.2 est conservée. Antériorité non établie ; objectif intégral actif, tout local, sans commit ni publication.

## Lean : minimum PB général et réalisabilité CP — 13 octobre 2026

**Le minimum PB général sur chaque classe CP admissible non vide est maintenant formalisé et compilé.** Pour m,T≥2 et 0<r<m, tout profil éventuellement CP est réalisé à un indice assez grand, q≥2mT. Le retour construit une population rationnelle équilibrée, efface ses dénominateurs, équilibre les blocs du même clone et revient exactement aux m labels. Le quotient est identifié au même profil canonique dans toute la classe ; sa réalisabilité CP éventuelle, son minimum global et la somme quadratique historique N0 sont déduits. Les périodes sont positives, les résidus valides et les produits pente×période entiers ; une vraie graine CP assez grande témoigne de la non-vacuité de la classe. Aucun classement des optima à petit q n'est affirmé.

Le support IG, ses marges et leur invariance par permutation sont explicites. Les charges centrées et la normalisation sont démontrées pour les profils concernés ; le raccord au dual physique utilise horizon=T. Un vrai couplage faisable et minimisant est construit. Les comparaisons concernent les vrais infima/suprema EReal, y compris +∞ ; aucune unicité ni finitude générale du minimum n'est ajoutée. La dilation est uniquement une comparaison mathématique, sans mémoire opérationnelle supplémentaire. FCL-140 reçoit cette correspondance compilée ; les résultats spectraux/opérationnels généraux hors D6, les conséquences NP53 complètes et le rattrapage historique restent ouverts.

Le [certificat](../../experiments/lean_global_20261012/validation_028/verification.json) couvre **310 modules et 1864 déclarations auditées, dont 176 nouveaux théorèmes**. Les 289 modules de026 et ses 433 entrées sont conservés ; 21 nouveaux modules sont fraîchement recompilés, avec 35 générateurs, 9 dépendances épinglées et 466 entrées gelées. Aucun avertissement, sorry, admit, native_decide ou nouvel axiome. Les 4976 fichiers historiques protégés et les manuscrits0.2/0.3 sont conservés. Rejeu local hors ligne : 73.506s. Sous-agents Sol, effort Max.

Le manuscrit **0.4-local**, PDF WSL de 24 pages, synchronise la nouvelle carte des preuves. Les tentatives CP initiales sans snapshot source sont signalées explicitement ; leurs journaux sont conservés, sans empreinte source reconstituée. Les versions finales sont archivées et fraîchement rejouées. Antériorité non établie ; objectif intégral actif, tout local, sans commit ni publication.

## Lean : corps des optima, noyau spectral général et contre-exemples — 13 octobre 2026

**Les corps des couplages optimaux D6 sont désormais raccordés dans Lean à leur énergie de degré six.** Pour tout profil éventuellement CP sur une classe résiduelle non vide et tout couplage physiquement faisable dont la vraie énergie est E*, Lean extrait une graine CP assez grande, dérive la rationalité et le centrage des charges, puis une solution stationnaire même si le Laplacien est singulier. Le corps des 4096 cellules spatiales contient ℚ(E*), au moins une cellule est irrationnelle et, si toutes sont algébriques, son degré est divisible par 6. L’égalité énergétique optimale est explicite ; ni appartenance au corps, ni inversibilité ou symétrie ne sont supposées. Le dernier wrapper utilise l’algébricité des cellules spatiales, exactement comme le manuscrit. Le degré minimal du corps du témoin particulier reste ouvert.

Le vrai supremum tensoriel à m états et T modes indépendants, ses faces et le changement probabilités/amplitudes sont compilés. Un candidat réel GH est construit à partir de tenseurs naturels CP et sa norme est identifiée sous stationnarité positive explicite. Existence de cette racine, réduction du minimum général, FCL-071/072 et raccord opérationnel général restent ouverts. PB général reste clos dans la portée précise de G028 : même canonique éventuellement CP, minimum sur toute classe admissible non vide, sans classification à petit q.

Deux contre-exemples historiques sont compilés : FCL-083, variance globalement minimale 4/25 mais équation propre perdue et vraie énergie EReal strictement supérieure au test de Rayleigh ; FCL-135, témoin équilibré éventuellement CP sur q≡29mod42 dont l’orbitope complet exclut tout profil CP de norme N0. Pour 083, la comparaison avant/après échange demeure distincte du noyau compilé. Des lemmes de rigidité déduisent une orientation fixe depuis un vrai rayon affine proche ; une séparation uniforme de E* en den(x)^−6 est prouvée. Le liminf strict des incréments fixes, la borne de hauteur des vraies énergies, la constante explicite et Presburger restent ouverts : FCL-220 n’est que partiellement formalisé, FCL-221 reste ouvert.

Le [certificat](../../experiments/lean_global_20261012/validation_029/verification.json) couvre **322modules et2020déclarations publiques auditées, dont156nouveaux théorèmes**. Les 310 objets et 466 entrées de G028 sont conservés ; les12nouveaux modules sont fraîchement recompilés en83.043s, avec 36 générateurs et 9 dépendances épinglées. Aucun avertissement, sorry, admit, native_decide ou nouvel axiome mathématique. Les 4976 fichiers historiques et les versions 0.2/0.3/0.4 sont préservés ; 109 tentatives de développement, échecs inclus, ont sources, journaux et métadonnées exacts. Le générateur dynamique historique est vérifié sur son instantané G028. Quatre contre-revues, sous-agents Sol Max sans Ultra.

Le manuscrit **0.5-local** et son PDF WSL de 25 pages synchronisent cette frontière. Le registre garde 262 affirmations scientifiques et atteint 31 jalons formels. Aucune nouvelle source primaire extérieure n’a été auditée ; antériorité non établie. Objectif intégral encore inachevé ; tout local, sans commit ni publication.

## Lean : valeur exacte du minimum GH général à tout q positif — 13 octobre 2026

**La valeur du vrai minimum relaxé GH est maintenant compilée pour tous m,T≥2, q≥1 et 0<r<m.** Le domaine contient tous les tenseurs réels non négatifs de masse n=mq+r dont les marges à un indice sont naturelles. Le minimum de la vraie norme multilinéaire sur T profils indépendants non négatifs de norme lT unitaire, bords inclus, est égal au supremum sur z>0 du quotient (a z^k+b z^(k+1))/((m−r)+r z^T). Les paramètres sont exacts : H=r(q+1), k=⌊TH/n⌋, b=TH modulo n, a=n−b. Le cas b=0 et les indices k=0,T−1 sont inclus. La racine z>1 est construite à partir de F(1)=T(m−r)r>0 ; son existence n’est pas une prémisse du théorème final. L’unicité du maximiseur scalaire est aussi compilée, après dérivation réelle de la condition stationnaire.

Un vrai candidat est produit par réalisation CP naturelle puis division par une échelle positive. Ses marges sont exactement q/q+1 et sa norme égale le quotient. La borne inférieure compare tous les concurrents réels à marges entières, sans supposer équilibre, support, symétrie ou connexité : elle choisit r marges de somme≥r(q+1) séparément dans chaque mode puis applique la sécante entière. La compacité du domaine, la continuité de la vraie norme, l’atteinte du vrai infimum, les permutations indépendantes, les mélanges contractants et une descente finie vers un minimiseur équilibré sont aussi compilés.

**FCL-061 reste partiellement formalisé** : la valeur exacte et l’atteinte sont établies ; la nécessité de toutes les conditions de couche pour TOUS les minimiseurs reste ouverte. Existence d’un minimiseur équilibré ne signifie pas équilibre de chaque minimiseur. GH.5 entier, FCL-071/072, limites IG et raccord causal généraux, exigences pondérées et anciennes normalisations restent dans l’objectif. PB général conserve sa portée G028 ; NP53.1 et les contre-exemples du jalon G029 sont préservés. Incréments fixes, hauteur et Presburger complets restent ouverts.

Le [certificat](../../experiments/lean_global_20261012/validation_030/verification.json) couvre **331 modules et 2105 déclarations publiques auditées**, dont 85 nouveaux théorèmes. Les 322 objets et 496 entrées G029 sont conservés ; 9 nouveaux modules sont fraîchement recompilés. Neuf dépendances épinglées, 37 contrôles de génération, aucun avertissement, sorry, admit, native_decide ou nouvel axiome mathématique. Les 4976 fichiers historiques et les manuscrits0.2–0.5 sont préservés ; les sources, journaux et paramètres de chaque essai, y compris les échecs, sont archivés. Les sous-agents utilisent Sol, effort Max, jamais Ultra.

Le manuscrit **0.6-local**, PDF WSL de 25 pages, actualise la carte de couverture sans modifier les 14 énoncés, 13 preuves et 15 références antérieurs. Le registre reste à 262 affirmations et atteint 32 jalons formels. Aucun nouvel audit primaire extérieur ; antériorité non établie. Objectif intégral inachevé, tout local, sans commit ni publication.

## Lean : classification de tous les minimiseurs GH généraux — 13 octobre 2026

**Tous les minimiseurs de la relaxation GH générale sont maintenant caractérisés dans Lean.** Pour m,T≥2, q≥1 et 0<r<m, un tenseur réel non négatif de masse n=mq+r à marges naturelles minimise la vraie norme multilinéaire si et seulement s'il possède le profil GH à deux couches. Les groupes hauts, de cardinal r, sont indépendants dans chaque mode. Toutes les marges individuelles valent q/q+1 ; le support est dans les couches k et k+1, de masses a et b ; leurs quatre degrés sont constants et égaux à (T−k)a/(T(m−r)), (T−k−1)b/(T(m−r)), ka/(Tr) et (k+1)b/(Tr). Ici H=r(q+1), k=⌊TH/n⌋, b=TH modulo n et a=n−b. Les cas b=0, k=0 et k=T−1 sont inclus.

La nécessité part d'un minimiseur arbitraire du vrai domaine. La sélection des groupes hauts et l'égalité de la sécante entière imposent leurs sommes exactes et le support ; un test strictement positif atteint alors la vraie norme. La stationnarité des mT coordonnées indépendantes, démontrée par variation normalisée, les bornes q<λ<q+1 et l'intégralité des marges imposent l'équilibre individuel. Le double comptage ferme les quatre formules de degrés. La réciproque donne une vraie minimalité globale. Aucun équilibre, support, symétrie, connexité ou stationnarité n'est supposé au départ ; des cellules nulles sont admises. Aucune stationnarité d'un maximiseur arbitraire situé au bord n'est revendiquée.

**FCL-061 est formalisé dans son domaine tensoriel précis**, avec valeur et unique maximum scalaire G030 puis classification complète G031. Le domaine des cellules entières est distinct : FCL-062/GH.5, FCL-071/072, les limites IG et le raccord causal généraux restent ouverts. PB/FCL-140 demeure clos dans la portée G028, profil canonique éventuellement CP sur toute classe admissible non vide, horizon physique T, sans classification à petit q ni unicité générale. NP53.1 et les contre-exemples G029 sont préservés ; rayons entiers complets, hauteur, Presburger, corps minimal du témoin et correspondance historique exhaustive restent dans l'objectif.

Le [certificat](../../experiments/lean_global_20261012/validation_031/verification.json) couvre **340 modules et 2162 déclarations publiques auditées**, dont 57 nouvelles. Les 331 objets et 526 entrées G030 sont conservés ; 9 nouveaux modules sont fraîchement recompilés. Neuf dépendances épinglées, 38 contrôles de génération, aucun avertissement, sorry, admit, native_decide ou nouvel axiome mathématique. Les 4976 fichiers historiques et les manuscrits0.2–0.6 sont préservés ; les 33 essais de développement ont sources, journaux et paramètres exacts, échecs inclus. Rejeu local hors ligne : 43.307s. Sous-agents Sol, effort Max, jamais Ultra.

Le manuscrit **0.7-local**, PDF WSL de 26 pages, synchronise cette frontière sans modifier les 14 énoncés, 13 preuves et 15 références antérieurs. Le registre conserve 262 affirmations et atteint 33 jalons formels. Aucun nouvel audit primaire extérieur ; antériorité non établie. Objectif intégral inachevé, tout local, sans commit ni publication.

## Lean : critère entier GH.5 et écart strict — 13 octobre 2026

**Le critère entier GH.5 et l'écart strict sont maintenant compilés dans Lean.** Pour m,T≥2, q≥1 et 0<r<m, le vrai minimum sur tous les tenseurs naturels de masse n=mq+r égale le minimum relaxé λ si et seulement si T*r divise k*a et T*(m−r) divise (T−k)*a. Ici H=r(q+1), k=⌊TH/n⌋, b=TH modulo n et a=n−b. Quand une condition échoue, le vrai minimum entier est strictement supérieur à λ. Les cas b=0, k=0 et k=T−1 sont inclus ; aucune balance, symétrie, connexité ou restriction de support n'est imposée au domaine entier initial.

La nécessité applique la classification G031 au cast réel d'un tenseur naturel qui atteint λ, puis utilise l'intégralité des degrés de la couche k. La suffisance transforme les deux divisibilités en données de degrés entiers et réalise de vraies couches naturelles CP avec leurs masses, supports et marges exacts. Le tenseur somme satisfait le profil GH et atteint donc λ. Le domaine naturel complet est fini et non vide ; son vrai minimum est atteint. Cette finitude et la non-atteinte de λ donnent l'écart strict, sans grille ni solveur flottant. La norme reste le vrai supremum sur T vecteurs indépendants non négatifs de norme lT unitaire, bords inclus.

Les conditions de la couche supérieure sont déduites des deux premières. Pour m=2,r=1, Lean prouve aussi l'équivalence avec T divisant n*k*(k+1), sur les vrais paramètres finis et tout q≥1.

**FCL-062 reste partiellement formalisé** : le critère tensoriel GH.5, la réalisation naturelle et l'écart strict sont compilés ; le transducteur général et le succès robuste λ^(−T) restent ouverts. FCL-061 demeure clos dans sa portée G030/G031. PB/FCL-140 conserve la portée G028, profil canonique éventuellement CP sur toute classe admissible non vide, horizon physique T, sans classification à petit q ni unicité générale. FCL-071/072, les limites IG et le raccord causal généraux, les rayons entiers complets, la hauteur, Presburger, le corps minimal du témoin et la correspondance historique exhaustive restent dans l'objectif.

Le [certificat](../../experiments/lean_global_20261012/validation_032/verification.json) couvre **345 modules et 2181 déclarations publiques auditées**, dont 19 nouvelles. Les 340 objets et 554 entrées G031 sont conservés ; 5 nouveaux modules sont fraîchement recompilés. Neuf dépendances épinglées, 39 contrôles de génération, aucun avertissement, sorry, admit, native_decide ou nouvel axiome mathématique. Les 4976 fichiers historiques et les manuscrits0.2–0.7 sont préservés ; tous les essais de développement ont sources, journaux et paramètres exacts, échecs inclus. Rejeu local hors ligne : 44.393s. Sous-agents Sol, effort Max, jamais Ultra.

Le manuscrit **0.8-local**, PDF WSL de 27 pages, synchronise cette frontière sans modifier les 14 énoncés, 13 preuves et 15 références antérieurs. Le registre conserve 262 affirmations et atteint 34 jalons formels. Aucun nouvel audit primaire extérieur ; antériorité non établie. Objectif intégral inachevé, tout local, sans commit ni publication.
