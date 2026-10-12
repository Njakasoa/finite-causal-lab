# Revue : certificats de Bernstein avec zéros au bord (polynôme de Sloth)

## 0. Statut des sources et conventions

**Ce que je ne peux pas vérifier.** Je n'ai consulté aucune source. Je reprends tels quels le polynôme `P` et la matrice `M`, que vous attribuez à la section 3 de Sloth (arXiv:1710.05735v1). Je ne peux pas vérifier l'énoncé exact de son Théorème 1 ni le contenu de son annexe A. J'ignore en particulier trois choses :
- s'il fixe un degré commun à toutes les cellules ;
- s'il suppose des triangulations conformes ;
- s'il ne traite que certains schémas de subdivision.

Toutes les preuves ci-dessous sont autonomes. Les points qui sont mon inférence au-delà de la référence sont signalés par **[inférence]**. Je mentionne aussi de mémoire un résultat de Castle–Powers–Reznick (« Pólya's theorem with zeros »). Je ne garantis ni son énoncé exact ni sa portée.

**Notations.**
- Factorielle descendante : `(m)_k = m(m−1)…(m−k+1)`, avec `(m)_0 = 1`.
- Pour des multi-indices : `(α)_ρ = Π_i (α_i)_{ρ_i}`.
- Base de Bernstein simpliciale de degré `n` : `B^n_α(λ) = n!/α! · λ^α`, avec `|α| = n`.
- Base de Bernstein sur l'intervalle : `B^D_β(z) = C(D,β) z^β (1−z)^{D−β}`.

---

## 1. `M` est définie positive, `P = vᵀMv`, et le seul zéro est l'origine

### Vérification de `P = vᵀMv`, avec `v = (x, x², xy, y²)`

| terme | provenance | coefficient |
|---|---|---|
| x² | M₁₁ | 18 |
| x³ | 2M₁₂ | −36 |
| x²y | 2M₁₃ | −24 |
| xy² | 2M₁₄ | −12 |
| x⁴ | M₂₂ | 21 |
| x³y | 2M₂₃ | 24 |
| x²y² | M₃₃ + 2M₂₄ = 18 + 0 | 18 |
| xy³ | 2M₃₄ | 12 |
| y⁴ | M₄₄ | 30 |

On retrouve exactement `P`.

### Décomposition LDLᵀ exacte

**Pivot d₁ = 18.** On obtient `l₂₁ = −1`, `l₃₁ = −2/3`, `l₄₁ = −1/3`. Le complément de Schur vaut
`[[3,0,−6],[0,10,2],[−6,2,28]]`.

**Pivot d₂ = 3.** On obtient `l₃₂ = 0`, `l₄₂ = −2`. Le complément de Schur vaut `[[10,2],[2,16]]`.

**Pivot d₃ = 10.** On obtient `l₄₃ = 1/5`, puis `d₄ = 16 − 4/10 = 78/5`.

```
L = [[1,0,0,0],[-1,1,0,0],[-2/3,0,1,0],[-1/3,-2,1/5,1]]
D = diag(18, 3, 10, 78/5)        det M = 8424
```

Tous les pivots sont strictement positifs, donc `M ≻ 0`.

### Somme de carrés exacte

```
P = 18(x − x² − 2xy/3 − y²/3)² + 3(x² − 2y²)² + 10(xy + y²/5)² + (78/5)y⁴
  = 2(3x − 3x² − 2xy − y²)² + 3(x² − 2y²)² + (2/5)(5xy + y²)² + (78/5)y⁴.
```

J'ai vérifié tous les coefficients en développant. Par exemple :
- coefficient de x²y² : `20 − 12 + 10 = 18` ;
- coefficient de y⁴ : `2 + 12 + 2/5 + 78/5 = 30`.

### Zéros

Si `P(x,y) = 0`, chaque carré est nul.
- Le terme `(78/5)y⁴` impose `y = 0`.
- Le terme `3(x²−2y²)²` impose alors `x = 0`.

Donc `P > 0` sur `ℝ² \ {0}`. Sur le triangle `T`, le seul zéro est l'origine `O`.

---

## 2. Aucune triangulation finie, à degrés quelconques ≥ 4, ne certifie `P`

### 2.1 La cellule inévitable (argument géométrique)

Soit `{Δ_1,…,Δ_N}` une famille finie de triangles fermés non dégénérés, contenus dans `T` et de réunion `T`. Aucune conformité n'est exigée et les chevauchements sont permis.

**Choix de la cellule.**
- Chaque point `(0, 1/m)`, pour `m ≥ 1`, appartient à une cellule.
- Comme il y a un nombre fini de cellules, une même cellule `Δ` contient une infinité de ces points.
- `Δ` est fermée et convexe, donc elle contient `O` (point limite) et un segment `[O, (0,h₀)]` avec `h₀ > 0`.

**Les sommets de Δ.**
- `O` est un point extrême de `T`, et `Δ ⊂ T`. C'est donc un point extrême de `Δ`, c'est-à-dire un sommet.
- La droite `{x = 0}` est une droite d'appui de `T` (car `x ≥ 0` sur `T`), donc aussi de `Δ`.
- Par conséquent `Δ ∩ {x=0}` est une face de `Δ`. Elle contient un segment non trivial, c'est donc une arête `[O, (0,h)]` avec `h > 0`.
- Le troisième sommet `(u,v)` n'est pas sur `{x=0}`, puisque `Δ` est non dégénérée. Comme `Δ ⊂ T`, on a `u > 0`.

Cet argument n'utilise que deux faits : `O` est extrême, et `{x=0}` est une droite d'appui contenant un segment du bord. Il s'applique donc aussi au carré `[0,1]²` (voir §4.4).

### 2.2 Formule exacte des coefficients au coin

On paramètre la cellule par `(r, s, t)` associés aux sommets `(O, (u,v), (0,h))`, avec `r = 1−s−t`, `x = us` et `y = vs + ht`.

**Lemme A.** Soit `f(s,t) = Σ c_{ab} s^a t^b` et `n ≥ deg f`. Alors
```
b_{(n−j−k, j, k)} = Σ_{a≤j, b≤k} c_{ab} · (j)_a (k)_b / (n)_{a+b}.
```

*Preuve.* On écrit `s^a t^b = s^a t^b (r+s+t)^{n−a−b}`. Le coefficient de `r^i s^j t^k` vaut `(n−a−b)!/(i!(j−a)!(k−b)!)`. On divise par le multinôme `n!/(i!j!k!)`. ∎

La transformation est **triangulaire pour l'ordre composante par composante** : seuls les monômes `(a,b) ≤ (j,k)` contribuent.

### 2.3 Calcul pour `P`

**Le long de l'arête x = 0.** On a `f(0,t) = P(0,ht) = 30h⁴t⁴`, donc `c_{00} = c_{01} = c_{02} = 0`.

**Dérivée normale.** On a `∂_s f(0,t) = u·P_x(0,ht) + v·P_y(0,ht)`, avec `P_x(0,y) = −12y² + 12y³` et `P_y(0,y) = 120y³`. Donc :
- `c_{10} = c_{11} = 0` ;
- `c_{12} = −12uh²` ;
- `c_{13} = 12uh³ + 120vh³`.

**Coefficient cherché.** Seul `c_{12}` vérifie `(a,b) ≤ (1,2)` avec une valeur non nulle. Donc, **pour tout n ≥ 4** :

```
b_{(n−3,1,2)} = −12uh² · (1·2)/(n(n−1)(n−2)) = −24uh² / (n(n−1)(n−2)) < 0.
```

**Contrôles.**
- Pour `n = 4` : le coefficient de `r·s·t²` dans l'homogénéisé vaut `−12uh²`, et le multinôme vaut 12, d'où `b = −uh²`.
- Pour le triangle standard (`u = h = 1`) : `b = −24/(n)_3`.

### 2.4 Ce qui affecte ou n'affecte pas le signe

**Termes de plus bas degré.** Ils n'interviennent que par les exposants `(a,b) ≤ (1,2)`. Le terme `18x² = 18u²s²` est d'exposant `(2,0)`, qui n'est pas `≤ (1,2)`. Tous les autres coefficients concernés sont nuls. Le signe est donc entièrement déterminé par le terme de degré 3, `−12xy²`.

En revanche, ce signe n'est pas robuste à une perturbation du polynôme. Avec `P + εx`, on aurait `c_{10} = εu > 0`, ce qui rend le coefficient positif pour `n` grand. Il s'agit alors d'un autre polynôme.

**Élévation de degré.** La formule est valable pour tout `n`. Le coefficient tend vers 0 mais reste strictement négatif.

**Subdivision.** Tout raffinement est encore un recouvrement fini de `T`. Le §2.1 y produit une nouvelle cellule `(O, (0,h'), (u',v'))`, avec un coefficient `−24u'h'²/(n)_3 < 0`.

**Explication conceptuelle.** Près de l'axe `x = 0`, `P ≈ 18x² − 12xy² + 30y⁴`. C'est une forme quadratique définie positive en `(x, y²)`, car `144 − 4·18·30 < 0`. Le point `(1,2)` est sur l'arête du polygone de Newton entre `(2,0)` et `(0,4)`.

La positivité de `P` repose donc sur une compensation anisotrope (`x ~ y²`). La base de Bernstein voit le monôme `s t²` comme un coin isolé, minimal pour `≤`, qu'aucune carte affine ne peut compenser.

### 2.5 Énoncé avec quantificateurs

> Pour toute famille finie de triangles fermés non dégénérés `Δ_i ⊂ T` recouvrant `T`, et pour tout choix de degrés `n_i ≥ 4`, il existe un `i` tel que l'écriture de Bernstein de `P` sur `Δ_i` au degré `n_i` possède un coefficient strictement négatif.
>
> Plus précisément : il existe une cellule de sommets `O, (u,v), (0,h)`, avec `u, h > 0`, et sur elle `b_{(n−3,1,2)} = −24uh²/(n)_3` pour **tout** `n ≥ 4`.

**[inférence]** Les éléments suivants sont prouvés ici et non attribués à Sloth :
- les degrés indépendants par cellule ;
- les recouvrements non conformes ;
- le lemme triangulaire ;
- l'extension au carré et au produit tensoriel.

---

## 3. Remplacement suffisant : zéros factorisés sur des facettes

### Cadre

- `Δ` est un `m`-simplexe rationnel, de coordonnées barycentriques `λ_0…λ_m`.
- Le domaine est `𝔇 = Δ × [0,1]^k`.
- Le polynôme s'écrit `P = λ^γ · Π_j z_j^{a_j}(1−z_j)^{b_j} · Q`, avec `Q ∈ ℚ[…]` et `Q > 0` sur `𝔇` **fermé**.
- On écrit `Q = Σ q_{ρν} λ^ρ z^ν`, avec `|ρ| = n₀` (homogénéisé en `λ`) et `ν_j ≤ d₀_j`. On pose `‖q‖₁ = Σ|q_{ρν}|`.

### Théorème 3

Il existe des seuils `N₀` et `D₀` tels que, pour tous `N ≥ N₀` et `D ≥ D₀` (composante par composante) :
1. Tous les coefficients de Bernstein de `Q` au degré `(N; D)` sont strictement positifs.
2. Ceux de `P` au degré `(N+|γ|; D+a+b)` sont positifs ou nuls.
3. Ils sont nuls **exactement** sur la couche d'indices
   `Z = {∃i : α'_i < γ_i} ∪ {∃j : β'_j < a_j ou β'_j > D'_j − b_j}`.

De plus, `Q` a tous ses coefficients strictement positifs à un certain degré **si et seulement si** `Q > 0` sur `𝔇` fermé.

**Précision sur « exactement ».** Les coefficients nuls de `P` sont sur les points du réseau d'une facette seulement quand `γ_i, a_j, b_j ≤ 1`. Si `γ_i ≥ 2`, ils occupent `γ_i` couches. En termes de fonction, `P` est nul exactement sur la réunion des facettes prescrites (`λ_i = 0` si `γ_i > 0`, `z_j = 0` si `a_j > 0`, `z_j = 1` si `b_j > 0`) et strictement positif partout ailleurs.

### Lemme 3.1 : passage des monômes à la base de Bernstein

Pour `|ρ| = n ≤ N`, on a `λ^ρ(Σλ)^{N−n} = Σ_α [(α)_ρ/(N)_n] B^N_α`. C'est la même preuve que le Lemme A. Le cas `m = 1` donne `z^ν = Σ_β [(β)_ν/(D)_ν] B^D_β(z)`.

On obtient la formule d'implémentation directe :
```
c_{α,β}(N,D) = Σ_{ρ,ν} q_{ρν} · (α)_ρ/(N)_{n₀} · Π_j (β_j)_{ν_j}/(D_j)_{ν_j}.
```

### Lemme 3.2 : approximation

Soit `|ρ| = n`, `|α| = N`, `p = α/N` et `N ≥ max(n, n(n−1))`. Alors
```
|(α)_ρ/(N)_n − p^ρ| ≤ 3n(n−1)/(2N).
```

*Preuve.* On pose `A = (α)_ρ/N^n`.

- **Si `α ≥ ρ`.** Les facteurs `p_i − l/N` sont dans `]0,1]`. L'inégalité `|Πa − Πb| ≤ Σ|a−b|` sur `[0,1]` donne
  `|A − p^ρ| ≤ Σ_i C(ρ_i,2)/N ≤ C(n,2)/N`.
- **Sinon.** On a `A = 0`, et `p^ρ ≤ p_i ≤ (ρ_i−1)/N ≤ (n−1)/N ≤ C(n,2)/N`.
- **Correction de normalisation.** On pose `ϱ = N^n/(N)_n`. Comme `(N)_n/N^n ≥ 1 − ε` avec `ε = C(n,2)/N ≤ 1/2`, on a `ϱ − 1 ≤ 2ε`. Avec `0 ≤ A ≤ 1`, on obtient `|Aϱ − p^ρ| ≤ ε + 2ε`. ∎

**Conséquence.** Chaque terme est un produit de `1+k` facteurs de `[0,1]`, chacun approchant une valeur de `[0,1]`. L'erreur sur un produit est au plus la somme des erreurs, d'où :
```
|c_{α,β} − Q(α/N, β/D)| ≤ ‖q‖₁ · (3/2)·[n₀(n₀−1)/N + Σ_j d₀_j(d₀_j−1)/D_j].
```

Le point `(α/N, β/D)` appartient à `𝔇`, donc `Q(α/N, β/D) ≥ q_* := min_𝔇 Q > 0`. Dès que le membre de droite est `< q_*`, tous les `c` sont strictement positifs.

Ce seuil dépend de `Q`, de sa représentation et de `q_*`, qui est inconnu a priori. **Ce n'est pas une borne universelle.**

### Lemme 3.3 : monotonie de l'élévation

```
simplexe :  c'_α = Σ_{i: α_i>0} (α_i/(N+1)) · c_{α−e_i}
intervalle: c'_β = (β/(D+1))·c_{β−1} + ((D+1−β)/(D+1))·c_β
```

Ce sont des combinaisons convexes. La positivité, stricte ou large, est donc préservée en montant en degré.

### Lemme 3.4 : relation exacte entre les coefficients de `Q` et de `P`

Les identités de base sont :
- `λ^γ B^N_α = [N!(α+γ)!/(α!(N+|γ|)!)] · B^{N+|γ|}_{α+γ}` ;
- `z^a(1−z)^b B^D_β = [C(D,β)/C(D+a+b, β+a)] · B^{D+a+b}_{β+a}`.

On en déduit :
```
p_{α+γ, β+a} = c_{α,β} · Π_i (α_i+γ_i)_{γ_i} / (N+|γ|)_{|γ|} · Π_j C(D_j,β_j)/C(D_j+a_j+b_j, β_j+a_j),
p_{α',β'} = 0 hors de l'image (indices de Z).
```

Les écritures de Bernstein à degré fixé sont uniques. Ce résultat est donc **exactement** l'élévation de degré de `P` lui-même : la factorisation sert à la preuve, pas au calcul.

**Généralisation.** Le produit de deux formes de Bernstein à coefficients positifs a des coefficients positifs :
```
(fg)_η = Σ_{α+β=η} [C(n₁,α) C(n₂,β) / C(n₁+n₂,η)] · f_α g_β.
```

Par conséquent, `P = Π ℓ_i^{e_i} · Q`, avec `ℓ_i` affines positives sur la cellule (leurs coefficients de degré 1 sont leurs valeurs aux sommets) et `Q > 0` sur la cellule fermée, admet aussi un certificat. Cela couvre les sous-cellules après subdivision. Le motif exact des zéros n'est alors plus garanti.

### Preuve du Théorème 3

1. Le Lemme 3.2 donne la positivité stricte des coefficients de `Q` pour des degrés assez grands.
2. Le Lemme 3.3 assure que cette positivité est conservée pour tous les degrés supérieurs.
3. Le Lemme 3.4 donne les coefficients de `P` et leur motif de zéros.
4. Réciproque : si tous les `c > 0`, alors `Q ≥ min c > 0`, car les `B` sont positifs et forment une partition de l'unité. ∎

### Procédure rationnelle finie

```
input: P ∈ ℚ[x,z], rational simplex vertices V_0..V_m, budget
# maximal factorization (forced: if Q>0 on the facet, the exponent is exactly the multiplicity)
for each i: γ_i = max e with λ_i^e | P        # exact test: P|_{λ_i=0} ≡ 0, then divide
for each j: a_j, b_j = multiplicities of z_j, (1−z_j)
Q = P / (λ^γ z^a (1−z)^b)                     # exact division over ℚ
c = bernstein(Q, n₀, d₀)                      # Lemma 3.1 formula, exact rationals
if some vertex value of Q ≤ 0: return "hypothesis fails"   # corner coefficients equal vertex values at every degree
while budget remains:
    if min(c) > 0: return CERTIFICATE(shift(c))            # Lemma 3.4; P ≥ 0 on 𝔇 is proved
    c = elevate(c)                                         # Lemma 3.3
return UNDECIDED                                           # NOT a proof of anything
```

Cette boucle termine **si et seulement si** `Q > 0` sur `𝔇` fermé.

### Pourquoi les hypothèses sont-elles indispensables, et en quel sens ?

- **Dans la stratégie, l'hypothèse est équivalente au résultat.** « Tous les coefficients de `Q` deviennent strictement positifs » équivaut à « `Q > 0` sur `𝔇` fermé ».
- **Elle n'est pas nécessaire pour l'existence d'un certificat de `P`.** Par exemple, `x² + y² = s² + t²` sur le triangle standard s'annule au sommet `O` sans être divisible par `x` ni par `y`. Ses coefficients valent `(j)_2/(n)_2 + (k)_2/(n)_2 ≥ 0`.
- **On ne peut pas la remplacer par « `P > 0` hors d'une réunion de faces ».** On ne peut pas non plus la remplacer par « `Q > 0` sur l'ouvert ». Le polynôme `P` de Sloth est un contre-exemple : il n'est divisible par aucune coordonnée barycentrique (`P(0,y) = 30y⁴`, `P(x,0) = 3x²(7x²−12x+6) ≠ 0`), et le §2 montre qu'il n'admet aucun certificat.

---

## 4. Ensemble des zéros pour des coefficients positifs, et insuffisance de la positivité intérieure

### 4.1 Critère des faces (nécessaire et suffisant)

Soit `P = Σ c_{α,β} B^N_α(λ) Π_j B^{D_j}_{β_j}(z_j)` avec tous les `c ≥ 0`, et `S = {(α,β) : c_{α,β} > 0}`. Pour un point `(λ,z)`, on pose `F = supp λ`, qui détermine la face `Δ_F` dont le point est dans l'intérieur relatif.

Pour chaque `j`, on définit la face de profil :
- `σ_j = {0}` si `z_j = 0` ;
- `σ_j = {D_j}` si `z_j = 1` ;
- `σ_j = {0,…,D_j}` si `0 < z_j < 1`.

**Théorème 4.1.**
```
P(λ,z) = 0  ⇔  ∀(α,β) ∈ S : supp α ⊄ F  ou  ∃j : β_j ∉ σ_j.
```

*Preuve.* On a `B^N_α(λ) > 0` si et seulement si `supp α ⊆ supp λ`. Sur `[0,1]`, `B^D_β(z) > 0` si et seulement si `β ∈ σ(z)`. Une somme de termes positifs est nulle si et seulement si chaque terme est nul. ∎

**Sur `Δ × (0,1)^k`.** Toutes les contraintes sur `β` disparaissent. On pose `𝒵 = {F : aucun (α,β) ∈ S avec supp α ⊆ F}`. Cette famille est stable par passage aux sous-faces, ce qui donne :
```
Z(P) ∩ (Δ × (0,1)^k) = (∪_{F∈𝒵} Δ_F) × (0,1)^k = Z(P(·, z₀)) × (0,1)^k   pour tout z₀ ∈ (0,1)^k.
```

L'ensemble des zéros est donc une réunion de faces fermées, de toute dimension (sommets compris), multipliée par le cube ouvert entier. Il ne dépend pas de `z`. En particulier, si `P ≢ 0`, alors `P > 0` sur `relint Δ × (0,1)^k`. Sur `𝔇` fermé, l'ensemble des zéros est une réunion de faces produit `Δ_F × G`, où `G` est une face du cube.

### 4.2 Le critère des faces ne suffit pas : lemme des couches

Le polynôme de Sloth satisfait le critère des faces sur chaque cellule contenant `O`, puisque `{O}` est une face. Pourtant il n'est pas certifiable. Il faut donc une condition nécessaire supplémentaire.

**Lemme 4.2.** Soit `F` une face d'indices `I` et `J` le complémentaire. On écrit `p` (homogénéisé de degré `d`) sous la forme `p = Σ_μ λ_J^μ p_μ(λ_I)`, et on prend `μ₀` minimal pour `≤` parmi les `μ` tels que `p_μ ≢ 0`. Alors, pour tout `N` :
```
b_{(α_I, μ₀)} = [μ₀! · (N−|μ₀|)_{d−|μ₀|} / (N)_d] · b^{F, N−|μ₀|}_{α_I}(p_{μ₀}).
```

Autrement dit, la couche `α_J = μ₀` est un multiple positif des coefficients de `p_{μ₀}` sur la face `F`.

*Preuve.* D'après le Lemme 3.1, `b_α = Σ_ρ p_ρ (α)_ρ/(N)_d`. Si `α_J = μ₀`, seuls les `ρ_J ≤ μ₀` contribuent, donc seul `ρ_J = μ₀` par minimalité. Les minimaux et les `p_{μ₀}|_F` ne dépendent pas du degré d'homogénéisation. ∎

**Condition nécessaire, à tout degré.** Pour chaque face `F` et chaque `μ₀` minimal, `p_{μ₀}` doit lui-même être certifiable sur `F`, en particulier positif sur `F`.

**Cas d'un sommet.** Les `p_{μ₀}` sont des constantes : ce sont les coefficients de Taylor minimaux dans les coordonnées des arêtes. Pour `P` au sommet `O` de la cellule du §2, les minimaux sont `(2,0)`, `(1,2)` et `(0,4)`, et le coefficient en `(1,2)` vaut `−12uh² < 0`.

Plus généralement, le coefficient au coin d'indice fixé `j`, `b_{(n−|j|, j)}(n)`, est une fraction rationnelle explicite en `n` (Lemme A). S'il est négatif pour tout `n` assez grand, la monotonie (Lemme 3.3) prouve qu'**aucun** degré ne convient sur cette cellule. C'est une preuve de non-existence, pas un échec de calcul.

**Lien avec Castle–Powers–Reznick [de mémoire, non vérifié].** Les coefficients de Bernstein simpliciaux sont, au multinôme près, ceux de `p·(Σλ)^{N−d}`. Un certificat de Bernstein sur un simplexe fixe est donc un certificat de Pólya avec zéros. Je crois que ces auteurs donnent une caractérisation nécessaire et suffisante de ce type (zéros sur des faces, plus une positivité des termes minimaux). Je n'en garantis pas l'énoncé et ne m'en sers pas.

### 4.3 La positivité sur l'intérieur relatif ne suffit pas

**Réponse : non**, même en combinant élévation de degré et subdivision finie.
- `P > 0` sur `T \ {O}`, donc en particulier sur l'intérieur relatif, sur l'intérieur des arêtes et en deux sommets.
- Son ensemble des zéros satisfait le critère 4.1.
- Pourtant le §2 exclut tout certificat, quels que soient la triangulation finie et les degrés.

**Extension au cas produit `T × [0,1]^k` avec des cellules produits `Δ_i × boîtes` [inférence].** On considère `P` comme constant en `z`. Si `c_{α,β} ≥ 0`, alors pour `z` fixé, `Σ_β c_{α,β} B_β(z)` sont les coefficients simpliciaux de degré `N` de `P` sur `Δ_i`, par unicité. Ce serait un certificat, ce que le §2 interdit. Je ne traite pas les simplexes généraux du produit.

### 4.4 Remarques complémentaires

**Le phénomène commence en dimension 2.** Sur un intervalle, une fonction `f > 0` sur `(0,1)` s'écrit `t^a(1−t)^b g` avec `g > 0` sur `[0,1]`, et le §3 s'applique. La positivité sur l'ouvert suffit donc en dimension 1.

**Le cube `[0,1]²` n'y échappe pas.** Pour tout recouvrement fini par des boîtes, l'une d'elles est de la forme `[0,a]×[0,b]` (même argument de pigeonnier). Le coefficient tensoriel en `(1,2)` vaut
`−12ab²·2/(D₁·D₂(D₂−1)) < 0`.
Pour des triangles dans le carré, le §2.1 s'applique tel quel.

**Zéros intérieurs.** Sans subdivision, un zéro intérieur interdit tout certificat d'un `P ≢ 0`. Avec subdivision, on peut placer le zéro en un sommet, mais le Lemme 4.2 impose alors des contraintes géométriques sur les cellules. Par exemple, pour un zéro quadratique défini positif, le coefficient croisé `2e₁·e₂` impose que l'angle au sommet ne dépasse pas 90°. Je ne prétends pas que cette condition soit suffisante.

**Un ensemble de zéros qui n'est pas une réunion finie de faces exclut tout certificat.** C'est le cas par exemple d'une courbe de zéros dans l'intérieur.

---

## Conclusion : quand une recherche de Bernstein peut-elle terminer ?

**Elle termine à coup sûr** (élévation seule, sans subdivision nécessaire) dans deux cas :
- `P > 0` sur le domaine **fermé** ;
- plus généralement, `P = (produit de formes affines positives, en particulier λ^γ z^a(1−z)^b) × Q` avec `Q > 0` sur le domaine fermé.

Le test est exact et rationnel. Le seuil de degré existe mais dépend de `min Q` : il n'y a pas de borne universelle.

**Elle ne peut pas terminer**, et c'est démontrable, si sur chaque cellule d'une famille inévitable :
- un coefficient de couche (Lemme 4.2), ou un coefficient de coin vu comme fonction rationnelle de `n`, est négatif pour tout `n` assez grand ;
- ou l'ensemble des zéros n'est pas une réunion de faces de cellules.

Le polynôme de Sloth est dans ce cas pour **toute** triangulation finie et **tous** degrés `n_i ≥ 4`, par la formule `−24uh²/(n(n−1)(n−2))`. Son certificat naturel est la somme de carrés exacte du §1.

**Ce qu'il ne faut pas conclure :**
- un budget épuisé (`UNDECIDED`) ne prouve rien ;
- la positivité sur l'intérieur relatif ne suffit pas et n'implique pas la positivité sur l'adhérence ;
- un échantillon fini de points positifs ne prouve pas une positivité uniforme. Seuls des coefficients exacts positifs ou nuls constituent un certificat.
