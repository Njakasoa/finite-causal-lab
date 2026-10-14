# Contre-revue indépendante : rigidité d'un rayon affine — 13 octobre 2026

Sources relues **sans modification** :

- `formal/degree_six/DegreeSix/ArithmeticAffineRigidity.lean`, SHA-256 `dbca99c00eac3abae5a526f39f8ec8266c078b27edb1312f11b5725f2ec75bbc` ; dernier essai `affine_rigidity_attempt_1791882845574602179_DegreeSix_ArithmeticAffineRigidity.{lean,log,json}`, code retour 0, journal vide.
- `formal/degree_six/DegreeSix/ArithmeticAffineRayStructure.lean`, SHA-256 `f1dc695a7e4e44f8ded2fda326a535916eb746edd4ba7d4efc44595efed5db53` ; dernier essai `ray_structure_attempt_1791883243474606206_DegreeSix_ArithmeticAffineRayStructure.{lean,log,json}`, code retour 0, journal vide.

## Orientation et marges

Je ne relève pas d'hypothèse cachée de canonicalisation dans
`near_affine_ray_fixed_structure`. Ses prémisses demandent explicitement
une suite `q n → ∞`, un tenseur entier `A n` de masse `16 q n + 10` pour
**chaque** `n`, l'identité de cellules `A n = q n B + C` pour **chaque** `n`,
et la proximité à la vraie norme `norm (castTensor (A n))` et au vrai
`relaxedMinimum (q n)` à partir d'un certain rang. Elles ne demandent pas
que les marges de `A n` soient déjà `q n` ou `q n+1`, ni un support central,
ni des groupes bas/haut préchoisis.

`near_integer_balanced_central_groups` donne, pour les termes assez grands,
une orientation temporaire `τ_n`, des marges `q n+τ_n` et le support
central. La chaîne inspectée va de
`near_integer_no_cross_level_smoothing` à
`near_integer_separated_groups`, puis `near_integer_central_groups` et
`near_integer_balanced_central_groups` ; dans `near_integer_separated_groups`,
les groupes sont retirés des matrices de lissage vers les **coordonnées
originales**. Ce sont des conclusions issues de la proximité, pas une
permutation imposée dans les prémisses du rayon.

La linéarité exacte des marges donne éventuellement, pour chaque sommet,
`q n·margin B + margin C ∈ {q n,q n+1}`. Le lemme
`affine_unit_window_rigid`, valable pour une suite `q` divergente sans
monotonie, force `margin B = 1` et `margin C ∈ {0,1}`. La construction
`σ r i := if margin C r i = 0 then 0 else 1` fixe alors chaque coordonnée
sans extraction de sous-suite. L'égalité `margin C r i = σ r i` détermine
`σ` **uniquement** parmi les orientations satisfaisant cette même égalité.
Par l'identité affine des cellules, la conclusion
`naturalMargin (A n) r i = q n + σ r i` vaut pour **tout** `n`, y compris
les termes petits où la proximité n'est pas requise. La masse de `A 0`
donne `∑_i σ r i = 10` pour chaque mode.

Pour les termes assez grands, l'orientation temporaire `τ_n` est égale
à `σ` par ses marges et les marges exactes précédentes. Le support central
vaut ainsi éventuellement pour le même `σ`. Le lemme `affine_zero_rigid`
le propage aux coefficients du rayon : hors du support central,
`B e = C e = 0`. La non-négativité de la pente `B e` provient séparément
de `A n e ≥ 0` et de la divergence de `q`.

## Portée et réserves

Cette revue confirme le passage du contrôle asymptotique à une orientation
fixe et à des marges `q+σ` exactes sur un rayon affine déjà représenté
sur **tous** ses termes. Elle ne prouve pas que tout ensemble semilinéaire
de minimisateurs contient un tel rayon, ni qu'une suite de minimiseurs
arbitraires partage une orientation sans relation affine exacte entre ses
termes. L'hypothèse `K ≥ 0` et la borne éventuelle
`norm(A_n)-relaxedMinimum(q_n) ≤ K/q_n³` sont essentielles et visibles.

Aucun `sorry`, `admit`, `native_decide` ou `axiom` n'apparaît dans les
deux sources. La compilation est une formalisation de ces énoncés exacts ;
elle ne remplace pas un audit d'antériorité des textes primaires ni la
preuve de l'étape semilinéaire ultérieure.
