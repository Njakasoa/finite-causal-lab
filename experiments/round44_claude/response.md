# Mission 44 — support doux p10, ordre 0<λ<ν<1 (A<B), motif dur 1000/P10

Aucun outil n'a été utilisé et rien n'a été exécuté. Tous les calculs sont manuels. Chaque calcul porte une étiquette de statut.

## 0. Bilan

| # | Résultat | Statut |
|---|---|---|
| R1 | Formules fermées de K(λ) et d(λ) pour p10, cas bas et haut | Démontré (contrôles symboliques en λ = 0, 1, ∞, plus évaluations directes) |
| R2 | η n'entre dans M que par σ = θ+η. Les rangées u et w se normalisent en fenêtres sans αS ni ρS | Démontré |
| R3 | Principe de minimalité globale : D(λ) ≥ 0 pour tout λ réel, contrôle des zéros de D, λ* maximiseur global de R = N/D, C′(λ*) ≤ 0, unicité monotone en θ | Démontré **sous l'hypothèse (H)** |
| R4 | Exclusion de la branche pour (l,r,a,b,s) = (3,3,1,2,−1) : C > 0 sur [0,1] | Vérification exacte manuelle, inconditionnelle, **à recontrôler par machine** |
| R5 | G(1) = 0 dans deux exemples avec l = r, mais G(1) > 0 pour (4,3,1,2,−1) | Observation manuelle, non générale |

Il n'y a pas d'exclusion universelle. Aucune nouveauté historique n'est revendiquée. R3 est une conséquence standard de la convexité : stationnarité plus PSD impliquent un minimum global, comme dans les problèmes de région de confiance. Je n'ai audité aucun texte primaire.

## 1. Conventions utilisées

- Catégories 0 à 7, valeurs (0, x, y, y+z, 0, u, 0, w). Pour un triplet de valeurs (a₁,a₂,a₃), on pose S = Σ_paires (aᵢ−aⱼ)². On a vᵀB_w v = S_w et ½∂S/∂aᵢ = 3aᵢ − Σa.
- Sur la branche : v = P_λ(X,U) = (X, p, λX, U, X), avec p = X−λU et q := y+z = (1+λ)X−λU = p+λX.
- β := α+ρS. M₀ := M(0,0), où v₁ est pris à θ = 0. F₀(v) := ½vᵀM₀v − b5·v.
- R(λ) := dᵀK⁻¹d = N/D, défini quand D > 0.
- Σ := {x = w, h = 0}, où h = xy − x² + zu.

## 2. R1 — K et d explicites (démontré)

### Énergie dure

Les quatre lignes dures contribuent toujours 2X² au total, parce que leurs masses somment à 1 et que S = 2X² pour chacune. Avec A₁ = 2−2ρ−2αS :

E_h = (6+8ρλ+4ρλ²)X² − 4[λ(1+ρ)+2ρλ²+αS(1+λ)]XU + [4λ²+4αS(1+λ)]U²

### Énergie douce, cas bas

On utilise que le coefficient total de q² vaut 4 + L10 + 2L20 = 2+4ρ :

E_s^bas = (2+4ρ)q² + 4β(X²−qX) + L10(λ²X²+p²) + 2αS(p−U)²

Développée :

E_s^bas = (6+4λ+6λ²+8ρλ−4βλ−2αSλ²)X² + (−12λ−4λ²−8ρλ²+4βλ−4αS)XU + (6λ²+2αS(1+2λ))U²

### Énergie douce, cas haut

Le cas haut s'obtient par une correction compacte, établie par deux dérivations indépendantes :

E_s^haut = E_s^bas + 4(1−β)·[(1−λ+λ²)X² − λ²XU]

Les deux formules coïncident en β = 1.

### Assemblage

Termes de rang un : V0 = v_X·X − v_U·U et W0 = w_X·X − w_U·U, avec

- v_X = l+a−b−s+bλ, v_U = a−s+lλ
- w_X = 2−2α+ρS+2ρλ, w_U = αS+2λ

On obtient :

- K = t1·E_h + t2·E_s − (2/(l+r))·(V0)² − (2(l+r)/9)·(W0)², lu comme forme quadratique en (X,U).
- d0 = 2a(1−f) − 2s/3 + 2bλ(1−g) + (b+s)(1−g)
- d1 = (2s/3)λ + (a−s)(1−f)

Les entrées de K sont donc quadratiques en λ. D est de degré ≤ 4, N de degré ≤ 4, et C = N′D − ND′ de degré ≤ 6, car les termes en λ⁷ s'annulent.

### Contrôles effectués

- E_h et E_s^bas ont été vérifiés symboliquement en λ = 0, en λ → ∞ (coefficients de tête) et en λ = 1. En λ = 1, on les a comparés à un calcul indépendant par gradients de catégories. Ces trois contrôles fixent les quadratiques.
- Sur l'exemple (3,3,1,2,−1), on a fait des évaluations directes triplet par triplet en λ = 0, 1, 2, pour les trois entrées de K.

## 3. R2 — Structure des cinq rangées (démontré)

### (a) η n'agit que par σ

Les lignes 10 et 20 ont la même énergie : S = 2x² dans les deux cas. On en déduit :

M(θ,η) = M₀ + t1·θ·B_θ + t1·σ·B_η, avec σ = θ+η, vᵀB_θv = −2h(v) et vᵀB_ηv = 2x(w−x).

η n'apparaît donc que dans les contraintes de masse, à travers η = σ−θ ∈ [0, 1−ρS].

### (b) Équivalence des cinq équations

On note R̃ = M₀v − b5. Les cinq équations sont :

- x : R̃_x + t1θ(X+λU) − t1σX = 0
- y : R̃_y = t1θX
- z : R̃_z = t1θU
- u : R̃_u = t1θλX
- w : R̃_w = −t1σX

Elles équivalent à l'ensemble suivant :

- la stationnarité réduite K(X,U) = d ;
- l'enveloppe −U·R̃_y + X·R̃_z = 0, c'est-à-dire C = 0 quand D ≠ 0 ;
- les reconstructions θ = R̃_y/(t1X) et η = −(R̃_y+R̃_w)/(t1X).

Cela confirme les formules du contexte en normalisation physique.

### (c) Fenêtre u

Elle vaut pour les deux triangles, car seule la ligne douce 01, de masse αS, touche la catégorie 5, et c001 + c011 = 2αS. Tous les termes de la rangée u sont proportionnels à αS, sauf celui en θ.

On pose π := θ/(2αS), Z1 = (2/(l+r))·V0 et Z2 = (2(l+r)/9)·W0. Alors :

2t1·λX·π = 2t1(2U−p) + 2t2(U−p) + l·Z1 + Z2 − l(1−f), et les colonnes imposent π ∈ [0,1].

### (d) Fenêtre w

On pose ω := r01/ρS ∈ [0,1]. Comme r01 + r11 = ρS, la contribution dure vaut t1·X·ρS·(1+ω).

- Cas bas : t1X(1+ω) = r(1−g) − 2t2(2X−q) − r·Z1 + Z2.
- Cas haut : t1XρS(1+ω) + t2[(2−2α)(2X−q) + (2β−2)λU] + ρS(r·Z1 − Z2) = rρS(1−g).

On a ensuite σ = ρS(ω−1) + 3μ1 − 3, et l'on doit avoir σ − θ ∈ [0, 1−ρS].

Ces fenêtres sont exactes et de degré 1 en (X,U). Après substitution (X,U) = (NX,NU)/D, elles deviennent des inégalités polynomiales de degré ≤ 5 en λ. Elles ne remplacent pas J. Elles en sont la forme rangée par rangée, rangée w comprise.

## 4. R3 — Principe de minimalité globale (démontré sous (H))

### Hypothèse (H)

Au candidat, M(θ*, η*) ⪰ 0. Le contexte l'affirme (« la PSD de M vient d'un vrai couplage »). Je ne l'ai pas redémontrée. Elle tient aussi si la PSD est une condition nécessaire du second ordre d'un optimum.

### Théorème A

Soit v* sur la branche, avec des masses admissibles et M*v* = b5, où M* = M(θ*,η*) ⪰ 0.

**Preuve du point de départ.** Pour tout v, on a ½(v−v*)ᵀM*(v−v*) ≥ 0. En développant, ½vᵀM*v − b5·v ≥ ½v*ᵀM*v* − b5·v*. Sur Σ, les formes −2h et 2x(w−x) s'annulent, donc vᵀM*v = vᵀM₀v. Ainsi **v* minimise F₀ sur tout Σ**, sans contrainte de signe ni d'ordre. Les conséquences suivent.

1. **D(λ) ≥ 0 pour tout λ réel**, et K(λ) ⪰ 0. En effet, K(λ) = P_λᵀM*P_λ pour tout λ, puisque K ne dépend pas de θ ni de η. Cela justifie D ≥ 0 sans transférer l'acquis 43.
2. **Zéros de D.** Si D(λ₀) = 0, alors NX(λ₀) = NU(λ₀) = 0. Sinon F₀ serait non borné inférieurement sur le plan P_λ₀ : pour K PSD de rang 1, d ∈ Im K équivaut à (adj K)·d = 0. Le cas D = 0 n'est donc pas perdu, il est contraint.
3. **Maximisation globale.** On a F₀ = −R/2 au minimum de chaque plan. Donc R(λ*) ≥ R(λ) pour tout λ où D(λ) > 0, y compris hors de (0,1). De plus C′(λ*) = D²·R″(λ*) ≤ 0 : une racine de C où C passe de − à + est exclue.
4. **Unicité en θ.** On restreint à x = w, on pose ξ(θ) = Ψ_θ⁻¹b′ et I = {θ : Ψ_θ ≻ 0}, qui est un intervalle ouvert. On a d/dθ h(ξ(θ)) = 4t1·(Hξ)ᵀΨ_θ⁻¹(Hξ) > 0 pour ξ ≠ 0, car H est inversible (det H = 1/16). Il y a donc au plus une racine de h(ξ(θ)) dans I. Si Ψ_θ* ≻ 0, le candidat est l'unique minimiseur global de F₀ sur Σ. Le test « signe de h(ξ) aux bornes de J ∩ I » est alors complet, et pas seulement un filtre. Le cas Ψ_θ* singulier, au bord de I, reste à part.

### Procédure de décision par paramètres (sous (H))

1. Isoler, par intervalles rationnels, le maximiseur global de R sur ℝ.
2. Traiter séparément les faces X = 0 de Σ.
3. Si ce maximiseur n'est pas dans (0,1), la branche est exclue. On peut certifier par un rationnel c et un polynôme cD − N > 0 sur [0,1], en base de Bernstein, avec R(λ₀) > c.
4. Sinon, vérifier π, ω, η et J en ce seul λ*.

Aucune rationalité du λ* n'est supposée.

### Remarque sur la portée de (H)

Si (H) vaut pour tout couplage admissible, le point 1 est automatique : c'est un contrôle de cohérence, pas un filtre. Les points 3 et 4 restent de vrais filtres.

## 5. R4 — Exemple exact (3,3,1,2,−1), triangle bas

### Paramètres

- α = 1/3, ρ = 2/3, αS = 2/3, ρS = 1/3, f = 4/9, g = 5/9.
- t1 = t2 = 1, J = [2/3, 4/3].
- Lignes douces : (0, 1/3, 2/3).
- Populations (2,1,1,2) et (1,2,2,1).

L'admissibilité des paramètres est vérifiée. Attention : A₁ = −2/3 < 0. Les masses à θ = 0 ne sont donc pas un couplage, ce qui illustre l'avertissement du contexte.

### Matrices réduites

Avec 27K = K′ et 9d = d′ :

- K′00 = 143 + 56λ + 98λ²
- K′01 = 22 + 17λ − 48λ²
- K′11 = 56 − 60λ + 45λ²
- d′ = (20+16λ, 10−6λ)
- D′ = 6δ, avec δ = 351λ⁴ − 288λ³ + 1731λ² − 1032λ + 1254
- N′ = 36n, avec n = 162λ⁴ + 300λ³ + 673λ² − 230λ + 775
- R = 2n/δ

δ > 0 pour tout λ, grâce à la décomposition 1731 = 1000 + 731 et à deux discriminants négatifs. K′00 > 0 également. Donc D ≠ 0 partout, et C = 0 est une condition nécessaire.

### Exclusion

On calcule C ∝ n′δ − nδ′ = 18·w, avec

w = 28410 − 55287λ + 83433λ² − 57066λ³ + 25209λ⁴ + 4911λ⁵ − 8442λ⁶.

Ses coefficients de Bernstein de degré 6 sur [0,1] sont :

28410, 38391/2, 77716/5, 72999/5, 75963/5, 18648, 21168.

Ils sont tous strictement positifs. Donc C > 0 sur [0,1], et aucune stationnarité complète n'existe avec λ ∈ (0,1) pour ce M. **La branche A<B est exclue pour ce jeu de paramètres, sans recourir à (H).**

### Contre-vérification énergétique (illustration de A)

- P := 17δ − 20n = 2727λ⁴ − 10896λ³ + 15967λ² − 12944λ + 5818.
- Ses coefficients de Bernstein sont 5818, 2582, 12043/6, 2739/2, 672. Tous sont positifs, donc R < 17/10 sur [0,1].
- P(3/2) = −10253/16, donc R(3/2) > 17/10.
- Valeurs manuelles : R(0) ≈ 1,236, R(1) = 5/3, R(1,5) ≈ 1,7146, R(2) ≈ 1,697, R(∞) ≈ 0,923.
- Le maximiseur global est près de λ ≈ 1,5, avec ν ≈ 1,03. On a alors z > X : il est hors de toute région x = w > max(z,u).

### Points de contrôle pour la machine

- λ = 1 : K′ = (297, −9, 41), d′ = (36, 4), NX′ = NU′ = 1512, w(1) = 21168.
- λ = 1/2 : D′ = 6940,125 et N′ = 31531,5.

## 6. R5 — Observations non démontrées

- **G(1) n'est pas identiquement nul.** En λ = 1, G(1) = 0 pour (3,3,1,2,−1) et pour (4,4,1,3,−1), avec K(1)(1,1)ᵀ = (8/3)·d(1) dans les deux cas. Mais (4,3,1,2,−1), qui est bas, donne G(1) = 264/243 > 0. Une forme du type G(1) ∝ (r−l)·(…) ≥ 0 est une piste, pas un résultat.
- **C(1) > 0 dans l'exemple.** Le mécanisme de l'acquis 43 (racine unique au-dessus de 1/2 quand C(1) < 0) ne se transpose donc pas tel quel. Je ne l'ai pas utilisé.

## 7. Limites

- Aucune exclusion universelle sur (l,r,a,b,s). R4 ne concerne qu'un seul point de paramètres, et R3 dépend de (H).
- Les calculs de R1 et R2 sont symboliques à la main, contrôlés en plusieurs points. Les nombres de R4 et R5 sont manuels. **Tout est à recontrôler en arithmétique rationnelle exacte.**
- Les faces X = 0 de Σ et le cas Ψ_θ* singulier ne sont pas traités en général. Ils sont seulement contrôlés PSD dans l'exemple.
- Les conclusions valent pour ce M (p10, ordre A<B). Elles ne s'étendent à une autre branche que si elle partage exactement le même M. Elles ne disent rien du p10 de l'ordre inverse.

## 8. Contributions utiles aux autres agents

1. **À root :** confirmer (H) sur l'exemple, par exemple via une décomposition LDLᵀ exacte de M(θ,η) pour un (θ,η) admissible. Ensuite, appliquer le test Bernstein « C > 0 sur [0,1] » sur la grille entière avec les formules R1. C'est un test de degré 6, rapide.
2. **Aux certificats de faible degré :** quand C a des racines dans (0,1), filtrer par C′(λ*) ≤ 0 et par la comparaison globale R(λ*) ≥ R(λ₀), avec λ₀ ∈ {0, 1, rationnels > 1}. Ce sont des certificats polynomiaux de degré ≤ 4.
3. **Piste pour une exclusion par famille :** montrer en général que R(λ₀) > sup sur [0,1] de R pour un λ₀ > 1 explicite. Une autre voie est de prouver que G(1) ≥ 0 et d'en déduire un signe de C. L'exemple suggère que le maximum global de R est structurellement au-delà de λ = 1.
