# Contre-revue indépendante du corps des optima D6 — 13 octobre 2026

## Périmètre et pièce gelée

Relecture **sans modification des sources Lean**, du manuscrit ni du registre :
`ArithmeticFiniteEnergy.lean` (SHA-256
`cb9625e4787ce7e8d5bdf0cc8aa6bb2e080350296cb76f53a7c61b92dd42f4dc`),
`ArithmeticLinearDescent.lean` (`4ed03d07fa37241ec295405e5a6737b84278392ce75bef3358ba59a19628dd2d`),
`ArithmeticCPCharges.lean` (`353c3bea7dcc1c38d7c0a7ea3da34090a41189cbb98e4e8788bf1a28d893fccb`)
et `ArithmeticOptimalField.lean`
(`ef124ab4ce871b151af806f79ef60c6d39e421ceb7b23d45afd2dc3251aa18d2`).
Le dernier fichier est identique au snapshot
`arithmetic_optimal_attempt_1791885092529248012_DegreeSix_ArithmeticOptimalField.lean`.
Le JSON du même préfixe archive `lake env lean -j2 -T4000000`, limite de
540 secondes, code retour 0 et SHA du journal vide
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
Je n'ai pas relancé Lean ; je distingue ce contrôle d'archive d'une nouvelle
compilation indépendante. Aucun `sorry`, `admit` ni déclaration `axiom`
n'apparaît dans les quatre modules revus.

## Chaîne mathématique contrôlée

1. `Coupling.energy B δ` est bien le **vrai supremum `EReal`** de
   `objective B δ p = 2 dot δ p - quadratic B p` sur tous les potentiels
   centrés (`CouplingModel.lean`), avec 3 modes et 16 labels. Dans
   `ArithmeticOptimalField.finite_energy_has_stationary_potential`, l'hypothèse
   `energy B δ ≠ ⊤` fournit une borne réelle : le supremum est au moins zéro,
   donc n'est pas `⊥`. Le lemme `dual_eq_objective` identifie exactement la
   forme quadratique sur le sous-espace euclidien centré avec cet objectif.
   `ArithmeticFiniteEnergy.bounded_quadratic_annihilates_kernel` élimine les
   directions nulles par dilatation ; la symétrie et la dimension finie
   donnent ensuite `δ ∈ range L`. Le potentiel centré `p` vérifiant
   `laplace B p = δ` existe **même si le Laplacien est singulier**. Le lemme
   générique `finite_quadratic_compatible` est cohérent avec ce raisonnement,
   mais l'application au vrai `Coupling.energy` invoque directement sa version
   bornée après le raccord `dual_eq_objective` ; elle ne substitue pas une
   énergie artificielle à l'énergie du modèle.

2. `ArithmeticLinearDescent.linear_system_descends` traite une matrice finie
   quelconque sur `K`, même rectangulaire ou singulière. Dans
   `ArithmeticOptimalField.stationary_potential_descends`, le même procédé
   est spécialisé aux 48 coordonnées : une rétraction `K`-linéaire de
   `K ↪ ℝ` est appliquée coordonnée par coordonnée à `p`. Elle conserve
   simultanément les trois équations de centrage et `laplace B p = δ` si les
   cellules de `B` et les coordonnées de `δ` appartiennent à `K`. Le module
   spécialisé ne cite pas littéralement `linear_system_descends` ; c'est
   une seconde preuve de descente, pas une prémisse cachée d'inversibilité.
   `Coupling.stationary_energy` identifie alors le vrai supremum à
   `dot δ p`, puis `stationary_energy_mem_field` le recalcule sur un potentiel
   à coordonnées dans `K`. Il n'y a pas de facteur 2 perdu : à la
   stationnarité, la valeur de `2 dot - quadratic` est `dot δ p`.

3. `ArithmeticCPCharges.cp_seed_charge_rational` déduit chaque coordonnée
   rationnelle de `δ` d'une **vraie** `GeneralCP.IGProfileFeasible` : la marge
   du premier tenseur entier moins le degré relaxé rationnel. Le centrage
   est obtenu dans le wrapper par
   `GeneralCP.ig_profile_feasible_iff_of_large` au seuil explicite
   `q ≥ 2·16·3 = 96`, avec dix labels hauts dans chaque mode.
   `EventuallyCP 16 3 10 P s side δ`, `0 < P` et `s < P` fournissent une
   graine réelle dans cette classe résiduelle au-delà de 96 via
   `PBGeneral.exists_large_residue`. L'éventualité n'est donc pas utilisée
   de façon vacante.

4. `spatialCell B i j k = B 0 i j k + B 1 i j k` représente exactement les
   **4096** cellules spatiales. `Coupling.Feasible B` impose positivité,
   zéro hors des deux supports centraux et les 96 marges de couche. Les
   supports des couches sont disjoints pour chaque triplet ; ainsi chaque
   cellule par couche est sa cellule spatiale ou zéro. Les lemmes
   `coupling_cell_field_eq_spatial_cell_field` et
   `layer_cell_algebraic_of_spatial` établissent respectivement l'égalité
   des corps engendrés et le passage de l'algébricité des **4096** cellules
   spatiales à celle des 8192 cellules par couche. Le correctif final ferme
   ici le décalage de prémisse présent dans le premier jet.

5. Pour tout `B` faisable et toute charge rationnelle centrée satisfaisant
   l'égalité exacte
   `Coupling.energy B δ = (pencilEnergy θ : EReal)`, le théorème
   `pencil_energy_field_le_optimal_spatial_cell_field` donne
   `ℚ(pencilEnergy θ) ⊆ spatialCellField B` **sans algébricité**. Cette
   égalité `EReal` implique aussi la finitude qui active le point 1. Si
   `thetaPoly.aeval θ = 0`, l'irrationalité formalisée de cette énergie
   exclut que toutes les cellules spatiales soient rationnelles. Si les
   cellules spatiales sont algébriques, le corps est de dimension finie et
   `pencil_energy_containing_field_degree` donne
   `6 ∣ finrank ℚ (spatialCellField B)`. Le wrapper compilé
   `eventual_cp_optimal_spatial_field` réunit les trois conclusions avec
   les hypothèses CP éventuel et d'optimalité énergétique ci-dessus. Il
   quantifie sur un `B` arbitraire : aucune invariance, unicité, rang plein
   ni construction particulière de `B` n'est utilisée.

## Correspondance avec les textes analytiques et portée recommandée

Le `thm:field` du [manuscrit 0.4](../../manuscripts/degree_six/main_v0_4.tex)
(lignes 568–573) et NP53.1 dans
[nonperiodic_sharp_integer_gap.md](../../proofs/nonperiodic_sharp_integer_gap.md)
(§2, lignes 35–65) parlent du corps des **cellules spatiales** d'un
couplage optimal, incluent le cas singulier et non invariant, donnent
l'inclusion sans algébricité puis la divisibilité sous algébricité.
Sous les traductions explicites `Coupling.Feasible B`, CP éventuel de la
classe résiduelle, `thetaPoly.aeval θ = 0` et
`Coupling.energy B δ = pencilEnergy θ`, le nouveau wrapper couvre
**formellement et universellement ce noyau arithmétique**. Il améliore
le statut déclaré dans le manuscrit 0.4, dont les paragraphes de frontière
formelle antérieurs à ce lot sont désormais périmés sur ce point. La
formalisation ne prouve pas une classification de tous les profils CP
optimaux : elle s'applique à chacun pour lequel les hypothèses énoncées
sont fournies.

La dernière hypothèse d'égalité énergétique représente directement
« `δ` atteint `E*` et `B` est optimal pour `δ` ». Le module ne contient
pas de wrapper supplémentaire qui parte d'un prédicat nommé « paire
globalement optimale » pour produire cette égalité. Si l'on exige que la
signature Lean reprenne textuellement le quantificateur du manuscrit, un
tel petit wrapper d'interface reste à écrire, en s'appuyant sur
`GlobalPBMain.global_profile_minimum` et la définition précise d'optimum
de paire ; il n'affecte pas la preuve conditionnelle pour **tout** `B`.
`physical_global_pb` et `global_profile_minimum` donnent déjà, dans la
classe physique `q = 45k+7`, le minimum `pencilEnergy θ` avec un témoin.

La phrase de preuve des deux textes selon laquelle **le témoin construit
atteint le degré minimal**, avec champ des masses
`ℚ(θ)=ℚ(E*)` et récupération de `θ` par une cellule précise, n'est pas
incluse dans ce wrapper. Les modules revus établissent le degré 6 de
`ℚ(E*)` et la divisibilité pour tout optimum algébrique, mais ne
formalisent pas l'appartenance de **toutes** les cellules du candidat à
`ℚ(θ)` ni l'égalité des deux corps `ℚ(θ)` et `ℚ(E*)`. Le fait que chacun
ait séparément degré 6 ne suffit pas à identifier ces deux sous-corps de
`ℝ`. Aucun théorème de champ minimal du `candidate` n'a été trouvé dans
les sources Lean consultées. Il convient donc de déclarer close la
**nécessité universelle du corps** sous les hypothèses formelles ci-dessus,
et de conserver la réalisation du degré minimal du témoin comme obligation
formelle distincte. Ni cette revue ni la compilation ne règlent l'audit
d'antériorité de la nouveauté mathématique.
