# Revue interne : extension PB générale et conséquences arithmétiques

13 octobre 2026. Revue en lecture des sources locales, sans compilation ni réseau.
Le seul fichier produit par cette tâche est le présent rapport.
`main_v0_3.tex`, les sources et le PDF 0.2, le registre, STATE et les validations gelées sont préservés.

Statut final de la revue : dix modules stabilisés ont été lus. Les modules arithmétiques,
GeneralLabeledMixing, GeneralLabeledBlockBalancing, GeneralPopulationRealization et
GeneralLabeledCentering ont été examinés après le signal explicite de stabilité propre
de leur auteur. Les empreintes et archives correspondantes sont consignées en fin de note.

## Portée et méthode

La lecture détaillée porte sur dix modules, soit 99 théorèmes ; elle ne prétend pas
relire l'ensemble des 271 nouveaux théorèmes du lot général et arithmétique gelé.

Les modules ciblés sont une extension en développement au-delà du certificat accepté 025.
Leur compilation individuelle propre, quand elle est observée dans une archive correspondant
exactement à la source courante, est une pièce de développement. Elle n'est pas assimilée à
un nouveau rejeu global ni à la fermeture de PB pour tous les paramètres IG.

Cette revue est interne au laboratoire et effectuée par un agent distinct des auteurs des
modules ciblés. Elle ne remplace ni l'audit d'axiomes à intégrer au prochain certificat,
ni une relecture scientifique externe du manuscrit complet. L'auteur de cette revue a écrit
les modules de produit/variance/relèvement dont plusieurs sources ciblées dépendent ;
la revue n'est donc pas présentée comme indépendante de toute la chaîne de dépendances.

Aucune erreur mathématique substantielle n'a été relevée dans les modules stables examinés.
Des limites importantes de portée sont détaillées ci-dessous. La nouveauté historique
demeure non établie ; aucune source bibliographique supplémentaire n'a été ouverte.

## Objets et hypothèses communes réellement utilisés

`GeneralPopulation.Population Mode Category` est Mode→Category→ℝ.
Les cellules générales peuvent être un type fini arbitraire ; les interfaces complètes
PB utilisent Layer×(Mode→Category). Les poids restent réels, sans intégralité des cellules.
Les couches sont un type fini arbitraire dans plusieurs lemmes ; l'application IG choisira
les deux couches adjacentes avec les bons supports.

Le dual de population est exactement

    Ψ(β,n,x)=Σ_t,c n(t,c)[2δ(c)x(t,c)−H x(t,c)²]
              +Σ_e β(e)[Σ_t x(t,incidence(e,t))]².

H est un coefficient réel explicite. L'application physique PB exige H=card Mode,
avec card Mode≥2. Laisser H général dans les identités algébriques est légitime, mais
aucune spécialisation physique ne peut être déduite sans établir cette égalité.

La faisabilité exige la nonnégativité des populations et des cellules, l'annulation
des cellules interdites et chaque marge séparée (couche,mode,catégorie) égale à n(t,c)u(l,c).
Le `partialEnergy` est l'infimum EReal sur ce véritable sous-type de couplages.
Le supremum énergétique contient le potentiel nul, donc vaut au moins0 ; le problème
infaisable a valeur +∞, jamais une valeur numérique choisie par défaut.

Côté étiqueté, g:Mode→Label→Category est arbitraire ; les charges peuvent être
mode par mode. `labeledEnergy` optimise sur tous les potentiels étiquetés.
`LabeledFeasible` conserve toutes les marges de chaque couche, pas seulement leur somme.
Les catégories absentes et supports singuliers sont admis par construction.

## GeneralPopulationFirstPhase

Six résultats relient effectivement les transferts construits aux témoins énergétiques.

- `moves_certificate` transporte un vrai certificat le long de la relation inductive
  `Balancing.Moves`. Chaque pas est le mélange de la population avec l'échange de deux
  modes, de poids 1/(H_s−H_t), sous H_t+2≤H_s.
- `balanced_population_certificate` construit la chaîne jusqu'à K_s≤K_t+1 pour tous s,t.
  Il suppose un certificat source, des moments exacts naturels H et la rationalité de n.
  La nonnégativité source est déduite du certificat. Il conserve ΣH, les totaux de catégories,
  la rationalité, la nonnégativité et tout moment initial commun aux modes.
- `clear_population_certificate` construit s>0 et des populations naturelles k(t,c)
  avec k=s n, ainsi qu'un certificat à seuil sR. Aucun dénominateur maximal artificiel n'est fixé.
- `balanced_integral_population_certificate` compose ces deux étapes et conserve les
  moments hauts après multiplication par s.
- `moves_partial_energy` ordonne les vrais infima EReal le long de chaque chaîne.
- `balanced_population_extended_value` construit une population équilibrée et démontre
  l'inégalité des vrais infima, y compris si le modèle source est infaisable ou d'énergie infinie.

Hypothèse de symétrie : allowed(cellPermutation π e)↔allowed(e) pour toute permutation
des modes. Elle porte sur les règles du modèle, pas sur la population ni sur le concurrent.
Elle est une véritable hypothèse de l'API abstraite. Pour le PB final, il faudra la démontrer
pour les cellules dont le nombre de côtés hauts est k ou k+1.

La terminaison est un argument sur ΣH_t² dans ℕ, sans catalogue borné ni accessibilité
fournie par l'appelant. Les populations mélangées ne sont pas déclarées réalisables dans
les m états d'origine. Les k sont des populations naturelles ; aucune conclusion d'intégralité
des cellules β (CP) n'en découle.

Le résultat final est encore une population équilibrée p avec moments K et un couplage réel.
Il n'identifie pas cette population à la population canonique de fractions fL/fH.

## GeneralPopulationEnergyEquivalence

Ce module définit le véritable infimum étiqueté, avec des charges Mode→Label→ℝ.

`population_partial_energy_le_labeled` agrège tout concurrent étiqueté et restreint les
tests aux potentiels constants par catégorie. Aucun seuil H≥1, somme de pentes normalisée,
rang, finitude ou atteinte n'est requis dans ce sens.

`labeled_partial_energy_le_population` utilise le relèvement uniforme effectif. Son sens
exige H≥1 et Σ_l u(l,c)=1 pour chaque catégorie. Les cellules des catégories absentes
s'annulent en conséquence de la faisabilité ; aucune hypothèse d'occupation totale n'est ajoutée.

`population_labeled_partial_energy_eq` est donc une vraie égalité entre deux infima EReal,
sous ces hypothèses explicites. Elle n'est plus seulement une équivalence à seuils finis.
Elle traite aussi les ensembles faisables vides et les valeurs +∞ sans hypothèse d'atteinte.

Le coefficient H−1 dans la perte de dispersion des modules importés explique exactement
le seuil H≥1. Toute prétention de cette même inégalité pour H<1 exigerait une autre preuve.

Le domaine de ce module est celui des potentiels non restreints.
Le raccord au sous-espace physique U centré par mode est maintenant démontré séparément
par `GeneralLabeledCentering`, sous marges totales1, charge centrée, Mode et Label
non vides et H≥card Mode. L'égalité des infima population/étiquettes ne suffisait
pas à elle seule à établir ce raccord ; la décomposition des moyennes est désormais
disponible et ses hypothèses doivent être vérifiées dans la spécialisation IG.

## GeneralLabeledReplication

`counts_clone` établit exactement counts(g cloné s)=s·counts(g), y compris s=0
et les fibres vides.

`labeled_partial_energy_clone` prouve, pour toute configuration g et charge catégorielle δ,

    F_labeled(g cloné s, δ répétée)=s·F_labeled(g,δ).

Il utilise l'égalité étendue population/étiquettes et l'homogénéité déjà prouvée des vrais infima.
Hypothèses : ensembles Mode/Label/Category/Layer finis, H≥1, Σ_l u(l,c)=1.
Aucune invariance des charges entre modes, finitude énergétique, occupation totale
ou symétrie d'un optimiseur n'est requise.

Pour s=0, l'égalité utilise explicitement 0·(+∞)=0 dans EReal.
Cela est cohérent avec la population nulle, faisable par β=0 et de valeur0.
Ce cas ne fournit pas un quotient inverse. Le retour PB d'un clone exige toujours s>0,
construit par l'effacement des dénominateurs.

Les copies sont des objets de comparaison mathématique ; aucun type de machine causale
ni mémoire opérationnelle supplémentaire n'est introduit par ce module.

## GeneralPopulationRealization

Les quatre théorèmes construisent une réalisation sur un ensemble commun de labels.

`exists_population_partition` prend k:Mode→Category→ℕ et N:ℕ, avec
Σ_c k(t,c)=N pour chaque mode. Il construit g:Mode→Fin N→Category tel que
counts(g,t,c)=k(t,c). La construction passe par l'équivalence entre Fin N et
la somme disjointe des Fin(k(t,c)). Les catégories absentes et N=0 sont inclus.
La construction de partition ne nécessite pas que Mode soit non vide.

`population_partial_energy_eq_of_counts` vaut pour toute réalisation g avec ces comptes,
pas uniquement celle construite. Sous H≥1 et Σ_l u(l,c)=1, il identifie exactement
les vrais infima EReal population et étiqueté, y compris si l'ensemble faisable est vide.

`population_certificate_realized` part d'un véritable certificat de population et
construit g puis un couplage étiqueté réel faisable, dont l'objectif est borné par R
pour tous les potentiels. L'égalité des vrais infima est conservée.
`exists_population_realization_value` fournit la réalisation et cette égalité sans
supposer l'existence d'un certificat fini ni celle d'un couplage faisable.

La distinction est essentielle : les comptes de population k sont naturels,
mais les cellules du couplage B construit sont RÉELLES, issues du relèvement uniforme.
Ce module ne prouve aucune réalisation CP par cellules naturelles, et ne réalise
pas automatiquement le tableau sur les m labels initiaux lorsque N=s·m.

## GeneralPopulationMinimum

Les huit résultats démontrent continuité des tests en β, semi-continuité inférieure EReal
du supremum, fermeture de la faisabilité, majoration de chaque cellule par sa marge,
compacité du domaine et atteinte du vrai infimum.

La compacité exige `[Nonempty Mode]`. Un mode fixé t0 permet la borne

    0≤β(e)≤n(t0,incidence(e,t0))u(layer(e),incidence(e,t0)).

Aucune positivité de cette borne n'est supposée : si elle est négative, les contraintes
rendent simplement ce coin du domaine infaisable. Toutes les cellules sont bornées car
chaque cellule possède une incidence dans chaque mode. Les types Cell et Category peuvent
être vides lorsque les hypothèses restent cohérentes.

`exists_minimizing_coupling` demande un témoin de faisabilité. Il construit β minimisant
sans supposer énergie finie ; le minimum peut valoir +∞.
`exists_finite_minimizing_coupling` exige séparément un certificat réel fini et déduit
la finitude du minimiseur. La finitude n'est donc pas cachée dans la preuve de compacité.

Ces théorèmes ne prouvent pas la non-vacuité du polytope IG pour tous les paramètres,
ni l'existence d'une valeur énergétique finie pour le profil canonique général.
Il faudra fournir les témoins appropriés, avec traitement du cas T=2,r=m/2
et des couches limites nulles. Le fait que le minimum soit atteint ne suffit pas à
identifier le profil minimisant parmi tous les profils CP.

## GeneralLabeledMixing — stable après accord de l'auteur

Source lue après le signal de stabilité propre, archive
`general_mixing_attempt_008_DegreeSix_GeneralLabeledMixing`.

Un échange involutif porte sur deux labels i,j dans un seul mode s.
Les poids et la charge sont mélangés par la même matrice bistochastique.
La charge n'est pas supposée égale sur les deux labels échangés.

`mixed_objective_identity` est exact pour H,a réels quelconques et suppose uniquement
les marges totales1 du mode échangé :

    Ψ(mixed B,mixed δ,p)
      =Ψ(B,δ,mixed p)−(H−1)a(1−a)·dispersion(p).

Les identités précédentes justifient séparément les parties linéaire, carrée et cellulaire.
Le facteur correct est H−1 ; aucun facteur card Mode n'est introduit dans la variance
de l'unique coordonnée échangée.

`mixed_objective_le` et `mixed_energy_le` en déduisent la contraction du vrai supremum
sous H≥1 et 0≤a≤1, énergie +∞ comprise, sans potentiel maximisant supposé.
Le lemme spécialisé `mixed_energy_le_card_mode` requiert card Mode≥2.

`swapped_feasible` et `mixed_feasible` exigent g(s,i)=g(s,j).
Cette condition conserve le support catégoriel et chaque marge de couche.
`feasible_mixed_energy_le` fournit à la fois le témoin faisable et la contraction ;
`mixed_certificate` transporte tous les seuils réels.
Les marges normalisées viennent explicitement de Σ_l u(l,c)=1.
Les couches nulles, catégories absentes et blocs de masse nulle ne sont pas exclus.

Il s'agit de l'ingrédient énergétique nécessaire à BR général, pas encore de la chaîne
complète clone→profil canonique sur les m états d'origine.

## GeneralLabeledBlockBalancing — stable après accord de l'auteur

Source lue après le signal de stabilité propre, archive
`general_block_attempt_1791872311103274788_GeneralLabeledBlockBalancing`.

Les sept théorèmes raccordent les transferts naturels à de véritables couplages réels.
Le bloc d'un label est (mode,catégorie). Un transfert entre deux indices du même bloc
conserve le décalage réel a(c) de leurs charges D−a(c) et correspond EXACTEMENT
au mélange avec l'échange de ces deux labels. Le poids est 1/(D_i−D_j),
avec D_j+2≤D_i ; il appartient donc à [0,1].

`block_moves_profile_certificate` transporte chaque certificat réel fini.
`block_moves_coupling_energy` construit, pour tout couplage source faisable, un
couplage cible faisable de vraie énergie EReal inférieure ou égale. Le sens avec +∞
n'est pas supprimé ; aucun optimiseur ni potentiel maximisant n'est supposé.
`block_moves_partial_energy_le` ordonne ensuite les véritables infima étiquetés.

Les trois énoncés d'existence construisent la chaîne terminante grâce à
`Blocks.exists_balanced_moves`, général sur tout type fini Mode×Label :
profil équilibré avec certificat, variante conservant les bornes L/U de chaque bloc,
et profil équilibré dont le vrai infimum ne dépasse pas celui du profil initial.
Tous les moments pondérés par une fonction des blocs sont conservés.

Hypothèses énergétiques explicites : H≥1 et Σ_l u(l,c)=1.
Les catégories et labels ne doivent pas être tous occupés, et les cellules peuvent
être nulles. Aucun nombre de modes Fin3 ni nombre d'états Fin16 n'est fixé.
L'assertion sans certificat fini n'est pas inférée d'un témoin de borne inexistant ;
elle compare directement les couplages puis les infima.

Le module ne démontre pas encore que les niveaux équilibrés sont les voisins des
degrés relaxés IG. Cette identification nécessite les sommes hautes équilibrées
de la première phase et leur raccord aux tailles l/r et aux fractions fL/fH.
Il ne construit pas les cellules naturelles CP et ne quotientte pas le clone.
Les charges centrées nécessaires au domaine U doivent être déduites de la conservation
des moments. Le passage du dual centré au dual non restreint est désormais fourni par
GeneralLabeledCentering, sous ses hypothèses explicites.

## GeneralLabeledCentering — stable après accord de l'auteur

Les dix-huit théorèmes concernent les types finis Mode, Label et Layer, avec un même
ensemble Label dans chaque mode. Les résultats de recentrage des potentiels et d'égalité
des énergies demandent explicitement `[Nonempty Mode]` et `[Nonempty Label]`.

`Centered p` signifie Σ_i p(t,i)=0 séparément pour chaque mode.
`NormalizedMargins B` signifie Σ_l labeledMargin(B,l,t,i)=1 pour chaque label,
et `centeredEnergy` est le vrai supremum EReal sur le sous-type des potentiels centrés.

`centered_objective_shift` démontre, pour des charges et potentiels centrés et des
marges normalisées, l'identité exacte

    Ψ(B,δ,p+μ)=Ψ(B,δ,p)
                  +card Label[(Σ_t μ_t)²−H Σ_t μ_t²].

L'identité algébrique admet même des poids B signés ; la faisabilité physique fournit
ensuite leur nonnégativité. L'existence d'un mode garantit la masse totale card Label.
Aucune normalisation d'une couche isolée n'est substituée à la somme des marges.

`objective_center_decomposition` remplace μ par la vraie moyenne de chaque mode.
Cauchy-Schwarz, démontré dans `square_sum_means_le`, rend la correction non positive
si H≥card Mode. `centered_energy_eq_labeled` et sa spécialisation H=card Mode
démontrent alors l'égalité des deux vrais suprema, valeur +∞ comprise.
Aucun rang plein, support connexe, potentiel maximisant ni finitude énergétique
n'est demandé.

`feasible_normalized` déduit les marges totales1 de LabeledFeasible et Σ_l u(l,c)=1.
`feasible_centered_energy_eq` applique l'égalité au même vrai couplage non négatif.
`centered_certificate_iff` conserve ce témoin à chaque seuil R.
`centered_population_certificate_iff` raccorde enfin le certificat physique centré
au certificat de population catégoriel via le relèvement uniforme déjà démontré.

Cet ingrédient général du raccord U est donc acquis dans les sources de développement
examinées. Il reste à vérifier le centrage des charges IG, les pentes normalisées et H=T
dans l'application canonique, puis à composer la chaîne PB complète.
Le théorème n'est pas annoncé sans ses hypothèses de non-vacuité ; il ne remplace pas
une analyse séparée des interfaces génériques à Mode ou Label vide.

## ArithmeticFieldObstruction

Ce module tire du degré minimal exactement6 :
l'intégralité sur ℚ (donc l'algébricité, pas une intégralité sur ℤ),
l'irrationalité réelle et le rang6 du corps engendré.
Ces résultats s'appliquent à θ, pencilEnergy(θ) et au multiple rationnel ΓE.

La racine physique est prouvée exister ; `physical_irrational_certificate` est donc
non vacu, et ne dépend pas d'une hypothèse irréalisable sur un paramètre hypothétique.

Point central : `degree_six_dvd_containing_field` et ses corollaires prennent
l'appartenance x∈K parmi leurs HYPOTHÈSES. Ils démontrent seulement la divisibilité

    6 ∣ Module.finrank ℚ K

pour un corps intermédiaire K qui contient déjà x ET muni de
`[FiniteDimensional ℚ K]`. Les trois énoncés de divisibilité de la source finale
portent explicitement cette hypothèse de dimension finie.
Ils ne démontrent PAS pencilEnergy(θ)∈ℚ(B_e) pour un couplage globalement optimal B.
Ils ne démontrent PAS que tout tel B est irrationnel, ni le théorème universel
`thm:field` du manuscrit.

L'hypothèse explicite de dimension finie évite d'interpréter le `finrank` nul
d'un espace de dimension infinie comme un degré d'extension.
Pour appliquer l'énoncé aux coordonnées toutes algébriques d'un optimum, il faut
encore établir la finitude du corps engendré par cette famille finie de coordonnées,
puis l'appartenance d'E*. Ces étapes demeurent des obligations distinctes.

Pour NP53, il manque notamment :

1. Énergie finie du dual quadratique ⇒ compatibilité du système stationnaire sur U.
2. Descente d'une solution réelle vers le corps des coefficients, y compris en rang déficient.
3. Égalité de la vraie énergie à une expression dans ce corps.
4. Application au corps de toutes les cellules d'un optimum quelconque, et non au seul candidat.

`Coupling.stationary_energy` prouve l'évaluation quand une solution centrée est déjà
fournie ; il ne fournit pas le sens inverse de compatibilité à partir de la finitude.

## ArithmeticLimitConsequences

Les cinq théorèmes concernent le VRAI écart des minima D6,

    G(q)=q³(integerMinimum(q)−relaxedMinimum(q)),

sur la classe q≡7 (mod45). Ils utilisent la convergence globale déjà acceptée,
et non uniquement la limite d'une famille candidate.

`actual_gap_constant_irrational` démontre que C=Γ·pencilEnergy(θ) est irrationnel
dès que thetaPoly(θ)=0. Les conséquences asymptotiques demandent en plus
θ∈(lower,upper), donc la racine physique isolée.

`actual_gap_eventually_separated_from_rational` prend un rationnel a FIXÉ et prouve

    ∃ε>0, ∃Q, ∀q≥Q, q%45=7 → ε<|G(q)−a|.

La preuve peut choisir ε=|C−a|/2 et obtient Q par la convergence sur toute la classe.
Les deux témoins dépendent de a.
`actual_gap_eventually_ne_rational` en déduit l'inégalité éventuelle G(q)≠a.

`actual_gap_sequence_no_rational_limit` prend une suite naturelle q(n)→∞,
éventuellement dans la classe45,7, et exclut sa convergence énergétique vers tout
rationnel fixé a. L'argument est l'unicité de la limite, confrontée à l'irrationalité de C.
`physical_actual_gap_irrational_limit` fournit un C réel existant, irrationnel, de degré
minimal6, et la convergence des vrais écarts vers C sur le filtre de cette classe.

Quantificateurs à conserver : ∀a∈ℚ, ∃ε(a),Q(a), pas un choix uniforme sur ℚ.
Aucune irrationalité de chaque terme G(q) n'est démontrée ; une suite de rationnels
à dénominateurs variables peut converger vers C. Il n'y a ni borne uniforme de hauteur,
ni classification des cellules optimales, ni obstruction aux rayons d'incréments fixes,
ni conséquence Presburger formalisée par ce module.

## PB.7, identification canonique et CP restent ouverts

Les briques présentes ne suffisent pas à revendiquer FCL-140 pour tous les paramètres IG.
Les étapes suivantes doivent rester séparées et explicites.

1. **Spécialisation IG.** Instancier Mode=Fin T, H=T, états m, r hauts et l=m−r bas ;
   les pentes des deux couches et leur support doivent être ceux d'IG. Les signatures
   abstraites ne démontrent pas par elles-mêmes cette instanciation ni les centrages CP.
2. **Application du raccord physique centré.** L'égalité générale du dual non restreint
   et du dual sur U est désormais démontrée dans GeneralLabeledCentering.
   Vérifier ses marges normalisées, charges centrées, types non vides et H=T pour IG ;
   l'ancienne restriction Fin3 n'est plus une limite de cet ingrédient.
3. **Chaîne composée.** Composer les moments équilibrés, dénominateurs, réalisation étiquetée,
   BR dans chaque bloc et préservation des bornes persistantes en un témoin réel complet.
4. **Identification des comptes.** Les lemmes génériques de quotient de blocs fournissent
   des degrés voisins, divisibilités et histogrammes, y compris moyens entiers/blocs vides.
   Les comptes canoniques ont aussi leurs lemmes. Il reste à identifier le résultat de la
   chaîne aux comptes déterminés par fL,fH,K,J, et à fournir les réindexations internes requises.
5. **Retour exact PB.7.** Prouver que le profil obtenu dans le clone est exactement une
   répétition du profil canonique de m états, puis appliquer la réplication s>0.
   Une équivalence arithmétique de blocs isolés ne transporte pas à elle seule le couplage
   de toutes les cellules et ses contraintes de couches.
6. **CP fini général.** Construire les cellules naturelles à degrés prescrits pour toute
   couche j≤T, y compris masse0, j=0 et j=T ; un couplage réel faisable ne suffit pas.
7. **CP éventuel.** Démontrer les intégralités de classe et les inégalités persistantes
   aux pentes u=0 ou u=1. Pour h=0, les charges peuvent être non nulles malgré u=1.
8. **Atteinte globale.** Fournir le profil canonique CP, un témoin faisable, les éventuelles
   preuves de finitude, puis le minimum sur tous les profils admissibles. La compacité
   prouve l'atteinte à profil fixé, pas le caractère canonique du profil.
9. **Raccord IG général.** L'identification à la constante des vrais minima entiers et
   au contrat causal général est distincte du PB abstrait. D6 reste le domaine déjà accepté.

Les cas dégénérés à conserver sont : fractions nulles, groupe de modes supérieur vide,
catégories marquées/non marquées absentes, blocs de taille0 dans l'API générique,
moyenne de bloc entière, copie s=0 seulement dans les identités sans quotient inverse,
h=0, k=0, k=T−1, et exception T=2,r=m/2.
Une recherche bornée ni un bilan de modules compilés ne remplace ces quantificateurs.

## Archives de développement observées, sans nouveau rejeu de cette revue

Les sources suivantes correspondaient à des archives code0 et journal vide lors de la lecture :

| Module | Source SHA256 | Archive |
|---|---|---|
| GeneralPopulationFirstPhase | 8fd78c94c56fe7c2760f6697172c703a14623ed59ffb605e76e3bdd8e31a45f6 | attempt_493_DegreeSix_GeneralPopulationFirstPhase |
| GeneralPopulationEnergyEquivalence | 9692469c273f1318e57a7439a8bfb91031281f2922d425bf4a5ccf3a50ee1369 | general_equivalence_attempt_1791871497394379696_GeneralPopulationEnergyEquivalence |
| GeneralLabeledReplication | 03ad571ff7d82c27be40f1e69dab025aef5d2dde07434a9f125348190e30a24d | general_replication_attempt_1791871810859858321_GeneralLabeledReplication |
| GeneralPopulationMinimum | 41cd32b58617c6f0db42d2c50a1e0050a96b2b74a8f0c39e3cd5a6c287dc11e1 | general_population_attempt_1791868737813661163_GeneralPopulationMinimum |
| ArithmeticFieldObstruction | f09acf35d20d72634d43b814bb7655797b0cd45a03a5a112413aad3d735a0dd2 | attempt_497_DegreeSix_ArithmeticFieldObstruction |
| GeneralLabeledMixing | e46d7a1a89b7cd142debd48728ca76b9e0090a071a7fe032c2765ac005ae199a | general_mixing_attempt_008_DegreeSix_GeneralLabeledMixing |
| GeneralLabeledBlockBalancing | 1b11d1c3bc1108c2dd8adf04771db16d4e7795cba92bc0d5ef3b5d36e8bdca0b | general_block_attempt_1791872311103274788_GeneralLabeledBlockBalancing |
| GeneralPopulationRealization | 1fbcafe9c41f87fecd9dd1f7984bb6e2011e1064c5eebc27dc90c316c0bf35af | general_realization_attempt_1791872579701477762_GeneralPopulationRealization |
| GeneralLabeledCentering | 8a62f5f630830a2b77726b70a1d35e89a1e4b1d26d064d00e153b472233bdd86 | general_centering_attempt_003_DegreeSix_GeneralLabeledCentering |
| ArithmeticLimitConsequences | acc02d936d16175e0eaba7dc9fde350f26d3b893331b4292e58b2a00b894790c | attempt_501_DegreeSix_ArithmeticLimitConsequences |

L'audit d'axiomes et l'intégration au prochain rejeu restent à vérifier au moment de l'acceptation.
Les empreintes du manuscrit/PDF et du certificat025 ne sont pas modifiées par cette revue.

