# Densité affine rationnelle exacte et énergie IG — 14 octobre 2026

Périmètre Sol Max : les nouveaux modules `DegreeSix.GeneralRationalAffineDensity`,
`DegreeSix.GeneralTensorIGRationalDensity` et, après délégation root explicite,
`DegreeSix.GeneralTensorIGRationalEnergy`. Aucun fichier préexistant, goal partagé,
registre, STATE, manuscrit ou scope gelé n’est modifié par ce sous-agent.

## Interface et quantificateurs

L’interface est tensorielle, avec `Cell m T = Fin T → Fin m` et des cellules
réelles. Les choix hauts `high : Fin T → Fin m → Bool` sont indépendants entre
modes. La même orientation reste fixée dans chaque suite. Il n’y a aucune
nouvelle interface causale, ordre action/observation ni mémoire ajoutée.

La faisabilité utilisée est EXACTEMENT `ghIGLimitFeasible m T r high B` :
non-négativité de chaque cellule, masse m, toutes marges unitaires, support sur
les deux couches centrales prescrites et tous degrés de couche basse égaux à
`igLowerDegreeSlope`. Le système affine rationnel est construit dans le terminal
IG, sans le fournir en hypothèse. `IGAffineConstraint` énumère une contrainte de
masse et 2mT contraintes de marges/degrés ; `igAffineCoefficient` et
`igAffineRightHandSide` donnent explicitement les coefficients et seconds
membres dans ℚ. `ig_rational_lower_degree_slope_cast` identifie exactement la
pente rationnelle à la pente réelle préexistante. Le support prescrit est
conservé grâce à la conservation plus forte de TOUS les zéros de la cible.

Pour tout m,T,r naturels, toute orientation high et TOUT B faisable, le terminal
produit une suite rationnelle R_n telle qu’à chaque n : R_n est faisable,
R_n(e)=0 si et seulement si B(e)=0, et B(e)>0 implique R_n(e)>0. Chaque cellule
converge vers B(e). Les versions d’approximation donnent, pour chaque ε>0, une
cible rationnelle faisable du même support, avec erreur uniforme <ε, ou erreur
relative |R(e)−B(e)|≤εB(e), ou bornes (1−ε)B(e)≤R(e)≤(1+ε)B(e).

Les cibles au bord et strictement positives sur leur support sont donc traitées
directement. Ni référence positive, ni couverture du support par B0, ni
connexité, ni reste de couche strictement positif ne sont supposés. Le cas
`layerRemainder=0` et ses cellules nécessairement nulles est inclus.

Pour l’énergie seulement, les hypothèses explicites sont m>0,T>0, δ un potentiel
réel et c une pente réelle. Pour chaque majorant réel L tel que
Φ(B,δ,c)≤(L:EReal), et 0<ε<1, on obtient un C rationnel faisable, de même support,
d’erreur relative≤εB et Φ(C,δ,c)≤(L/(1−ε):EReal). Pour chaque τ>0, on obtient un C
rationnel de même fibre/support avec Φ(C,δ,c)≤(L+τ:EReal). Aucune énergie
universellement finie n’est supposée ni déduite.

Enfin, pour CHAQUE B faisable et CHAQUE δ,c, une suite C_n rationnelle faisable,
de même support exact, satisfait |C_n(e)−B(e)|≤B(e)/(n+2), converge dans l’espace
des tenseurs vers B et a son énergie convergeant en EReal vers Φ(B,δ,c), y compris
lorsque cette dernière vaut +∞. La suite C_n peut être choisie par la seule
contrainte relative ; elle ne dépend d’aucune inversion de la forme quadratique.

## Construction mathématique formalisée

1. `Basis.ofVectorSpace ℚ ℝ` CONSTRUIT une base Hamel. Pour chaque élément de la
   base, mathlib construit une suite rationnelle convergente. Chaque réel a une
   représentation de support fini (`Finsupp`). `Basis.constr` donne alors des
   applications g_n : ℝ→ₗ[ℚ]ℚ dont les valeurs, castées dans ℝ, convergent
   ponctuellement vers l’identité. Aucune continuité de g_n n’est postulée.
2. Comme g_n(1)→1, un décalage rend tous ces dénominateurs strictement positifs.
   Normaliser g_n par g_n(1) donne f_n(1)=1 exactement, puis f_n(a)=a pour tout
   a∈ℚ. La ℚ-linéarité conserve exactement chaque équation affine rationnelle.
   Le résultat générique permet une famille d’équations de type κ arbitraire,
   avec un nombre fini de coordonnées ι. Il n’assume aucune base rationnelle du
   noyau réel ; la construction des applications donne directement les solutions.
3. f_n(0)=0 conserve tous les zéros. La convergence et la finitude des cellules
   permettent un second décalage donnant la positivité simultanée de chaque
   cellule strictement positive de B. La suite reste donc non négative à chaque
   indice. Ceci donne la densité exacte, sans relaxation des contraintes.
4. Le terminal IG construit son système rationnel, le lit depuis B faisable,
   applique le théorème générique et reconstruit toutes les contraintes IG.
5. L’erreur relative implique Q_C≥(1−ε)Q_B par
   `amplitude_graph_mono_scaled` de G038. Le majorant énergétique est transféré
   par `ig_energy_quadratic_domination_bound`, avec 1−ε>0. Pour L+τ, L≥0 est
   d’abord dérivé du test nul ; choisir ε=τ/[2(L+τ)] suffit.
6. `ig_energy_tendsto_of_cell_domination` combine convergence tensorielle,
   semi-continuité inférieure de Φ et majoration homothétique asymptotiquement
   unitaire. La décomposition EReal distingue valeur réelle et +∞ ; −∞ est
   exclu par la non-négativité de Φ. Pour C_n, le choix ε_n=1/(n+2) donne la
   convergence tensorielle par encadrement des erreurs, puis celle des énergies.

Cette construction classique est non calculable (choix d’une base Hamel et de
suites), pas un algorithme d’élimination rationnelle ni une recherche sur grille.
Il s’agit de preuves Lean compilées ; aucun résultat numérique n’est importé.

## Déclarations principales

- `DegreeSix.RationalAffine.exists_linear_approximation_sequence`
- `DegreeSix.RationalAffine.exists_retraction_sequence`
- `DegreeSix.RationalAffine.linear_retraction_ratCast`
- `DegreeSix.RationalAffine.linear_retraction_preserves_equation`
- `DegreeSix.RationalAffine.nonnegative_affine_fiber_sequence`
- `DegreeSix.RationalAffine.nonnegative_affine_fiber_approx`
- `DegreeSix.GeneralTensor.gh_ig_rational_density_sequence`
- `DegreeSix.GeneralTensor.gh_ig_rational_density_approx`
- `DegreeSix.GeneralTensor.gh_ig_rational_density_relative_approx`
- `DegreeSix.GeneralTensor.gh_ig_rational_density_multiplicative_approx`
- `DegreeSix.GeneralTensor.gh_ig_rational_energy_bound`
- `DegreeSix.GeneralTensor.gh_ig_rational_energy_additive_approx`
- `DegreeSix.GeneralTensor.ig_energy_tendsto_of_cell_domination`
- `DegreeSix.GeneralTensor.gh_ig_rational_energy_density_sequence`

## Validation et conservation

Chaque essai, échec inclus, est archivé par `compile.py` sous un triplet source
`.lean`, journal `.log` et rapport `.json`, avec empreintes SHA256, code retour,
commande, durée, plafond540s, 2threads et vérification de source inchangée pendant
compilation. Aucun essai expiré. Le verrou partagé est utilisé avant chaque
compilation :

```text
flock -w 45 /tmp/finite_causal_lab_lean.lock python3 -B experiments/lean_general_rational_density_20261014/compile.py DegreeSix.GeneralRationalAffineDensity --tag density
flock -w 45 /tmp/finite_causal_lab_lean.lock python3 -B experiments/lean_general_rational_density_20261014/compile.py DegreeSix.GeneralTensorIGRationalDensity --tag density
flock -w 45 /tmp/finite_causal_lab_lean.lock python3 -B experiments/lean_general_rational_density_20261014/compile.py DegreeSix.GeneralTensorIGRationalEnergy --tag density
```

L’audit `#print axioms` archivé de 13 déclarations principales ne donne que
`propext`, `Classical.choice` et `Quot.sound`. Aucun axiome mathématique nouveau,
sorry, admit ou native_decide. Les commandes d’audit ont été retirées avant les
compilations finales, qui doivent correspondre aux sources inchangées et à des
journaux vides. Les identifiants et empreintes finales sont consignés ci-dessous.

## Limites conservées

G038 est préservé. Ce lot apporte la densité rationnelle de TOUTES les cibles IG
avec support exact, puis la densité énergétique étendue ; il n’apporte pas à lui
seul la récupération entière de chaque cible réelle, la borne de limsup sur la
vraie norme, l’égalité générale de limite FCL-075, ni le pont causal FCL-073.
Les obligations historiques PB/D6 et les correspondances opérationnelles restent
dans leur état antérieur sauf futurs raccords formels explicitement validés par
root. Aucun critère complet du noyau, pseudo-inverse ou positivité des classes
obstructives n’est affirmé ici. Aucune nouveauté historique n’est établie : aucun
audit primaire extérieur nouveau. Aucun appel réseau, Claude, push, publication,
contact ou commit. Le sous-agent n’a pas modifié le goal partagé.

## Sources finales et essais validés

- `GeneralRationalAffineDensity` : source SHA256 `90be68ba99e3f643158a118c6a12a2a9ca6b1ba2837a740dc405c38a8595e668`, rapport final `density_attempt_1791926847291768731_DegreeSix_GeneralRationalAffineDensity.json`, code0, journal vide, 3.118s ; 6 essais conservés, dont 2 échecs.
- `GeneralTensorIGRationalDensity` : source SHA256 `014d653b9e6ce1eac25c34a5684a01cc9ee8f23c5a301b27263cf40501d477b5`, rapport final `density_attempt_1791926855570797891_DegreeSix_GeneralTensorIGRationalDensity.json`, code0, journal vide, 4.320s ; 5 essais conservés, dont 1 échecs.
- `GeneralTensorIGRationalEnergy` : source SHA256 `e73ffdd90837e6d57f482baced6753e97039227085c41b819ea33b5c01a39ef4`, rapport final `density_attempt_1791926943936126712_DegreeSix_GeneralTensorIGRationalEnergy.json`, code0, journal vide, 3.219s ; 4 essais conservés, dont 0 échecs.

Toutes les empreintes finales correspondent aux derniers snapshots rc0. Les
trois échecs Lean portent sur des noms/coercitions et sont conservés. Un premier
script statique de synthèse a échoué lors de json.dumps sur un PosixPath après
les assertions réussies ; sa correction convertit les chemins en chaînes et
réussit. Aucune preuve ni source Lean n’a été modifiée pour cette correction.
Le présent contrôle des sources finales est statique ; les trois compilations
finales sont réellement exécutées et archivent chacune leur preuve.
