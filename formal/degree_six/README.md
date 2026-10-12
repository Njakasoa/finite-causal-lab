# Certificat D6 dans Lean : algèbre et couplage

Version locale **0.3**, 12 octobre 2026. Les versions de Lean, Mathlib et des neuf dépendances restent celles du jalon0.2. Les dix-sept sources Lean préexistantes sont intactes. Douze modules s’ajoutent à la chaîne.

## Portée du jalon profils

[profile_realization_certificate](DegreeSix/ProfilesMain.lean) donne une racine réelle θ du certificat, le couplage D6 admissible de valeur E, le degré six de C=ΓE, la réalisation entière du **même profil de charges** pour tout q≥97, q%45=7, et des couplages régularisés strictement positifs dont l’énergie est majorée par E/(1−η). Ce théorème d’existence n’a aucune hypothèse analytique importée.

**Ce jalon ne termine ni PB global ni l’asymptotique des normes spectrales.** La réalisation CP prouvée est celle du profil canonique, pas la caractérisation de tous les profils. La relation `ProfileMoves` décrit seulement des chaînes finies de mélanges de profils avec leurs permutations autorisées. Aucun théorème ne prétend que tout profil CP appartient à cette relation vers le profil canonique; le passage par populations et clones demeure indispensable dans la preuve analytique.

| Module ajouté | Conclusion compilée |
|---|---|
| `ProfileComparison` | Convexité conjointe par témoins de majoration universels; faisabilité des mélanges; F(B,δ)≥‖δ‖²/3 pour tout δ centré et tout B admissible, même singulier |
| `ProfileSymmetry` | Réindexation des sommes, marges, centrage et énergie; témoins admissibles pour les mélanges avec permutations respectant types et support |
| `ProfileBalancing` | Comparaison de toute chaîne finie construite; poids rationnel transférant une unité; décroissance stricte des carrés; identification universelle des marques hautes équilibrées de total4 |
| `PopulationComparison` | Charges de catégories arbitraires fixées, populations réelles, marges de chaque couche; convexité conjointe et dilation des certificats de majoration |
| `IntegerPlan` | Plans finis de cellules à multiplicités naturelles; tensorisation non négative et entière, marges exactes et support |
| `IntegerData` | Graine q97 de74cellules distinctes et incrément45 de66cellules; 192marges et supports contrôlés par le noyau |
| `IntegerProfiles` | Réalisation canonique à q=97+45k pour tout k naturel, puis pour tout q≥97 de la classe7mod45 |
| `ProfileRegularization` | B₀ admissible et strictement positif sur toutes les cellules autorisées; 2700B₀ a cellules5/21; majoration variationnelle de la régularisation sans inverse |
| `AsymptoticBridge` | Γ=c²/32, rescaling exact du polynôme de Taylor, bornes conditionnelles des valeurs d’adhérence, récupération conditionnelle et union finie des60résidus |
| `ScalarAsymptotics` | Identité exacte de stationnarité; borne |q(t−1)−45/128|≤7/q et limite scalaire sous les hypothèses explicites de stationnarité et d’intervalle |
| `ProfilesMain`, `ProfilesAudit` | Certificat non conditionnel reliant D6, CP canonique et régularisation; audit des82nouveaux théorèmes et des2constructeurs de comparaison |

`EnergyBound B δ R` signifie **pour tout potentiel centré p**, objective(B,δ,p)≤R. Sa correspondance avec energy(B,δ)≤R est prouvée dans EReal. Les témoins de convexité ne supposent donc ni atteinte d’un infimum, ni échange inf/sup, ni finitude des énergies de tous les concurrents. Les catégories absentes ne sont pas divisées dans `PopulationComparison`; l’équivalence avec le problème étiqueté n’est pas encore démontrée.

`RealizesProfile q δ A` impose support central, degrés naturels de couche1 égaux à d*(q)+δ, et degrés totaux q/q+1 à chaque étiquette. `planTensor_margin`, `planTensor_integral` et `canonical_integer_tensor` relient la liste au véritable tableau étiqueté. Le seuil97 suffit; sa minimalité n’est pas revendiquée. La graine et l’incrément sont retranscrits depuis le constructeur historique, avec comparaison d’empreinte et génération déterministe.

Le raccord scalaire suppose q≥1, 1≤t≤1+1/q et S(q,t)=0. Ces hypothèses donnent une borne quantitative, puis q(t−1)→45/128 lorsque q→∞. L’existence et la caractérisation du maximiseur scalaire du manuscrit restent à raccorder. `compared_cluster_lower_bound` suppose un filtre non trivial, un couplage limite admissible, une chaîne de comparaison construite, et pour chaque potentiel centré la convergence et la domination des tests. `recovery_squeeze` suppose des majorants réalisants à précision arbitraire. Ces hypothèses sont affichées dans les signatures; elles ne sont pas déclarées prouvées pour les suites de tenseurs du manuscrit.

Le contrat causal reste inchangé : un encodeur et un transducteur communs à toutes les préparations et politiques, action avant observation, label initial seulement, seize états persistants, horloge externe, aucun label ou historique recopié ni graine persistante gratuite. Ce contrat et l’égalité avec la valeur spectrale ne sont pas encore encodés. Les plans et populations sont des outils mathématiques, sans ajout de mémoire au simulateur.

## Reproduction du jalon0.3

Depuis la racine, dans WSL, avec le compilateur et les dépendances déjà installés :

```bash
python3 -B experiments/lean_profiles_20261012/verify.py
```

Le [rejeu0.3](../../experiments/lean_profiles_20261012/validation_001/verification.json) passe en **328,351s** :29modules et214déclarations, dont84nouvelles, sans avertissement ni axiome ajouté.

Le script recompile séquentiellement29modules, contrôle les générateurs historiques et nouveaux, les versions figées, les empreintes et les axiomes de214déclarations. Chaque commande est plafonnée à540secondes. Les snapshots et sorties sont séparés dans une nouvelle validation; les rapports précédents restent intacts. Les essais de développement et leurs échecs sont conservés. Aucun téléchargement, accès réseau, push ou publication.

Prochaine chaîne à fermer : agrégation/levage et réplication exacte dans PB, terminaison et retour des clones, puis CP général; définition de la norme tensorielle, majorant entier préalable, stabilité, calcul hessien/Taylor, récupération et extraction compacte. La limite q³(Mq−λq)→C demeure une preuve analytique du manuscrit, pas encore une conclusion Lean.

## Jalon antérieur0.2 : couplage à profil fixé

Version locale **0.2**, 12 octobre 2026, sous WSL2. Lean **4.34.1**, Mathlib
`d13f23b723b8a846827a245b89c10fc7d3f11612`; neuf dépendances figées.
Les sources du certificat algébrique 0.1 et ses rapports sont conservés sans modification.

## Résultat formel actuel

[physical_optimal_certificate](DegreeSix/CouplingMain.lean) prouve l’existence
d’un réel θ dans l’intervalle ouvert

\[
2651617505/10^{11}<\theta<2651617507/10^{11}
\]

qui annule `thetaPoly`, avec un couplage étiqueté explicite B*, un potentiel
physique centré p, et les conclusions suivantes :

- B* satisfait toutes les contraintes de faisabilité définies ci-dessous.
- Le potentiel vérifie exactement `laplace B* p = charge`.
- La valeur variationnelle de B* est l’énergie finie `pencilEnergy θ = bᵀP(θ)⁻¹b`.
- Pour **tout** couplage étiqueté admissible B, cette valeur est au plus celle de B.
- L’énergie minimale et son multiple C=2025E/524288 ont chacun un polynôme minimal sur ℚ de degré exactement six.

`fixed_profile_minimum` exprime aussi cette conclusion comme un **minimum
atteint** (`IsLeast`) de l’ensemble des valeurs étendues. L’existence et
l’unicité de la racine isolée proviennent de `physical_root_exists_unique`.
Il ne s’agit donc pas d’un énoncé rendu vrai par une hypothèse de racine impossible.

## Hypothèses et domaine des concurrents

La formalisation de l’optimalité fixe **le profil de charges D6**. Les trois
modes ont chacun seize étiquettes, représentées par `Fin 16`. Les catégories
0,1 sont basses, les catégories 2,3 hautes; 1,3 sont marquées.

| Mode | Bas non marqués | Bas marqués | Hauts non marqués | Hauts marqués |
|---|---:|---:|---:|---:|
| A₀ | 3 | 3 | 9 | 1 |
| A₁ | 3 | 3 | 9 | 1 |
| S | 4 | 2 | 8 | 2 |

Chaque étiquette de ces quatre catégories porte respectivement la charge
`(-4/9, 5/9, -2/15, 13/15)`. Les sommes de charges et celles du potentiel
sont prouvées nulles dans chaque mode.

`Feasible B` contient exactement les conditions suivantes :

1. B est un tableau réel non négatif sur `Fin 2 × Fin 16 × Fin 16 × Fin 16`.
2. L’indice de couche 0 impose exactement un indice haut dans la cellule;
   l’indice 1 en impose exactement deux. Toutes les autres entrées sont nulles.
3. Pour **chaque** couche, mode et étiquette, la marge de couche 0 vaut 2/9
   sur les bas et 1/15 sur les hauts; la marge de couche 1 est son complément à 1.

Les deux couches sont disjointes. Cette représentation décrit un tableau sur
les deux couches centrales de `[16]³`; elle n’impose aucune égalité entre
étiquettes ou entre modes à un concurrent. Elle comprend les tableaux à
coordonnées réelles quelconques, les zéros de support et les faces singulières.
Aucune hypothèse de symétrie, de connexité ou d’inversibilité n’est ajoutée à B.
Les 96 contraintes de marge sont des énoncés universels compilés, au moyen
d’un lemme de sommation sur les catégories; elles ne sont pas remplacées par
une vérification sur quelques cellules représentatives.

L’espace des potentiels est `Fin 3 → Fin 16 → ℝ`, avec somme nulle dans
chaque mode. La définition de la valeur est première :

\[
F(B,δ)=\sup_{q\in U}\left(2δ^\top q-
\sum_{\ell,i,j,k}B_{\ell ijk}[(q_{0i}-q_{1j})^2+
(q_{0i}-q_{2k})^2+(q_{1j}-q_{2k})^2]\right).
\]

Elle prend ses valeurs dans `EReal`, où un supremum non borné vaut réellement
+∞. La preuve couvre donc également les concurrents singuliers et ceux dont
l’énergie est infinie.

Le théorème `fixed_profile_optimal` n’a que deux hypothèses sur θ : appartenir
à l’intervalle ouvert et annuler `thetaPoly`. Non-annulation des dénominateurs,
ordre `0<z,u,w<x<1/2`, relation `zu=xw`, bornes `0<τ<2/5`, positivité des
quatorze masses, marges, centrage, stationnarité et inégalités duales sont
**démontrés**. Ils ne sont pas importés comme hypothèses ou résultats Python.

## Chaîne de preuve

| Source | Contenu vérifié par Lean |
|---|---|
| [Criteria](DegreeSix/Criteria.lean), [FiniteCertificates](DegreeSix/FiniteCertificates.lean) | Irréductibilité modulo 53 puis critère non monique avec primitivité et conservation du degré. |
| [Witnesses](DegreeSix/Witnesses.lean), [Algebra](DegreeSix/Algebra.lean) | Identité d’élimination de degré 24, Gauss, dénominateur non nul et degrés six de θ, E et C. |
| [RealRoot](DegreeSix/RealRoot.lean), [Pencil](DegreeSix/Pencil.lean), [Main](DegreeSix/Main.lean) | Existence et unicité réelle, déterminant, numérateurs, inverse matriciel et certificat algébrique. |
| [CouplingModel](DegreeSix/CouplingModel.lean) | Valeur étendue, forme de Dirichlet, carré complété, critère stationnaire et comparaison duale générale. |
| [CouplingData](DegreeSix/CouplingData.lean) | Populations, étiquettes, quatorze masses, normalisations, tableau du candidat et contrat `Feasible`. |
| [CouplingSigns](DegreeSix/CouplingSigns.lean) | Quinze identités polynomiales positives, ordre des amplitudes, relation critique, équation de τ et masses positives. |
| [CouplingLift](DegreeSix/CouplingLift.lean) | Levage uniforme, toutes les marges et faisabilité, centrage et valeur linéaire de l’énergie. |
| [CouplingStationarity](DegreeSix/CouplingStationarity.lean) | Combinaisons linéaires exactes du système matriciel et de l’équation de τ, puis toutes les équations étiquetées. |
| [CouplingDual](DegreeSix/CouplingDual.lean) | Prix des coûts complets, écarts non négatifs sur chaque cellule et complémentarité du candidat. |
| [CouplingMain](DegreeSix/CouplingMain.lean) | Minimum atteint contre tous les concurrents étiquetés admissibles, et degré six de sa valeur. |
| [Audit](DegreeSix/Audit.lean), [CouplingAudit](DegreeSix/CouplingAudit.lean) | Signatures explicites et dépendances transitives de 63 déclarations algébriques et 67 nouveaux théorèmes. |

Les preuves de signe utilisent des identités de Bernstein sur `[1/40,3/100]`,
qui contient l’intervalle isolant. Chaque polynôme est écrit comme une constante
rationnelle strictement positive plus une somme de produits non négatifs.
Les générateurs Python standard proposent les témoins; `ring`, `positivity`
et les autres tactiques produisent des termes vérifiés par le noyau Lean.

Le dual contient les coûts **complets** du potentiel physique, avec ses
moyennes et sa correction de type. L’identité entre forme de Dirichlet et
coûts, les contraintes de marge et la complémentarité donnent le minorant
pour tout B. La stationnarité et la non-négativité de la forme de Dirichlet
donnent l’égalité au candidat par carré complété; aucune preuve de connexité
n’est nécessaire pour cette égalité.

Les comptages 25 triplets de catégories positifs, 48 admissibles, 2 136 cellules
étiquetées positives et 2 880 admissibles sont aussi contrôlés par un calcul
fini Python exact dans le rejeu. Ces comptages explicatifs ne sont pas des
prémisses des théorèmes Lean.

## Frontière de la formalisation

L’optimalité prouvée est complète **à profil de charges fixé**. L’équilibrage
entre tous les profils (PB), la réalisation entière (CP), la réduction IG,
les estimations de stabilité/courbure et l’identification de C à la limite
`q³(Mq−λq)` restent à formaliser. Il n’est pas revendiqué ici que la comparaison
entre profils ou le résultat causal asymptotique soient déjà compilés dans Lean.
Le noyau exact du Laplacien et le comptage de ses composantes ne sont pas
formalisés dans ce jalon; ils ne sont pas nécessaires au certificat stationnaire.

Le contrat causal du manuscrit — m=16, T=3, r=10, q≡7 mod45, toutes les
préparations et politiques adaptatives, action avant observation, label accessible
seulement à l’initialisation et toutes les mémoires comptées — appartient au
raccord ultérieur. Ce projet traite actuellement son certificat algébrique
et son problème variationnel à profil fixé.

La formalisation n’établit aucune priorité historique.
L’[audit d’antériorité](../../manuscripts/degree_six/prior_art_audit.md) et ses
lacunes sont conservés. Le source LaTeX et le PDF restent inchangés.

## Reproduction locale

Depuis la racine du dépôt, avec l’installation locale déjà présente :

```bash
python3 -B experiments/lean_coupling_20261012/verify.py
```

Ce rejeu **hors ligne** compare les témoins régénérés aux sources, contrôle la
transcription historique et les versions, puis recompile les **17 modules**
séquentiellement, y compris les deux audits. Il sauvegarde les sources, journaux,
paramètres et empreintes dans `experiments/lean_coupling_20261012/validation_NNN/`.
Un seul processus Lean actif, deux fils d’exécution, plafond de **540 secondes
par commande**. Le rapport final est `verification.json`.

Le rejeu algébrique 0.1 reste disponible séparément avec
`python3 -B formal/degree_six/verify.py`; son périmètre est celui des neuf
modules historiques. Les anciens rapports ne sont pas réécrits.

Le compilateur portable est dans `.tools/`, les dépendances et objets compilés
dans `.lake/`; ces dossiers sont exclus de Git. Les versions sont figées par
[lean-toolchain](lean-toolchain) et [lake-manifest.json](lake-manifest.json).
Aucun outil ni dépendance n’a été téléchargé pendant ce nouveau jalon.

Pour reconstruire l’installation après suppression des caches, utiliser
l’[archive officielle Lean 4.34.1](https://github.com/leanprover/lean4/releases/tag/v4.34.1)
`lean-4.34.1-linux.tar.zst`, SHA256
`47bf4bbd78f70c2e9670598ab7124d92b6efb7330ff33e5fbb4030f6fd72e4e4`, extraite
dans `.tools/`. Ajouter `.tools/lean-4.34.1-linux/bin` au PATH. Récupérer
[Mathlib au commit figé](https://github.com/leanprover-community/mathlib4/tree/d13f23b723b8a846827a245b89c10fc7d3f11612)
dans `.lake/packages/mathlib`, puis exécuter `lake update` pour récupérer les
dépendances et leur cache officiel. Seule cette réinstallation demande le réseau.

## Confiance et provenance

Aucun `sorry`, `admit`, axiome ajouté, `native_decide` ou oracle Python dans les
sources finales. Les audits n’autorisent que `propext`, `Classical.choice` et
`Quot.sound`, fondements usuels de Lean/Mathlib. Les objets de Mathlib proviennent
du cache officiel de la version figée; la bibliothèque entière n’a pas été
reconstruite ici. Aucune nouvelle licence du laboratoire n’est introduite.

Les [journaux de session](../../experiments/lean_coupling_20261012/session.md)
conservent les essais, erreurs, commandes et empreintes. Le rejeu final est
distinct des tentatives de développement. Tout reste local, sans publication.
