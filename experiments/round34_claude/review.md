# Boucle 34 — revue indépendante : irrationalité globale T3, face dure

**Statut.** J'ai utilisé uniquement la tâche et les deux documents fournis, sans aucun outil ni fichier supplémentaire. Tous les calculs sont faits à la main, en rationnels exacts. Les preuves ci-dessous sont analytiques et **non relues**. Le seul contrôle numérique (§1.3) est un recalcul manuel exact de COX. Je ne revendique aucune nouveauté. Je n'ai rien déduit de W universel, de V réalisable ou d'un profil contraint non minimal.

## 0. Verdict

**Ce qui n'est pas obtenu.**
- Aucune exclusion universelle : la rationalité T3 reste **ouverte**.
- Aucun candidat global irrationnel exact.

**Ce qui est obtenu, avec preuve :**

1. **J — jauges et forme linéaire.** p* vérifie deux conditions linéaires explicites. La forme δ·p a une expression close en arithmétique PB. Le recalcul exact de E sur COX la confirme.
2. **SN — forme séculaire.** Le degré de E est au plus **2ρ−2**, où ρ est le rang de la quadrique résiduelle après les restrictions rationnelles. Cela donne 6, 4 ou 2. C'est plus fin que « ≤6 ».
3. **GL — localisation galoisienne.** Tout conjugué réel de θ* sort de l'intervalle où le faisceau est défini positif.
4. **HD — la quadrique dure est déployée sur Q** (indice de Witt 2), pour les motifs 1000 et 1110, toutes paires et tout L. Sur la face dure stricte, p* est rationnel si et seulement si le rapport **λ\*=z\*/x\*** est rationnel. Le système se réduit à une paramétrisation de Segre à deux paramètres (λ,μ).
5. **TR — classification géométrique des restrictions.**
   - Une section tangente rationnelle donne la rationalité ; cela explique m7r3q5.
   - Une sécante à points conjugués **force** p* irrationnel quadratique.
   - Une section plane lisse donne un degré ≤4.
6. **VC — catégorie vide.** Si la catégorie S basse marquée est vide (aL=s), la couche 1 ne peut pas être dure. Par miroir, si aH=−s, la couche 2 ne peut pas l'être.
7. **NG — limite des méthodes.** La géométrie quadrique, la concavité, la rationalité des données et la fenêtre de signes stricte ne suffisent pas à conclure. Un contre-modèle explicite donne λ\*=√5−2 et E=9/16+√5/4. Toute preuve de rationalité doit donc utiliser la structure spécifique de L_{B0}, c'est-à-dire les masses de transport.

## 1. Conventions, jauges et forme δ·p

### 1.1 Valeurs par catégorie et bases des cellules

Les valeurs par catégorie (L0, L1, H0, H1) sont :
- mode A : (a0, a0+x, a1, a1+z) ;
- mode S : (s0, s0+u, s1, s1+w).

Le contraste de type est y = (a1−a0)−(s1−s0).

Le profil est δ = (−f, 1−f, −g, 1−g) : le marquage correspond à l'arrondi supérieur. C'est cohérent avec les sommes nulles, puisque lf = aL−s/3 et rg = aH+s/3.

Les bases des cellules, avec I, J, K, L, n, n′ comme dans la tâche :
- **Couche 1, cube (S bas)** : Y1 + xI + zJ + uK, avec Y1 = a0+a1+s0.
- **Couche 1, ligne** : Y1′ + xn + wL, avec Y1′ = 2a0+s1, de sorte que Y1−Y1′ = y.
- **Couche 2, cube (S haut, un A haut)** : Y2 + xI + zJ + wL, avec Y2 = a0+a1+s1.
- **Couche 2, ligne (S bas, deux A hauts)** : Y2′ + zn′ + uK, avec Y2′ = 2a1+s0, de sorte que Y2−Y2′ = −y.

Ce dernier point est conforme au miroir (x,y,z,u,w)→(z,−y,x,w,u).

### 1.2 Lemme J (jauges)

Soit N = U^⊥ ⊕ Rζ, avec ζ_L = −r et ζ_H = l dans chaque mode.

- Pour tout B∈P, N est L_B-invariant. Pour c constant par mode, L_B c = 3c_t − Σc. De plus L_Bζ = (2m²/(3lr))ζ, ce qui se vérifie avec 2−u_L = 2m/(3l) et 1+u_H = 2m/(3r).
- La restriction p₂ᵗL_Bp₂ (p₂∈N) ne dépend pas de B.
- On a δ⊥N. Pour ζ, les sommes hautes de δ valent −s/3, −s/3 et 2s/3.

Donc g(p) = 2δ·p − max_B pᵗL_Bp ≤ g(p₁), et on peut prendre p* ∈ U∩ζ^⊥. Explicitement, avec α = r·a1 + aH·z :

```
l a0 = −α − aL x,   r a1 = α − aH z,
l s0 = 2α − (aL−s) u,   r s1 = −2α − (aH+s) w,
α = (lr/(3m)) · [ y − (aL x − (aL−s) u)/l − ((aH+s) w − aH z)/r ].
```

**Forme linéaire exacte** (invariante de jauge) :

```
δ·p = −(2s/3)·y + 2aL(1−f)·x + 2aH(1−g)·z + (aL−s)(1−f)·u + (aH+s)(1−g)·w.
```

Pour un B fixé :

```
pᵗL_Bp = 3‖P‖² − Σ_orbites b_o P(o)²
‖P‖² = 2[(l−aL)a0² + aL(a0+x)² + (r−aH)a1² + aH(a1+z)²]
       + (l−aL+s)s0² + (aL−s)(s0+u)² + (r−aH−s)s1² + (aH+s)(s1+w)²
```

Avec les jauges ci-dessus, cela donne une matrice 5×5 explicite en (x,y,z,u,w) dès que les masses d'orbites sont connues.

### 1.3 Contrôle exact sur COX (fait à la main)

Les données de p_A et p_S donnent, à l'échelle 1/901876 :
- x = 351681, z = 359623, u = 351054, w = 358996 ;
- y = (−95997+65219) − (−95579+64801) = 0.

Vérifications des jauges :
- Somme du mode A : −978285 + 859386 − 671979 + 790878 = 0.
- Sommes hautes : 2·118899 − 237798 = 0.
- La formule donne α = (15/7)·55486,2 = 118899, comme attendu.

Calcul de δ·p* avec les coefficients 44/9, 22/5, 88/27 et 22/15 :

```
1719329+1/3 + 1582341+1/5 + 1144176 + 526527+7/15 = 4972374
```

Comme 4972374/901876 = 2486187/450938 = E, l'identité **E = δ·p\*** est vérifiée exactement sur COX. Cela confirme aussi les conventions de signe et de normalisation.

## 2. Théorème SN — forme séculaire et degré 2ρ−2

### 2.1 Cadre

C'est celui de FD33 après les restrictions rationnelles contenant p* :
- Λ est l'espace rationnel compressé ;
- A = L_{B0}|Λ est défini positif et rationnel ;
- L_{B0+θC}|Λ = A + θQ ;
- θ ∈ I = [θa, θb] rationnel ;
- R(θ) = δᵗ(A+θQ)⁻¹δ et ρ = rang Q.

Par le minimax sur Λ :

```
min_I R = max_{p∈Λ} [2δ·p − max_θ pᵗL_{B(θ)}p] = E,
```

et ce minimum est atteint en θ*.

### 2.2 Énoncé

**SN.1.** La diagonalisation de Lagrange sur Q donne Q = GᵗDG, avec G rationnelle de taille ρ×n et D = diag(d_i) rationnelle inversible.

**SN.2.** On pose H = GA⁻¹Gᵗ, K = H⁻¹, g = GA⁻¹δ, h = Kg et γ₀ = δᵗA⁻¹δ − gᵗKg. Alors

```
R(θ) = γ₀ + F(θ),   F(θ) = hᵗ(K+θD)⁻¹h.
```

*Preuve.* Pour θ≠0, Woodbury donne R = δᵗA⁻¹δ − gᵗ((θD)⁻¹+H)⁻¹g. Ensuite

```
((θD)⁻¹+H)⁻¹ = K − K(K+θD)⁻¹K
```

par Woodbury à nouveau. Le cas θ=0 suit par continuité. ∎

**SN.3.** On a G·p_θ = (I+θHD)⁻¹g = (K+θD)⁻¹h =: y_θ, et

```
R′(θ) = −p_θᵗQp_θ = −y_θᵗDy_θ.
```

Si θ* est intérieur, alors y* vérifie y*ᵗDy* = 0 et y*ᵗKy* = hᵗy*. Il en découle

```
E − γ₀ = hᵗy* = (hᵗy*)²/(y*ᵗKy*) = max sur le cône isotrope de D.
```

**SN.4 (degré).** Écrivons F = N/Δ, avec Δ = det(K+θD) de degré exactement ρ (coefficient dominant det D) et deg N ≤ ρ−1. Alors

```
S = N′Δ − NΔ′  est de degré ≤ 2ρ−2.
```

Si S ≡ 0, F est constante et E est rationnel. Si θ* est une extrémité, E est rationnel. Sinon S(θ*) = 0 et E = R(θ*) ∈ Q(θ*). Donc

```
[Q(E):Q] ≤ [Q(θ*):Q] ≤ 2ρ−2.
```

C'est-à-dire **6 si ρ=4, 4 si ρ=3, 2 si ρ=2**. ∎

### 2.3 Cas de rationalité ou d'irrationalité forcée

- **D semi-définie, ou ρ≤1.** F′ = −yᵗDy est de signe constant. Le minimum est en une extrémité, ou F est constante. E est rationnel.
- **ρ=2, D indéfinie, posons t = −d1/d2.**
  - Si t est un carré, le cône est formé de deux droites rationnelles. Le système (K+θD)y = σh avec y ∝ (1,√t) est linéaire en (θ,σ), donc rationnel.
  - Sinon y* ∝ (1,τ) avec τ² = t non carré. Comme y* ≠ 0 (sinon h=0 et F≡0), **p\* est nécessairement irrationnel**, et E ∈ Q(√t).
  - Dans ce second cas, E est rationnel si et seulement si K12(h1² + t·h2²) = h1h2(K11 + t·K22). C'est une coïncidence de codimension 1.

## 3. Proposition GL — localisation des conjugués

Soit J l'intervalle ouvert, contenant I, sur lequel A+θQ est défini positif sur Λ. Supposons θ* intérieur et irrationnel, et soit θ′ ≠ θ* un conjugué réel de θ*. Alors **θ′ ∉ J**.

*Preuve.* S est à coefficients rationnels, donc S(θ′) = 0. Sur J, R est convexe : c'est l'énergie inverse le long d'un chemin affine défini positif.

Si R était affine sur un sous-intervalle, on aurait R″ = 2p_θᵗQ(A+θQ)⁻¹Qp_θ = 0, donc Qp_θ = 0, puis R′ ≡ 0 et S ≡ 0, ce qui est exclu. R est donc strictement convexe sur J et n'y a qu'un seul point critique. Ainsi θ′ ∈ J implique θ′ = θ*. ∎

Le polynôme minimal de θ* a donc exactement une racine dans J. Une suite de Sturm sur J certifie l'isolement. C'est une condition nécessaire, pas une exclusion.

## 4. Théorème HD — la quadrique dure est déployée

### 4.1 Énoncé

Dans le cadre « dure stricte » de la tâche (x > max(z,u), z, u > 0), on pose v = y − wL − εx. Les deux formes sont

```
Φ₁₀₀₀ = zu + x·v,      Φ₁₁₁₀ = x·v′ − zu,   avec v′ = v + z + u.
```

(Φ₁₁₁₀ = β + x(y−wL−εx) avec β = xz + xu − zu.)

**HD.1.** Les formes x, z, u, v sont linéairement indépendantes, car y n'apparaît que dans v. Φ est donc somme de deux plans hyperboliques. Son déterminant est un carré, Φ est **déployée sur Q** et son noyau sur (x,y,z,u,w) est de dimension 1.

Le plongement de Segre (a:b),(c:d) ↦ (x,z,u,v) = (ac, ad, bc, −bd) est défini sur Q. Les deux réglages sont, pour Φ₁₀₀₀ :

```
Π_λ = {z = λx, v = −λu},      Π′_μ = {u = μx, v = −μz}
```

Pour Φ₁₁₁₀, on remplace v par −v′ (c'est-à-dire v′ = λu, v′ = μz).

**HD.2.** Tout point de la strate avec x ≠ 0 s'écrit

```
p = x·a(λ,μ) + w·b,   b = (0, L, 0, 0, 1)   en (x,y,z,u,w),
a₁₀₀₀ = (1, ε − λμ, λ, μ, 0),
a₁₁₁₀ = (1, ε + λμ − λ − μ, λ, μ, 0),
```

avec λ = z/x et μ = u/x. La fenêtre stricte impose 0 < λ, μ < 1.

### 4.2 Critère de rationalité

**HD.3.** Soit Λ l'espace des restrictions rationnelles actives, qui contient p*. Alors :
- Si λ* = z*/x* ∈ Q, ou de façon équivalente μ* ∈ Q, alors **E ∈ Q** et il existe un potentiel optimal rationnel. p* est rationnel s'il est unique.
- Réciproquement, p* rationnel implique λ* ∈ Q.
- Dans tous les cas, Q(E) ⊆ Q(λ*).

*Preuve.* Soit F* la face optimale complète en p*, et B0 un point de F*.

1. Pour tout p, g(p) ≤ q₀(p) := 2δ·p − pᵗL_{B0}p.
2. Près de p*, les coûts réduits hors de F* restent strictement positifs, par complémentarité stricte de la face complète. Par FD (image quadratique ≤1 sur Λ), la strate où F* reste optimale coïncide avec Λ∩{Φ=0}. On y a g = q₀.
3. Donc p* est un maximum local de q₀ sur Π_{λ*}∩Λ, qui est un espace linéaire contenu dans la strate.
4. q₀ est concave. Un maximum local sur un espace linéaire est global sur cet espace.
5. Si λ* ∈ Q, cet espace et q₀ sont rationnels. La valeur maximale est rationnelle et l'ensemble des maximiseurs est un sous-espace affine rationnel.
6. La réciproque est immédiate. Enfin E = Ê(λ*), où Ê(λ) := max_{Π_λ∩Λ} q₀ est rationnelle en λ à coefficients rationnels. ∎

### 4.3 Réduction exploitable

Ê(λ) est l'énergie de Gram sur l'espace span(c(λ), d(λ), b, …), avec :
- c(λ) = (1, ε, λ, 0, 0) + κ-termes ;
- d(λ) = e_u − λe_y (pour 1000).

Ê est de type (4,4) en λ, et λ* en est un point critique **local**. Seule la nature locale est démontrée : l'égalité E = max_λ Ê(λ) n'est pas établie, car loin de p* la strate peut sortir de la face. Le polynôme critique est de degré ≤6, ce qui est cohérent avec SN.

**Cas de deux paires de lignes** (w = κx, κ ∈ {0,1}). Il reste

```
G(λ,μ) = (δ·a)²/(aᵗAa),
a = (1, κL + ε − λμ, λ, μ, κ)   pour 1000,
```

avec la forme linéaire explicite

```
δ·a = 2aL(1−f) + 2aH(1−g)λ + (aL−s)(1−f)μ + (aH+s)(1−g)κ − (2s/3)(κL + ε − λμ).
```

Le système critique est

```
(δ·∂a)(aᵗAa) = (δ·a)(∂aᵗAa)   pour ∂ ∈ {∂_λ, ∂_μ}.
```

A s'obtient par §1.2 à partir des masses de B0. Remarque arithmétique : le seul terme bilinéaire λμ de δ·a provient de s, avec coefficient 2s/3.

**HD.4 (cohérence).** En stricte dure, aucune autre égalité cubique n'est possible. Pour 1000, on aurait π = zu égal à xz, xu, xz+xu ou 0, ce qui force respectivement x=u, x=z, ou une contradiction. Pour 1110, on aurait u(x−z) = 0, z(x−u) = 0, zu = 0 ou π = 0. Les deux motifs sont compatibles avec x > max(z,u) : π = zu < min(xz,xu), et max(xz,xu) < xz+xu−zu < xz+xu. Le choix du motif relève donc uniquement des marges, c'est-à-dire du travail de Sol.

## 5. Théorème TR — géométrie des restrictions rationnelles

Soit W′ l'image de Λ dans les coordonnées (x,z,u,v), et 𝒮 ⊂ P³ la quadrique lisse déployée Φ = 0.

1. **dim W′ = 4.** On a ρ = 4 et le degré est ≤6 (SN), avec le critère λ* de HD.
2. **Plan H.**
   - Si H est tangent en P, P est l'unique point singulier de H∩𝒮. Il est invariant par Galois, donc rationnel. Les deux génératrices par P sont rationnelles car les réglages sont définis sur Q. Φ|_Λ est un produit de formes rationnelles : **rationnel**.
   - Sinon on obtient une conique lisse avec ρ = 3, et le degré est **≤4**. Cette conique est isotrope sur Q : H coupe toute génératrice rationnelle, par exemple {x = z = 0}, en un point rationnel.
3. **Droite ℓ.**
   - ℓ ⊂ 𝒮 : aucune condition, ρ = 0.
   - ℓ tangente : forme semi-définie, rationnel.
   - Deux points rationnels : la forme se factorise, rationnel.
   - Deux points conjugués de Q(√d) : **p\* est nécessairement irrationnel** (SN, ρ = 2) et E ∈ Q(√d), sauf la coïncidence de SN.
4. **Point** : forme semi-définie, rationnel.

**Lecture de m7r3q5.** Les restrictions x = z = u (et w = x) donnent une droite sur laquelle Φ = x(x+v). Ses deux points sont rationnels et l'optimum v = −x l'est aussi. Cela distingue précisément une quadrique irréductible active d'un optimum irrationnel.

**Voie de construction la moins coûteuse.** Il s'agit d'obtenir deux relations rationnelles actives qui réduisent W′ à une sécante ℓ dont le discriminant n'est pas un carré, sous la fenêtre 0 < λ, μ < 1.

Exemple de calcul uniquement : u = z avec v = κx donne z² + κx², donc z/x = √(−κ). La fenêtre z < x impose −κ ∈ (0,1). Avec des coefficients de liaison dans ½Z, seul κ = −½ subsiste, ce qui donne z/x = 1/√2.

**Je ne montre pas** que ces relations peuvent être simultanément actives sur un optimum global PB. C'est un test fini, à exécuter sur le catalogue des liaisons molles de Sol.

## 6. Corollaire VC — catégories vides

Supposons aL = s, c'est-à-dire que la catégorie S basse marquée est vide (possible seulement si s = 1). Alors K ≡ 0 dans le cube de couche 1, et toute liaison combinée cube/ligne s'écrit, après élimination de π :

```
xzJ = εx² − xy + xwL   ⟺   x(zJ − εx + y − wL) = 0.
```

Cette relation est linéaire si x > 0. Les liaisons internes au cube donnent xz = 0. La couche 1 ne peut donc pas être dure.

Par le miroir (u ↔ w, x ↔ z), si aH = −s (possible seulement si s = −1), la couche 2 ne peut pas être dure. ∎

## 7. Proposition NG — ce que la géométrie seule ne peut pas prouver

**Données.** Coordonnées (x,v,z,u), A = Id, Φ = zu + xv, faisceau Id + θQ_Φ avec θ ∈ [0,1], et δ = (1, 0, ¼, ¼).

**Décomposition propre.** Les valeurs propres de Q_Φ sont ±½.
- δ₊ = (½, ½, ¼, ¼), avec |δ₊|² = 5/8.
- δ₋ = (½, −½, 0, 0), avec |δ₋|² = ½.

**Valeur et minimiseur.** Sur le cône Φ = 0, le maximum vaut

```
E = (|δ₊| + |δ₋|)²/2 = 9/16 + √5/4.
```

Le minimiseur θ* = 2(√a−√b)/(√a+√b) ≈ 0,075 est intérieur à [0,1].

**Potentiel optimal.** p* ∝ δ₊/|δ₊| + δ₋/|δ₋|. On obtient x > z = u > 0 et z/x = 1/(2+√5) = **√5−2**. Vérification sur le cône : zu + xv = 1/10 − 1/10 = 0.

**Conclusion.** Une quadrique déployée de rang 4 (même restreinte à u = z, avec ρ = 3), un faisceau rationnel défini positif, une face intérieure et la fenêtre stricte sont compatibles avec une valeur irrationnelle. Une exclusion universelle doit donc exploiter :
- la forme transport de A, c'est-à-dire des masses B0 positives à marges de couches fixées ;
- ou une identité arithmétique propre à δ_PB.

Ce n'est **pas** un candidat IG.

## 8. Conditions nécessaires réunies pour un vrai candidat global irrationnel

1. Une seule couche est dure, en motif 1000 ou 1110, et la quadrique est active à θ* intérieur (SN, GL).
2. A₄ > 0 (RC32), aL ≠ s pour une couche 1 dure, et aH ≠ −s pour une couche 2 dure (VC).
3. λ* = z*/x* ∉ Q (HD.3), c'est-à-dire une position non tangente : W′ de dimension 4, un plan non tangent, ou une sécante conjuguée (TR).
4. Il n'y a aucune racine conjuguée de θ* dans J (GL).

**Procédure par instance :**
1. Calculer A à partir du §1.2.
2. Calculer D et K par Lagrange.
3. Former S, de degré ≤ 2ρ−2.
4. Isoler θ* par Sturm sur J.
5. Appliquer le test de racine rationnelle, ou factoriser S.

## 9. Limites

- Pas d'exclusion universelle et pas d'instance PB construite. La faisabilité marginale des configurations de TR n'est pas examinée ; elle relève de Sol.
- HD.3 et le calcul de Ê sont **locaux**. Je n'affirme pas que E = max_λ Ê(λ) globalement.
- SN, HD et TR reposent sur le cadre FD33, en particulier sur l'image quadratique ≤1 et la complémentarité stricte de la face complète, que je n'ai pas réexaminés.
- La borne 2ρ−2 n'est pas montrée optimale pour ρ = 3 ou 4. Le contre-modèle NG n'atteint que le degré 2.
- Tout ce qui précède est une preuve manuelle non relue. Une relecture par Sol et un contrôle exact sont requis avant inscription au registre.
