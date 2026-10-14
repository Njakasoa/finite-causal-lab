# Audit de portée : PB général et sources Lean existantes

Date : 13 octobre 2026. Revue locale en lecture ; aucune compilation effectuée par cette revue.
Le seul fichier créé est le présent rapport. Les sources Lean, scripts, registres, manuscrit et PDF sont préservés.

## Conclusion vérifiable

FCL-140 n'est pas entièrement formalisée. Son énoncé historique quantifie tous les paramètres
IG : m,T≥2, 0<r<m, puis chaque classe CP non vide de q. Les théorèmes
`global_population_certificate`, `labeled_global_certificate`,
`physical_global_pb` et `global_profile_minimum` concluent actuellement pour
trois modes, seize états, six bas et dix hauts, q≡7 mod45 et le candidat de degré six.
Le polymorphisme des catégories C et parfois des étiquettes I ne remplace pas ces quantificateurs.

Le jalon accepté 025 couvre 261 modules et 1417 déclarations auditées ; les douze obligations D6
de calcul différentiel sont closes selon les fichiers d'état et son rapport. Cela ne ferme pas PB général.
Cette revue ne recompte ni ne recompile ces déclarations.

Une chaîne générale peut reprendre la stratégie mathématique du PB déjà écrit, sans Birkhoff :
certificats finis → mélange avec un échange de modes → terminaison sur les moments hauts entiers
→ effacement des dénominateurs → clone étiqueté → équilibrage entier des blocs
→ divisibilité des comptes marqués → quotient exact → identification du profil canonique
→ comparaison en EReal → faisabilité CP éventuelle et atteinte. Les étapes générales encore absentes
doivent être prouvées ; aucun prédicat de « comparaison PB », d'accessibilité supposée, ni l'existence
d'un clone déjà canonique ne doivent apparaître parmi les hypothèses finales.

## Sources primaires locales effectivement lues

- `AGENTS.md`, en entier ; débuts actuels de `README.md`, `STATE.md`,
  `RESEARCH_QUESTION.md` et plan `formal/degree_six/FORMALIZATION_PLAN.md`.
- `proofs/population_balancing_global.md`, en entier.
- `proofs/variance_escape.md`, en entier : c'est le texte CP.1–7, malgré son nom.
- `proofs/replication_global_rationality.md`, en entier.
- `proofs/block_profile_reduction.md`, en entier.
- `proofs/integer_gap_limit.md`, sections 1–7 lues jusqu'au début de la section 7.
- `proofs/general_horizon_integer_margins.md`, sections 1–6 lues jusqu'au début de la section 6.
- `proofs/commensurate_integer_gap.md`, sections 1–6 lues jusqu'au début de la construction supérieure.
- Modules Lean détaillés dans les tableaux ci-dessous ; plusieurs ont été lus en entier,
  les autres par signatures ciblées. Le présent rapport distingue cette lecture d'un rejeu.
- Entrée FCL-140 de `experiments/lean_global_20261012/historical_claim_correspondence_20261013.json` :
  statut `d6_specialization_compiled_general_parameter_scope_open`,
  correspondance actuelle `DegreeSix.Coupling.realized_global_profile_minimum`.

Aucune source extérieure n'a été ouverte et aucune nouveauté historique n'est établie.
Les références bibliographiques contenues dans les notes locales n'ont pas été revérifiées ici.

## Hypothèses historiques à conserver

Poser l=m−r, k=floor(Tr/m), h=Tr−km, avec 0≤k<T et 0≤h<m.
Dans le régime de couches stabilisées :

    a(q)=(m−h)q+r(k+1−T),   b(q)=hq+r(T−k),
    dL*(q)=(T−k)a(q)/(Tl), dH*(q)=ka(q)/(Tr).

La formule de a contient une soustraction entière réelle : utiliser ℤ ou ℚ, ou prouver
les conditions de non-troncature avant de la traduire dans ℕ. La définition GH valable
à petit q utilise floor(Tr(q+1)/(mq+r)), qui n'est pas toujours k. PB général est
éventuel ; il ne doit pas être annoncé à tous les petits q par réutilisation de k.

Dans chaque mode, l sommets sont bas et r hauts. Une cellule est une fonction de T modes
vers les états. La couche j exige exactement j sommets hauts. Les deux couches sont k et k+1.
Chacune possède ses marges propres ; les seules marges totales égales à1 sont insuffisantes.

Les pentes sont :

    uL=(T−k)(m−h)/(Tl), uH=k(m−h)/(Tr),
    vL=r(T−k)(k+1−T)/(Tl), vH=k(k+1−T)/T,
    dType*(q)=uType q+vType, 0≤uType≤1.

Pour une population à catégories fixes c=(type, degré entier ou charge), les données sont :
n(t,c) rationnelle non négative, effectif l/r de chaque côté dans chaque mode,
charge δ(c)=d(c)−dType*(q), somme des charges nulle dans chaque mode,
et somme haute des charges nulle sur tous les modes.
Les catégories peuvent être absentes. Les valeurs d(c) doivent conserver les bornes entières
0≤d(c)≤q+σ(c). Les marges du tenseur de catégories sont n(t,c)u(layer,type(c)).

CP fini est l'existence d'un véritable tenseur naturel central, équivalente à l'intégralité
et aux bornes des d*+δ, aux centrages par mode et au centrage haut total.
CP éventuel, dans une classe modulo Pdeg, exige en plus :

    uType s+vType+δ entier ;
    vType+δ≥0 si uType=0 ;
    σ−vType−δ≥0 si uType=1.

Ces dernières contraintes persistent quand q augmente. Un certificat réel sur les populations
ne prouve pas à lui seul CP. Le constructeur CP.2 doit être raccordé aux degrés prescrits.

Pour le profil canonique, poser fL=fract(dL*), fH=fract(dH*),
K=l fL+r fH∈ℤ et J=Tr fH∈ℤ. Écrire J=T bMark+e avec 0≤e<T.
Le nombre j(t) de hauts marqués vaut bMark ou bMark+1, exactement e modes
ayant la seconde valeur. Les bas marqués sont K−j(t). Il faut prouver :

    0≤j(t)≤r, 0≤K−j(t)≤l,
    Σ_t j(t)=J,
    δbal=1−fType sur les marqués et −fType ailleurs,
    ||δbal||²=T[l fL(1−fL)+r fH(1−fH)].

Ces comptes, intégralités et bornes sont des conclusions arithmétiques, pas des hypothèses
cachant l'identification canonique.

Le contrat opérationnel historique reste : un encodeur et un transducteur communs à toutes
préparations et politiques adaptatives, label lu à l'initialisation seulement, action avant
observation, m états pour toute mémoire persistante, temps externe, aucune graine extérieure
persistante. Les clones sm servent uniquement à comparer les valeurs mathématiques puis
sont quotientés exactement avant de revenir aux m états du contrat.

## Ce qui est réellement général dans les fichiers actuels

| Source et déclaration | Généralité réellement fournie | Restriction restante |
|---|---|---|
| `PopulationComparison` : `feasible_mix`, `objective_mix`, `certificate_mix`, `certificate_smul` | C fini arbitraire, charges réelles, support explicite, deux marges de couches ; mélange de témoins effectifs, pas échange inf/sup | `Population C=Fin 3→C→ℝ`, cellules C³, coefficient 3 |
| `PopulationAggregation` : `sum_fibers`, `sum_counts`, `sum_fibers_dependent` | Toute application I→C entre ensembles finis, fibres vides incluses | Ces trois lemmes sont réutilisables tels quels ; les définitions `aggregate` et `LabeledFeasible` qui suivent sont ternaires |
| `PopulationLift` : `count_nonneg`, `count_pos_at`, `count_mul_average` | I,C finis arbitraires et catégories absentes traitées sans division illégitime | `uniformLift`, produits et marges restent à trois coordonnées |
| `PopulationEnergy` : `variance_identity`, `variance_nonneg` | Moyennes et variances sur fibres finies arbitraires | Les tests du produit et du carré sont écrits pour trois modes |
| `PopulationEquivalence` : `uniform_objective_identity`, `uniform_energy_eq`, `population_certificate_iff` | Étiquettes I et catégories C arbitraires, valeurs EReal infinies incluses, marges normalisées explicites | Trois modes et perte `2*dispersion`, qui doit devenir `(T−1)*dispersion` |
| `PopulationReplication` : `count_eq_indicator`, `count_clone` | Comptage sur I×Fin s, s naturel arbitraire, cardinalités nulles incluses | Le reste de la réplication conserve trois modes |
| `PopulationReplication.replication_certificate_iff` | Équivalence constructive pour tous les seuils réels R et s>0 ; aucune hypothèse de finitude de toute énergie | Trois modes ; ne définit pas encore une égalité entre deux infima EReal |
| `PopulationDenominators.rational_multiple_integral` | Toute rationalité non négative et multiplicateur divisible par le dénominateur | Réutilisable tel quel ; produit global de dénominateurs actuellement sur Fin3×C |
| `PopulationRealization.count_equiv`, `count_sigma_fin` | Comptes de fibres génériques et équivalences de types finis | `exists_population_partition` est indexé par Fin3 |
| `IntegerBlockBalancing` : tous `DegreeSix.Blocks.*` | J fini quelconque, blocs quelconques γ:J→B ; transferts, mesure, terminaison, moments, bornes, aucune borne artificielle | Dépendance d'importation D6, mais les signatures/proofs combinatoires n'imposent ni Fin3 ni Fin16 |
| `BalancedBlockCounts.balanced_two_levels`, `two_level_sum`, `replicated_mark_count` | Tout Finset d'un type I, b,s,N,j naturels arbitraires | Le premier impose une moyenne strictement entre b et b+1 ; les moyennes entières demandent une branche supplémentaire |
| `PopulationCentering` : centrage, changement de moyenne et égalité d'énergies | I fini non vide arbitraire ; aucun rang ou support connexe requis | Trois modes ; pénalité explicite somme de trois différences |
| `PopulationInvariants`, `PopulationModes`, `PopulationTermination` | Populations sans borne de degrés ou de dénominateurs ; chaîne réellement construite | Fin3 dans toutes les données ; échanges 01/12 et calculs par `fin_cases` |
| `CloneBlocks.balanced_clone_certificate` | Catégories C et types de côté S arbitraires, bornes L/U et moments explicites | Trois modes, deux couches, aucune identification canonique générale fournie |

La couche Fin2 n'est pas une spécialisation D6 indue : les deux couches adjacentes k,k+1
suffisent aussi au PB général. En revanche, leur contenu doit être paramétré par k et T,
et non par les couches physiques 1/2 du D6.

## Ce qui est expressément D6

- `Population C` et `CategoryWeights C` fixent partout Fin3 et la currification C³.
- `PopulationD6` fixe les quatre catégories canoniques D6 et les seize étiquettes.
- `PopulationGlobalPB.global_population_certificate` impose effectif 16,
  côtés 6/10, somme de degrés 90k+4, somme haute totale 90k+4,
  borne de degré 45k+7+σ, `referenceDegree k`, `sideTarget`, `sideAllowed`.
  Ici le paramètre nommé k est l'indice de congruence D6, pas le k=floor(Tr/m) général.
- `LabelGlobalPB.labeled_global_certificate` conserve un type I arbitraire
  mais exige `Fintype.card I=16`, comptes 6/10 et les mêmes expressions affines.
- `D6BlockArithmetic`, `D6PartitionCounts`, `D6CanonicalQuotient` identifient les
  comptes spécifiques du candidat de degré six. Le `canonical_quotient_certificate`
  actuel ne constitue pas une identification pour K,J arbitraires.
- `PhysicalGlobalPB` transporte vers les groupes physiques D6.
- `GlobalPBMain.global_profile_minimum` est un `IsLeast` sur tous les profils D6
  satisfaisant `ProfileConditions (45*k+7)`. C'est réellement global dans ce domaine,
  mais n'a ni quantificateur T ni m général.
- `PlanProfileConditions.realized_global_profile_minimum` raccorde les plans entiers
  et atteint le minimum pour q≥97, q%45=7 ; le CP ultérieur donne l'équivalence de
  faisabilité D6 à tout q%45=7. Aucun de ces énoncés ne réalise CP général.

## Chaîne concrète de signatures proposées

Les signatures ci-dessous décrivent des obligations à écrire, pas du code Lean compilé.
Un nouveau namespace et de nouveaux fichiers préserveront les sources gelées.
Les noms sont indicatifs ; les types et conclusions sont essentiels.

### 1. Cellules, marges, dual et certificats de tout horizon

Utiliser un type `Mode` fini et `Cell Mode C := Mode → C`, avec
`T:=Fintype.card Mode`. Pour PB final prendre `Mode=Fin T`, T≥2.
Deux couches `Layer:=Fin 2` restent appropriées.

    Population Mode C := Mode → C → ℝ
    CategoryWeights Mode C := Fin 2 → (Mode → C) → ℝ
    margin β l t c := Σ e, if e t=c then β l e else 0
    objective δ n β x :=
      Σ t,c, n t c*(2*δ c*x t c−T*(x t c)^2)
      + Σ l,e, β l e*(Σ t, x t (e t))^2
    Feasible u allowed n β :=
      β≥0 ∧ (¬allowed l e → β l e=0) ∧
      (∀ l t c, margin β l t c=n t c*u l c)
    Certificate u allowed δ n R :=
      ∃ β, Feasible u allowed n β ∧ ∀ x, objective δ n β x≤R

Prouver par sommes finies `margin_mix`, `objective_mix`, `certificate_mix`,
`certificate_smul`. Ces identités ne requièrent ni connexité ni stricte positivité.

### 2. Action des permutations et premières comparaisons

Pour π:Perm Mode, une convention cohérente est :

    permutePopulation π n t c := n (π t) c
    permuteWeights π β l e := β l (e ∘ π.symm)
    permutePotential π x t c := x (π t) c

Prouver l'égalité des marges/objectifs après changement de variable.
Hypothèse exacte sur allowed :
`∀ π l e, allowed l (e ∘ π) ↔ allowed l e`.
Dans PB, allowed est le nombre total de côtés hauts égal à k+l.val ; son invariance
doit être démontrée par `Equiv.sum_comp`, et non supposée dans le théorème final.

Avec π=swap(s,t), construire le témoin pour un mélange d'une population et de son échange.
L'hypothèse de symétrie ne porte pas sur la population ni sur un concurrent individuel :
elle porte seulement sur les règles de support et les marges u indépendantes du mode.

### 3. Transferts des moments hauts et terminaison

Définir H:Mode→ℕ, transfert (H_s−1,H_t+1) quand H_t+2≤H_s et
θ=1/(H_s−H_t) réel. Réutiliser `Blocks.transfer_measure_descent`
et `Blocks.transfer_sum` sur J=Mode, plutôt que refaire une preuve à T cas.

    exists_balanced_population_certificate :
      Certificate ... n R →
      (∀ t, moment w n t=(H t:ℝ)) →
      ∃ K nbar,
        Moves H n K nbar ∧
        Certificate ... nbar R ∧
        (∀ t, moment w nbar t=(K t:ℝ)) ∧
        (Σ t,K t=Σ t,H t) ∧
        (∀ s t,K s≤K t+1)

Ici Moves doit être une relation inductive dont chaque étape est le mélange réel ci-dessus ;
aucun `Moves H n K nbar` fourni par l'appelant.
Ajouter rationalité, nonnégativité, totaux de catégories et moments communs par mode.
Les populations intermédiaires rationnelles ne sont jamais déclarées CP sur m états.

### 4. Agrégation, relèvement et réplication

Généraliser les comptes de fibres et l'agrégation en sommant sur les cellules étiquetées
a:Mode→I ayant g(t,a_t)=e_t. Le relèvement uniforme est :

    uniformLift g β l a :=
      β l (fun t => g t (a t)) / Π t, count (g t) (g t (a t))

Les facteurs de dénominateur sont strictement positifs pour les cellules réellement étiquetées.
Si une catégorie est absente dans un mode, la nonnégativité et sa marge nulle imposent
β=0 sur toute cellule qui la contient. Conserver toutes les catégories à population nulle.

Pour des marges totales normalisées u0+u1=1, établir :

    labeledObjective (uniformLift g β) (δ∘g) p
      = populationObjective β n (average g p) − (T−1)*dispersion g p

La variance d'un produit de lois indépendantes est la somme des variances.
T≥1 suffit au signe du coefficient T−1 ; PB final a T≥2.
En déduire `uniform_energy_eq` dans EReal et `population_certificate_iff`.
Puis obtenir `replication_certificate_iff` pour tout s>0 et R réel.
Ne pas confondre cette dernière avec une identité d'infima encore non définis.

### 5. Dénominateurs, réalisation et équilibrage des blocs

Effacer les dénominateurs sur Mode×C. Réaliser les populations naturelles
sur `Fin(s*m)` dans chaque mode par les équivalences Σ c,Fin(count t c)≃Fin(s*m).
Les fibres vides sont autorisées ; s>0 est prouvé.

Appliquer `Blocks.exists_balanced_moves` sur J=Mode×Fin(s*m),
bloc γ(t,i)=(t,side(g t i)).
Généraliser le raccord de chaque transfert au mélange avec la permutation d'étiquettes
dans un même bloc. Conserver tous les moments de bloc, les bornes de degrés et le certificat
à seuil sR. Cette étape construit un couplage réel ; elle ne construit pas les cellules entières CP.

### 6. Identifier et quotienter le clone sans hypothèse d'arrivée canonique

Du total Σ_t K_t=k*a et de l'équilibrage K_s≤K_t+1, déduire
K_t∈{floor(k*a/T),ceil(k*a/T)} ; les comptes de ces deux valeurs sont imposés par le reste.

Dans le bloc haut du mode t, cardinal s*r et somme s*K_t donnent après BR exactement
s*j_t degrés supérieurs. Dans le bloc bas, cardinal s*l et somme s*(a−K_t)
donnent s*(K−j_t) degrés supérieurs. Prouver également les branches de moyenne entière :
les lemmes `balanced_two_levels` stricts actuels ne suffisent pas lorsque fType=0
ou j_t=0, r, K−j_t=0, l.

Construire les catégories (side,mark) et prouver que les comptes sont s fois ceux
d'une population canonique sur m états. Fournir les bijections internes nécessaires,
puis appliquer la réplication constructive dans le sens clone→original.
La conclusion du lemme global de certificats doit être exactement :

    general_pb_certificate :
      [données et conditions finies explicites IG/CP]
      → Certificate u allowed δ_source n_source R
      → Certificate uCanon allowedCanon δCanon nCanon R

Cette conclusion est le progrès décisif vers PB ; une population finale équilibrée
mais non identifiée n'est pas une clôture de FCL-140.

### 7. Valeurs EReal, minima et atteinte

Définir energy par le supremum de tous les potentiels, puis F par l'infimum sur le
sous-type des couplages faisables. Le supremum vaut au moins0 grâce au potentiel nul.
Un domaine faisable vide a infimum +∞ ; le cas final IG doit prouver sa non-vacuité
via le couplage symétrique B0, sans la masquer dans une notation min.

Pour tout couplage source d'énergie finie, le lemme de certificats donne des couplages
canoniques aux bornes appropriées. La comparaison EReal par densité des réels traite
aussi une énergie source +∞. Elle ne doit pas supposer toutes les énergies finies.

Prouver séparément la compacité du polytope faisable et la semi-continuité inférieure
de l'énergie (supremum de fonctions affines continues). Construire un point d'énergie
finie lorsque nécessaire, avec traitement direct de l'exception T=2,r=m/2.
Conclure l'existence d'un couplage canonique minimisant et l'égalité des minima :

    ∃ Bcanon, Feasible Bcanon ∧
      IsLeast {v:EReal | ∃ δ B, CPclass δ ∧ Feasible B ∧ energy B δ=v}
        (energy Bcanon δCanon)

Ce résultat ne doit ni donner la valeur numérique, ni imposer unicité ou rationalité.

### 8. CP éventuel et pont avec le contrat IG

Généraliser CP.2 : tout nombre de modes T, masse A, couche j≤T, degrés naturels
de somme A par mode, somme haute totale jA. Construire la matrice binaire puis
affecter les étiquettes avec leurs multiplicités. Inclure A=0,j=0,j=T explicitement.

En déduire CP fini, puis CP éventuel dans toute classe modulo Pdeg avec toutes les
bornes persistantes. Pour le profil canonique issu du quotient, préserver les mêmes
valeurs de degré dans l'intervalle [0,q+σ], puis vérifier sa persistance pour tous les
q assez grands de la classe. L'état auxiliaire dilaté ne devient jamais la mémoire
du modèle causal final.

L'affirmation que la constante IG vaut c²/(2m) fois cette énergie requiert le théorème
IG général sur les vrais minima et son pont opérationnel à T tours. PB abstrait seul
n'établit ni IG général, ni les limites inverses T-ièmes, ni la normalisation pondérée historique.

## Cas vides et dégénérés à tester dans les preuves

1. Catégorie absente dans un mode : n(t,c)=0 ; marge nulle, toutes cellules incidentes nulles.
   Ne pas imposer que toutes les catégories soient occupées.
2. Catégorie globalement absente : toutes les sommes sont nulles ; la garder dans C est légitime.
3. Type I vide dans les lemmes d'agrégation : certaines identités restent vraies ;
   le centrage par division par card I doit demander non-vacuité ou traiter ce cas séparément.
   PB final a m≥2 et l,r>0, donc I non vide est déductible.
4. Type Mode vide : les formules algébriques ont des conventions différentes pour les produits ;
   ce n'est pas un cas PB. Demander T≥2 au pont IG et au théorème final.
5. s=0 : exclu du quotient et de la réplication inverse ; s>0 doit être établi par le
   produit des dénominateurs, pas ajouté a posteriori.
6. fL=fH=0 : profil canonique nul et N0=0. Un couplage normalisé donne énergie0
   au profil nul par positivité de la forme ; traiter directement.
7. Une seule fraction nulle : des catégories marquées/non marquées disparaissent ;
   ne pas appliquer une preuve nécessitant quatre populations positives.
8. e=0 : un groupe de modes est vide et j(t) est constant. L'autre groupe a tous les modes.
9. j=0 ou r, K−j=0 ou l : blocs marqués ou non marqués vides ; les moyennes entières
   doivent produire des degrés constants et conserver les bornes.
10. h=0 : la couche supérieure limite entière possède masse proportionnelle nulle ;
    uL=uH=1 mais la couche supérieure des témoins à q fini peut avoir masse constante non nulle.
    Les charges ne sont donc pas forcées à0. Conserver δ≤α en bas, δ≤1+α en haut.
11. k=0 : chaque charge haute doit être0 par CP et nonnégativité ;
    k=T−1 : chaque charge basse doit être0 par les bornes complémentaires et le centrage.
12. T=2,r=m/2 : couplage dominant non connexe possible ; coefficient global nul.
    Le traiter sans hypothèse de positivité définie sur tout U.
13. Supports singuliers, disjoints ou non connexes : conserver les énergies +∞ et
    ne jamais substituer une matrice inversible sans preuve.
14. Classe CP vide : un théorème d'existence d'optimum canonique ne peut être tiré de
    « tous les concurrents sont dominés » par vacuité. Prouver une graine, ou demander
    explicitement un témoin CP source et démontrer ensuite la non-vacuité de chaque classe IG.
15. Moyennes fractionnaires rationnelles : jamais déclarer les populations mélangées réalisables
    dans les m états d'origine avant effacement des dénominateurs et quotient.
16. Petits q avec a<0 ou couches GH non stabilisées : hors de l'assertion éventuelle PB ;
    les signatures finies doivent demander a,b≥0 lorsqu'elles construisent les cellules.
17. Plusieurs profils minimisants ou couplages optimaux : PB est une existence ;
    aucune stricte séparation, unicité, rationalité générale ou minimisation de variance ne suit.
18. Une borne R en norme des profils : utile pour l'identification de la liste D_s,
    mais ne doit pas remplacer la comparaison de tous les profils CP par une recherche bornée.

## Ordre de travail conseillé et obligations encore ouvertes

Le premier lot doit définir le calcul sur cellules de tout horizon et compiler les mélanges,
marges, permutations et transferts terminants. Il réutilise les lemmes Blocks génériques
existants et prépare directement le PB réel. Le lot suivant doit fermer agrégation/relèvement,
réplication et clone, puis le quotient canonique et les cas arithmétiques limites.
Enfin viennent CP général, la comparaison EReal et l'atteinte.

La clôture de FCL-140 exige toutes ces étapes. Une nouvelle extension de quelques lemmes
de convexité, même entièrement compilée, reste un jalon partiel ; elle doit être enregistrée
comme telle. La compilation, l'audit d'axiomes et la conservation des artefacts préexistants
restent nécessaires au moment de l'acceptation.

## Empreintes des sources de référence observées

- `proofs/population_balancing_global.md` :
  `33057b5796015258636d1882e8167366912bdb8a43571cc7c5f9d04cb284437a`.
- `formal/degree_six/DegreeSix/PopulationComparison.lean` :
  `804f16f9c9daec4847ee7aeb66375e0cd34c0400054deb0431ea6941410666f0`.
- `formal/degree_six/DegreeSix/IntegerBlockBalancing.lean` :
  `7d749450e64904a81cafb26443f84ab5c66e0012e19e63d558857a83180a24de`.
- `experiments/lean_global_20261012/validation_025/verification.json` :
  `7903349ef56fb1a85737765f8712d1a9f64f7c9d473a7b4d5609c79adc618b28`.

Statut de ce rapport : revue de portée et plan de signatures, aucune nouvelle preuve compilée,
aucune revendication de clôture de PB général, aucune nouveauté historique établie.

