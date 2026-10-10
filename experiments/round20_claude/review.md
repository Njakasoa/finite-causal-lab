# Marge quantitative au-dessus du minorant scalaire

Réponse sans outils. Les preuves sont analytiques. Les calculs du cas de contrôle sont exacts mais faits à la main, sans vérification machine. Aucun fichier n'a été modifié.

## 0. Cadre et hypothèses exactes

- **(H1)** T>=2, m>=2. P est le polytope de l'énoncé : B>=0 supporté sur les couches k et k+1, degrés de chaque couche fixés, donc tous les degrés valent 1. P est supposé non vide. Aucune connexité n'est exigée.
- **(H2)** δ est dans U, δ≠0, et N=||δ||².
- **(H3)** c>0.

Notations, pour B dans P :

- s_e = Σ_{v∈e} δ_v ;
- R_B = M_B δ, D_B = δᵗM_Bδ = Σ_e B_e s_e² ;
- D = min_P D_B ;
- ε_B = D_B − D >= 0 ;
- F = {B : D_B = D}, la face de variance minimale ;
- r_B = R_B − (D_B/N)δ, la partie de M_Bδ orthogonale à δ ;
- ρ_B = ||r_B||² = ||R_B||² − D_B²/N ;
- K = c²N²/(2m) et Phi_scal = K/(TN−D).

Faits utilisés, qui découlent de IG.4 et des degrés égaux à 1 :

- xᵗL_Bx = T||x||² − Σ_e B_e(Σ_{v∈e}x_v)² sur tout R^{mT}, donc 0 <= L_B <= T ;
- M_B préserve U, donc r_B est dans U ;
- par changement d'échelle x = −(cT/m)y dans IG.5, Phi(B,δ) = (c²/2m)·S(B), avec S(B) = sup_{y∈U}(2δ·y − yᵗL_By) dans [0,+∞].

Si D = TN, alors δ est dans le noyau de L_B pour tout B, et Phi ≡ +∞. On suppose donc D < TN.

## 1. Lemme A : compression 2D de Gauss–Radau

**Lemme A.** Pour tout B dans P, sans hypothèse d'image ni de connexité, posons E_B = TN − D_B − ρ_B/T. Alors :

    E_B >= (TN−D_B)²/(TN) >= 0,
    Phi(B,δ) >= K / E_B          (avec K/0 = +∞).

Il y a égalité dans la seconde inégalité si et seulement si L_B r_B = T r_B. Le cas r_B = 0 est inclus.

*Preuve.*

1. Posons λ = δᵗL_Bδ/N = T − D_B/N. Alors L_Bδ = λδ − r_B et δ·r_B = 0.
2. On teste y = α(δ + r_B/T), qui est dans U. On a 2δ·y = 2αN.
3. On a δᵗL_B r = (L_Bδ)·r = −ρ et rᵗL_B r <= Tρ, d'où :

       yᵗL_By = α²[λN − 2ρ/T + rᵗLr/T²] <= α²(λN − ρ/T) = α²E_B.

4. Par conséquent S >= sup_α(2αN − α²E_B), qui vaut N²/E_B si E_B > 0.
5. Positivité, par l'inégalité de Bhatia–Davis. Soit ν la mesure spectrale de δ pour L_B, de masse N et à support dans [0,T]. L'intégrale ∫μ(T−μ)dν est positive, donc ρ/N <= λ(T−λ), d'où E_B >= λ²N/T.
6. Si E_B = 0, alors λ = 0, donc L_Bδ = 0, et y = tδ donne S = +∞.
7. Égalité. Quand ρ > 0, le maximum sur vect(δ, r) est N²κ/(λNκ − ρ²), avec κ = rᵗLr ; c'est le complément de Schur 2×2. Cette quantité décroît strictement en κ, donc l'égalité force κ = Tρ, c'est-à-dire Lr = Tr. Réciproquement, Lr = Tr rend vect(δ, r) invariant, et L y est inversible ; alors L^†δ appartient à vect(δ, r) et la borne est exacte. ∎

Il s'agit de la borne de quadrature à deux nœuds, dont un nœud est fixé à T (type Lanczos/Gauss–Radau). L'outil est classique ; aucune nouveauté n'est revendiquée. Avec ρ = 0, on retrouve exactement Cauchy–Schwarz.

## 2. Théorème 1 : marge exacte, critère et stabilité

On a l'identité TN − D − Ψ(B) = E_B, avec

    Ψ(B) = ε_B + ρ_B/T.

Ψ est une quadratique convexe en B, car ε est linéaire et r_B est affine en B. Posons μ* = min_P Ψ.

**(a) Borne uniforme sur tout P**, faces singulières comprises. Pour tout μ dans [0, μ*] :

    min_P Phi >= K/(TN−D−μ)
              = Phi_scal + K·μ / [(TN−D)(TN−D−μ)].

**(b) Critères.** Les quatre énoncés suivants sont équivalents :

1. min_P Phi > Phi_scal ;
2. μ* > 0 ;
3. aucun B de F ne vérifie M_Bδ = (D/N)δ ;
4. il existe w dans U, de norme 1, et γ > 0 tels que ⟨w, r_B⟩ >= γ pour tout B de F.

*Preuve.*

- (2)⇒(1) découle de (a).
- (1)⇒(3), par contraposée. Si B est dans F et M_Bδ = (D/N)δ, alors δ est vecteur propre de L_B pour la valeur T − D/N > 0. On en tire L^†δ = δ/(T − D/N), d'où Phi(B) = Phi_scal. Cette condition est donc **suffisante** pour l'égalité.
- (3)⇒(2). Ψ est continue sur un compact. Si Ψ(B) = 0, alors ε = 0 et ρ = 0, donc B est dans F et vérifie l'équation propre. La condition est donc aussi **nécessaire**.
- (3)⇔(4). L'ensemble {r_B : B ∈ F} est un convexe compact, image affine d'un polytope. Par séparation stricte, ne pas contenir 0 équivaut à (4). Le meilleur γ vaut min_F ||r_B||.

Le passage (3)⇒(2) est qualitatif. Les constantes explicites viennent du §3.

**(c) Stabilité.** Si Phi(B,δ) <= (1+η)·Phi_scal, alors :

    Ψ(B) <= (TN−D)·η/(1+η),
    donc ε_B <= (TN−D)·η/(1+η) et ||P_⊥ M_Bδ||² = ρ_B <= T(TN−D)·η/(1+η).

Avec le lemme B ci-dessous, la masse sur les cellules non serrées est au plus ε_B/w_min. Réciproquement, aucun B n'atteint 1+η < (TN−D)/(TN−D−μ*).

## 3. Constantes explicites hors de la face

**Lemme B (certificat dual de variance).** Soit (y^(k), y^(k+1)) une solution duale optimale du programme linéaire min_P D_B. Posons :

- w_e = s_e² − Σ_{v∈e} y_v^(couche e) >= 0 ;
- E_+ = {e : w_e > 0} ;
- E_0 l'ensemble des autres cellules dominantes.

Alors, pour tout B dans P :

    ε_B = Σ_{e∈E_+} B_e w_e,   et   F = {B ∈ P : B = 0 sur E_+}.

*Preuve.* Σ_e B_e Σ_{v∈e} y_v = Σ_v y_v d_v(B), et ces degrés de couche sont fixés. ∎

**Lemme C (fonctionnelle forcée, contrôlée hors face).** Soit ℓ(B) = Σ_e B_e a_e. Soient des potentiels z tels que θ_e = a_e − Σ_{v∈e} z_v^(couche e) >= 0 sur E_0. Posons :

    ℓ_z = Σ_v [u_v z_v^(k) + (1−u_v) z_v^(k+1)],
    κ_−(z) = max_{e∈E_+} (−θ_e)₊ / w_e,   fini.

Alors ℓ(B) >= ℓ_z − κ_−(z)·ε_B sur tout P. Le cas symétrique donne une borne supérieure avec κ_+.

*Preuve.* ℓ(B) − ℓ_z = Σ_e B_e θ_e >= −κ_− Σ_{E_+} B_e w_e. ∎

Par dualité linéaire sur F, on peut prendre ℓ_z = min_F ℓ. Ce contrôle est du type borne d'erreur de Hoffman ; l'outil est connu.

**Corollaire 2 (témoin scalaire).** Prenons w unitaire, et ℓ = ⟨w, R_B⟩, c'est-à-dire a_e = s_e Σ_{v∈e} w_v. Posons :

    γ = ℓ_z − (D/N)⟨w,δ⟩ > 0,
    a = (κ_−(z) + ⟨w,δ⟩/N)₊.

Alors ⟨w, r_B⟩ >= γ − a·ε_B sur tout P, d'où ρ_B >= (γ − aε)₊². Par conséquent :

    μ* >= μ(γ,a) := min_{ε>=0} [ε + (γ−aε)₊²/T]
                 = γ²/T              si 2aγ <= T,
                 = γ/a − T/(4a²)     sinon,

et dans tous les cas μ(γ,a) >= min(γ²/T, γ/(2a)) > 0.

Le compromis est explicite : quitter la face coûte ε au taux 1, et ne répare la covariance qu'au taux a. La réparation partielle n'est rentable que si 2aγ > T.

**Corollaire 3 (certificat multi-directions).** Soit Π la projection orthogonale sur des vecteurs constants par classes d'une partition. On a ρ_B >= Σ_C (Σ_{v∈C} r_v)²/|C|, ce qui n'est que Cauchy–Schwarz. Le minorant Ψ_W = ε + ||Πr||²/T est convexe. En un point B₀, si la dérivée de Ψ_W est positive dans toutes les directions admissibles, alors μ* >= Ψ_W(B₀), par l'inégalité tangente. Ce certificat est fini et rationnel.

## 4. Cas de contrôle (m=5, T=3, r=2, c=9/25)

### 4.1 Lecture et classes

Lecture retenue : les indices 3 et 4 sont hauts ; les modes 2 et 3 portent le profil B ; A2 est le sommet de valeur 8/9.

Classes, en unités de 1/9 :

| Mode | Classe | Taille | Valeur de δ |
|---|---|---|---|
| A | A′ = {A0, A1} | 2 | −1 |
| A | A2 | 1 | 8 |
| A | H = {A3, A4} | 2 | −3 |
| B (deux modes réunis) | L | 6 | −1 |
| B (deux modes réunis) | B3 | 2 | −3 |
| B (deux modes réunis) | B4 | 2 | 6 |

### 4.2 Masses de types sur tout P

Les masses de types sur tout P s'obtiennent en sommant les degrés de couche. La valeur de s figure entre crochets.

**Couche 1 :**

| Type | Masse | s |
|---|---|---|
| H·L·L | 4/3 | −5/9 |
| A′·B3 | 4/9 + y | −5/9 |
| A′·B4 | 4/3 − y | 4/9 |
| A2·B3 | 8/9 − y | 4/9 |
| A2·B4 | y | 13/9 |

**Couche 2 :**

| Type | Masse | s |
|---|---|---|
| H·B3·L | p | −7/9 |
| H·B4·L | 2/3 − p | 2/9 |
| A′·B3B3 | α₁ | −7/9 |
| A′·B3B4 | α₂ | 2/9 |
| A′·B4B4 | α₃ | 11/9 |
| A2·B3B3 | 1/9 − β₂ − β₃ | 2/9 |
| A2·B3B4 | β₂ | 11/9 |
| A2·B4B4 | β₃ | 20/9 |

Contraintes : α₁ = 2/9 − α₂ − α₃ et p = α₂ + 2α₃ + β₂ + 2β₃.

En développant, on obtient l'**identité exacte** sur tout P :

    D_B = 94/81 + ε,   ε = 2y + 2α₃ + 2β₂ + 6β₃.

C'est le lemme B avec des coûts réduits valant 2, 2, 2 et 6. Les cinq masses (y, α₂, α₃, β₂, β₃) sont positives et nulles en z₀ = 0.

### 4.3 Une seule coordonnée (A2)

R_{A2} = 34/81 + y + β₂ + 2β₃, ce qui donne κ_+ = 1/2. On en déduit :

    r_{A2} = −2/45 + y + β₂ + 2β₃ − (2/5)ε <= −2/45 + ε/10.

Le corollaire 2 s'applique avec γ = 2/45 et a = 1/10. Comme 2aγ <= 3, on obtient :

- μ >= 4/6075 ;
- Phi >= 972/83615, contre 972/83625 pour le minorant scalaire.

La marge est strictement positive mais minuscule. **L'incompatibilité en A2 est la plus faible.**

### 4.4 Classes et certificat tangent

On note r^C = Σ_{v∈C} r_v. On pose D_B/N = 47/90 + 9ε/20.

| Classe | r^C (affine) | Valeur en 0 |
|---|---|---|
| A2 | −2/45 + y + β₂ + 2β₃ − 2ε/5 | −2/45 |
| A′ | 13/45 − y + α₂ + 2α₃ + ε/10 | 13/45 |
| H | −11/45 − α₂ − 2α₃ − β₂ − 2β₃ + 3ε/10 | −11/45 |
| B3 | 9/45 − y + α₂ − 2β₃ + 3ε/10 | 9/45 |
| B4 | 2/45 + y + 2α₃ + β₂ + 4β₃ − 3ε/5 | 2/45 |
| L | identique à H | −11/45 |

Les sommes s'annulent dans chaque mode, ce qui contrôle le calcul.

On pose Q = Σ (r^C)²/|C| et G = ε + Q/3. G est convexe, et Q(0) = 127/1215.

Les dérivées partielles de G en 0 valent :

| Variable | ∂G en 0 |
|---|---|
| y | 82/45 |
| α₂ | 22/81 |
| α₃ | 988/405 |
| β₂ | 848/405 |
| β₃ | 2464/405 |

Elles sont toutes strictement positives. Par l'inégalité tangente, pour tout B dans P :

    Ψ(B) >= 127/3645 + (82/45)y + (22/81)α₂ + (988/405)α₃
                     + (848/405)β₂ + (2464/405)β₃.

### 4.5 Résultat explicite

Avec μ = 127/3645 :

    min_P Phi >= 5832/498575 ≈ 0,011697.

À comparer avec :

- le minorant scalaire 324/27875 ≈ 0,011623 ;
- la valeur de contrôle 11502/978125 ≈ 0,011759.

La marge prouvée vaut **41148/555911125 ≈ 7,40·10⁻⁵**, soit environ 54 % de l'écart réel. Le ratio garanti au-dessus du minorant scalaire est 20070/19943.

### 4.6 Stabilité conditionnelle

Ce paragraphe suppose la valeur 11502/978125, non reproduite ici. Un minimiseur vérifie Ψ <= τ = 122/1917. On en déduit :

- ε <= 122/1917 ;
- ρ <= 122/639 ;
- la combinaison linéaire du §4.4 est au plus 7453/258795. En particulier, y <= 0,016 et α₂ <= 0,106.

## 5. Dégénérescences et limites

- **μ* = 0** exactement lorsque l'équation propre est soluble sur F. C'est le cas des constructions CG et BO ; aucune marge n'existe alors.
- **Coûts réduits petits.** Si w_min tend vers 0, κ tend vers +∞, et la borne élémentaire décroît comme γ/(2a). Elle peut s'effondrer alors que μ* reste positif ; il faut alors choisir un autre dual, ou le certificat tangent.
- **Ordre γ².** La marge est d'ordre γ² quand aγ est petit. C'est l'ordre perturbatif attendu, mais l'optimalité de la constante n'est pas prouvée.
- **Nœud fixé à T.** Le lemme A perd de la précision si le spectre utile est loin de T. Tout majorant uniforme Λ < T de λ_max(L_B|U), s'il est démontré, améliore la borne en remplaçant ρ/T par ρ/Λ.
- **Énoncé à profil fixé.** Le résultat vaut à δ fixé. Pour C_s, les autres profils de D_s doivent être bornés séparément.
- **Limites singulières.** Elles sont couvertes : Phi peut valoir +∞, et B peut être déconnecté. Le lien avec l'écart entier à q fini reste celui de IG.8.

## 6. Statut

- **Preuves analytiques :** lemmes A, B, C, théorème 1, corollaires 2 et 3.
- **Outils classiques :** Cauchy–Schwarz, Bhatia–Davis, quadrature de Gauss–Radau, dualité linéaire, bornes de Hoffman. Aucune référence n'a été vérifiée dans cette session.
- **Cas de contrôle :** vérification exacte à la main, à certifier par un vérificateur rationnel avant archivage. La lecture des indices (§4.1) est une hypothèse.
- Aucune famille infinie n'est revendiquée. Aucun statut de nouveauté n'est attribué.