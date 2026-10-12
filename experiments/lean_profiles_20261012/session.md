# Session locale — profils D6, 12 octobre 2026

Demande : poursuivre la formalisation Lean des comparaisons PB, de CP et du raccord asymptotique. Base `8fc0698116e868ddd9216058cc41259bfaba362e`, branche `codex/first-milestone`, arbre initial propre. Les instructions AGENTS, README, STATE et RESEARCH_QUESTION ont été lues. Aucun sous-agent, nouvel appel Claude, téléchargement, accès réseau, publication, push, contact ou paiement.

## Résultat et frontière

Douze modules Lean ajoutés, sans changer les dix-sept sources compilées des deux jalons précédents. Le même profil canonique du certificat de degré six possède maintenant une réalisation entière universelle pour tout `q≥97`, `q%45=7`. La graine a74cellules distinctes et masse1562; l’incrément45 a66cellules distinctes et masse720. Les cellules ont des multiplicités naturelles. Les192marges de couche des deux plans et leurs supports sont prouvés, puis les opérations de somme/dilation donnent toutes les réalisations `q=97+45k`. La tensorisation conserve intégralité, non-négativité, support et marges; il ne s’agit pas d’un fichier de degrés sans couplage réel.

PB : convexité conjointe au niveau des témoins de majoration, permutations préservant types/support, comparaisons de chaînes finies, transfert rationnel d’une unité, décroissance des carrés et identification des marques hautes équilibrées `(1,1,2)` à permutation près. La relaxation par populations est formulée pour une liste finie quelconque de catégories et de charges; marges de chaque couche, support, convexité conjointe et dilation des certificats sont prouvés. La borne universelle `F(B,δ)≥‖δ‖²/3` couvre tous les profils centrés et tous les couplages admissibles, même singuliers.

Asymptotique : normalisation exacte Γ=(45/128)²/32=2025/524288, changement de variable du polynôme de Taylor, borne sur les valeurs d’adhérence à partir de tests convergents et dominés, récupération à précision arbitraire et union des soixante résidus. B₀ est admissible et strictement positif sur toutes les cellules autorisées; `2700 B₀` a cellules5 et21. La majoration `F((1−η)B+ηB₀,δ)≤R/(1−η)` est prouvée à partir d’un certificat `F(B,δ)≤R`, sans inversion d’un couplage singulier. Le raccord scalaire donne explicitement `|q(t−1)−45/128|≤7/q`, puis sa limite, sous stationnarité S(q,t)=0 et intervalle `q≥1`, `1≤t≤1+1/q`.

`profile_realization_certificate` est non conditionnel : existence de la racine physique, faisabilité et valeur du candidat, degré six de ΓE, réalisations entières canoniques sur toute la classe à partir97 et régularisations positives. Il n’énonce pas la limite des normes spectrales.

**Le jalon reste partiel.** Aucun théorème ne relie arbitrairement tout profil CP au canonique par `ProfileMoves`. Le mélange dans une dimension fixe ne remplace pas l’argument PB par populations/clones. L’agrégation, le levage uniforme, la symétrie des modes de la relaxation, la réplication exacte et le retour des clones à seize étiquettes restent à formaliser. CP général (suffisance pour tout profil) n’est pas démontré. Le raccord des hypothèses de Taylor aux véritables suites de tenseurs, le majorant entier préalable, la stabilité, la compacité et la récupération complète demeurent analytiques. **La conclusion q³(Mq−λq)→C n’est pas encore un théorème Lean.**

## Hypothèses et quantificateurs

`EnergyBound B δ R` quantifie sur tout potentiel centré; son équivalence avec la majoration de l’énergie EReal est prouvée. Les certificats de populations quantifient sur tous les potentiels de catégories; aucune division par une population nulle n’est effectuée. Convexité et dilation utilisent des témoins de couplages et ne supposent ni atteinte d’un infimum ni échange inf/sup.

`RespectsTypes` exige la préservation de toutes les marges cibles et l’équivalence du support autorisé. `ProfileMoves` est une relation inductive de chaînes finies avec des poids dans[0,1], pas un axiome d’accessibilité globale. `compared_cluster_lower_bound` suppose explicitement : filtre non trivial, convergence de l’écart, couplage limite admissible, chaîne construite jusqu’au profil canonique, et pour chaque potentiel centré convergence des tests vers Γ(2δᵀp−Q_B(p)) et domination éventuelle par l’écart. Ces hypothèses ne sont pas présentées comme vérifiées pour la norme tensorielle du manuscrit.

Le contrat causal conserve un encodeur et un transducteur communs à toutes les préparations et politiques adaptatives, action avant observation, label initial seulement, seize états persistants, horloge externe, aucun historique ou copie du label ni graine persistante gratuite. Ce contrat et l’identification de sa valeur à la norme spectrale restent hors de cette formalisation. Les clones du raisonnement PB sont des objets mathématiques de comparaison, sans mémoire supplémentaire accordée au simulateur.

## Reproduction et traçabilité

Commandes de développement :

```bash
python3 experiments/lean_profiles_20261012/generate_integer.py
python3 experiments/lean_profiles_20261012/compile.py DegreeSix.ProfileComparison
python3 experiments/lean_profiles_20261012/compile.py DegreeSix.ProfileSymmetry
python3 experiments/lean_profiles_20261012/compile.py DegreeSix.ProfileBalancing
python3 experiments/lean_profiles_20261012/compile.py DegreeSix.PopulationComparison
python3 experiments/lean_profiles_20261012/compile.py DegreeSix.IntegerPlan
python3 experiments/lean_profiles_20261012/compile.py DegreeSix.IntegerData
python3 experiments/lean_profiles_20261012/compile.py DegreeSix.IntegerProfiles
python3 experiments/lean_profiles_20261012/compile.py DegreeSix.ProfileRegularization
python3 experiments/lean_profiles_20261012/compile.py DegreeSix.AsymptoticBridge
python3 experiments/lean_profiles_20261012/compile.py DegreeSix.ScalarAsymptotics
python3 experiments/lean_profiles_20261012/compile.py DegreeSix.ProfilesMain
python3 experiments/lean_profiles_20261012/generate_audit.py
python3 experiments/lean_profiles_20261012/compile.py DegreeSix.ProfilesAudit
python3 -B experiments/lean_profiles_20261012/verify.py
```

Chaque tentative conserve source, commande, empreintes, journal, code de sortie, durée et plafond540s. Au plus deux processus Lean concurrents pendant le développement, un pendant le rejeu final; deux threads par processus. Aucun calcul scientifique ne dépasse540s. Les corrections de développement portent sur inférence du type d’un supremum, conversions Nat/ℝ, décision d’un prédicat de support, homonymie `Equiv.Perm.sum_comp`/`Equiv.sum_comp`, normalisation rationnelle et API dépréciées. Les sorties montrant des `sorry` générés par les erreurs d’élaboration sont conservées; les sources finales n’en contiennent aucun, et l’audit final interdit `sorryAx`.

Un premier essai exploratoire de lecture a ciblé le chemin inexistant `proofs/profile_population_balancing.md`, puis a utilisé `proofs/population_balancing_global.md`. Un essai d’extraction du constructeur historique a échoué faute du nom `Counter` dans l’environnement local; l’import standard a été explicité. Aucun de ces échecs n’est une réfutation mathématique. Les traces de compilation sous le nom initial `CouplingRegularization` sont conservées; le module final se nomme `ProfileRegularization` pour préserver le générateur d’audit historique qui énumère `Coupling*.lean`.

Le constructeur historique `seed_tensor` est extrait depuis son AST et exécuté avec ses populations et `Counter` de Python standard; la liste produite est comparée à `integer_plans.json`. Le générateur Lean et tous les générateurs préexistants sont contrôlés par `--check`. Les rapports antérieurs restent gelés. Les probabilités et calculs des certificats sont entiers ou rationnels exacts, sans solveur flottant.

`baseline_sha256.json` conserve4755empreintes. Les seuls fichiers préexistants autorisés à changer sont les six documents/registre indiqués dans `verify.py`; manuscrit LaTeX, PDF, preuves analytiques, sources Lean0.1/0.2 et expériences antérieures restent inchangés. Le registre reçoit une entrée de formalisation distincte, sans modifier les262affirmations ni les audits et formalités antérieurs. Priorité historique non établie; aucun nouvel audit bibliographique annoncé.

## Suite scientifique précisément ouverte

1. Prouver les deux sens de l’agrégation/levage pour la relaxation de populations, y compris catégories absentes et énergies infinies; sa symétrie entre modes et son lien exact à la valeur étiquetée.
2. Formaliser l’itération terminante d’équilibrage des sommes hautes, la suppression des dénominateurs, l’équilibrage dans chaque bloc, l’identité de réplication et le retour à seize étiquettes. Conclure PB global sans hypothèse `ProfileMoves` pour tous les profils CP.
3. Formaliser CP général par construction des colonnes de types puis affectation des étiquettes, avec toutes les bornes et marges; conserver la réalisation canonique actuelle comme témoin indépendant.
4. Définir la norme tensorielle et le domaine entier; prouver majorant, stabilité, estimations différentielles et limites de Taylor; fournir les hypothèses analytiques actuellement visibles dans le raccord. Fermer récupération, extraction et minimisation globale.

Le prochain objectif formel prioritaire est l’étape1, puis la réplication de l’étape2. L’audit d’antériorité et la relecture indépendante du manuscrit demeurent séparés. Aucun manuscrit ou PDF nouveau n’a été généré pour ce jalon.

## Validation finale

Rejeu `validation_001/verification.json` : **PASS_LEAN_CANONICAL_CP_PB_COMPONENTS_CONDITIONAL_ASYMPTOTIC_BRIDGE**,328,350860259s. Vingt-neuf modules compilés séquentiellement sans avertissement;214déclarations auditées dont84nouvelles(82théorèmes,2constructeurs), seuls propext,Classical.choice,Quot.sound. Huit générateurs vérifiés, neuf dépendances contrôlées à leur commit, sources inchangées pendant le rejeu. Vingt-huit tentatives de développement, dont onze échecs, toutes conservées; durée maximale d’une tentative18,312s. Aucune hypothèse analytique n’est remplacée par un axiome, et les indicateurs PB global/CP général/asymptotique spectrale complète restent explicitement faux dans le rapport et le registre.

Conservation finale :4755fichiers historiques vérifiés,4749strictement identiques et six documents/registre seuls modifiés. Les262affirmations et les deux entrées formelles antérieures sont identiques; le LaTeX et le PDF gardent leurs empreintes. Le contrôle des espaces signale uniquement l’espace final historique de generate_signs.py:14 dans son snapshot immuable, identique octet pour octet à l’original; toutes les nouvelles sources passent. Voir final_integrity.json et whitespace_check.json. Les preuves et traces sont enregistrées dans un commit local, sans push.
