# Minoration variationnelle de q_n³(ν(A_n) − λ_n) par des tests normalisés explicites

Ce document comporte deux parties distinctes. La partie A contient la preuve mathématique complète (§0 à §8). La partie B propose une architecture de lemmes pour une formalisation ultérieure. Aucun code n'y est présenté comme compilé.

---

## Partie A : preuve mathématique

### §0. Notations et conventions

- Un *mode* est un indice t ∈ {1,…,T}. Pour x indexé par (t,i), on note ‖x‖_∞ = max_{t,i} |x(t,i)|. On note δ·u = Σ_{t,i} δ_{t,i} u(t,i).
- Un *test centré* est un u ∈ ℝ^{T×m} tel que Σ_i u(t,i) = 0 pour chaque t.
- On pose Φ(u) = −c δ·u/m − Q_B(u)/(2m).
- **Existence de ν.** Le domaine D = {x ≥ 0, Σ_i x(t,i)^T = 1 pour tout t} est fermé. Il est borné car 0 ≤ x(t,i) ≤ 1. F_A est polynomiale, donc continue. Le maximum ν(A) existe donc.
- **Deux identités exactes.**
  - λ_n = F_{A_n}(y_n) = Σ_e W_n(e).
  - Σ_i R_n(t,i) = λ_n − λ_n Σ_i y_n(t,i)^T = 0, ce qui est cohérent avec Σ_i δ_{t,i} = 0.
- **Remarque de cohérence.** Elle n'est pas utilisée dans la suite. On a W_n(e)/q_n → B_e/m. Par ailleurs, q_n R_n converge, donc R_n/q_n → 0. On en déduit Σ_{e_t=i} B_e = 1 et λ_n/q_n → Σ_e B_e/m = 1. Les hypothèses sont donc cohérentes, et partiellement redondantes.

### §1. Construction et admissibilité

Soit u centré. On pose :

- w_n(t,i) = u(t,i) − Σ_j y_n(t,j)^T u(t,j) ;
- ε_n = q_n^{−2} ;
- a_n(t,i) = ε_n w_n(t,i) ;
- η_n = ‖a_n‖_∞ ;
- raw_n(t,i) = y_n(t,i)(1 + a_n(t,i)) ;
- N_n(t) = (Σ_i y_n(t,i)^T (1 + a_n(t,i))^T)^{1/T} ;
- x_n(t,i) = raw_n(t,i)/N_n(t).

**Lemme 1 (centrage transformé exact).** Pour tout t, Σ_i y_n(t,i)^T w_n(t,i) = 0.

*Preuve.* On a Σ_i y^T w = Σ_i y^T u − (Σ_j y^T u)(Σ_i y^T). Comme Σ_i y^T = 1, cette quantité est nulle. ∎

**Lemme 2 (bornes, convergence, admissibilité).**

(a) On a |w_n(t,i)| ≤ ‖u‖_∞ + ‖u‖_∞ Σ_j y^T = 2‖u‖_∞. Donc η_n ≤ 2‖u‖_∞ q_n^{−2}.

(b) On a Σ_j y_n(t,j)^T u(t,j) → m^{−1} Σ_j u(t,j) = 0, car u est centré. Donc w_n → u.

(c) Soit n₀ tel que q_n² ≥ 2^{T+1}‖u‖_∞ pour n ≥ n₀. Un tel n₀ existe car q_n → ∞. Pour n ≥ n₀, on a η_n ≤ 2^{−T} ≤ 1/4. Alors :
- 1 + a_n > 0 et y_n > 0, donc raw_n > 0 ;
- N_n(t)^T > 0, et N_n(t) est la racine T-ième réelle positive ;
- x_n > 0 et Σ_i x_n(t,i)^T = N_n(t)^T / N_n(t)^T = 1.

Donc x_n ∈ D. Pour n < n₀, on pose x_n := y_n ∈ D. Si u = 0, on a x_n = y_n pour tout n. ∎

**Dans toute la suite, n ≥ n₀ et η := η_n ≤ 2^{−T}.**

### §2. Le numérateur : développement fini exact à l'ordre 2

On a F_{A_n}(x_n) = P_n · D_n, avec :

- P_n = Σ_e W_n(e) Π_t (1 + a(t,e_t)) ;
- D_n = Π_t N_n(t)^{−1}.

**Lemme 3 (produit fini).** Pour des réels α_1,…,α_T, on a l'identité finie

  Π_t (1+α_t) = Σ_{S⊆{1..T}} Π_{t∈S} α_t = 1 + Σ_t α_t + Σ_{s<t} α_s α_t + r,

où r = Σ_{|S|≥3} Π_{t∈S} α_t.

- Si |α_t| ≤ η ≤ 1, alors |r| ≤ Σ_{k=3}^{T} C(T,k) η^k ≤ 2^T η³.
- Pour T = 2, on a r = 0 : la somme est vide.
- On a aussi |Π(1+α_t) − 1| ≤ (1+η)^T − 1 ≤ 2^T η.

**Lemme 4 (échange de marges).** Pour toute fonction f, Σ_e W_n(e) f(e_t) = Σ_i f(i) Σ_{e_t=i} W_n(e). C'est une sommation par fibres de e ↦ e_t.

On applique le lemme 3 avec α_t = a(t,e_t), puis on somme contre W_n ≥ 0.

- **Ordre 0.** Σ_e W_n(e) = λ_n.
- **Ordre 1.** Par le lemme 4, puis la définition de R_n, puis le lemme 1 :

  Σ_e W_n(e) Σ_t a(t,e_t) = ε_n Σ_{t,i} w_n(t,i) (R_n(t,i) + λ_n y_n(t,i)^T) = ε_n L_n,

  où L_n := Σ_{t,i} w_n(t,i) R_n(t,i). La partie en λ_n s'annule exactement.
- **Ordre 2.** ε_n² M_n, où M_n := Σ_e W_n(e) Σ_{s<t} w_n(s,e_s) w_n(t,e_t).

On obtient l'identité exacte

  P_n = λ_n + ε_n L_n + ε_n² M_n + ρ_n,  avec |ρ_n| ≤ 2^T η³ λ_n, et ρ_n = 0 si T = 2.

On a aussi |P_n − λ_n| ≤ 2^T η λ_n.

### §3. Le dénominateur : binôme, puis racine T-ième sans Taylor

**Binôme.** Par le lemme 1, avec σ_n(t) := Σ_i y_n(t,i)^T w_n(t,i)² :

  N_n(t)^T = Σ_k C(T,k) ε_n^k Σ_i y^T w^k = 1 + d_t,
  d_t = C(T,2) ε_n² σ_n(t) + τ_t,
  τ_t = Σ_{k=3}^T C(T,k) ε_n^k Σ_i y^T w^k.

- La composante linéaire T ε_n Σ_i y^T w est nulle.
- Comme Σ_i y^T = 1, on a 0 ≤ ε_n² σ_n(t) ≤ η² et |τ_t| ≤ 2^T η³.
- On a |d_t| ≤ Σ_{k≥2} C(T,k) η^k ≤ 2^T η² ≤ 2^{−T} ≤ 1/4.
- Pour T = 2 : τ_t = 0 et d_t = ε_n² σ_n(t) exactement.

**Lemme 5 (racine T-ième).** Soit N > 0 avec N^T = 1 + d et |d| ≤ 1/4. Alors :

(i) N ∈ [3/4, 5/4], et N^j ≤ 5/4 pour 0 ≤ j ≤ T.
(ii) |N − 1| ≤ |d|.
(iii) |N − 1 − d/T| ≤ (5/8)(T−1) d².
(iv) |1/N − 1 + d/T| ≤ (T+1) d².

*Preuve.*

(i) Si N ≥ 1, alors N ≤ N^T ≤ 5/4. Si N < 1, alors N ≥ N^T ≥ 3/4. Dans les deux cas, N^j ≤ max(1, N^T) ≤ 5/4.

(ii) On pose S = Σ_{j<T} N^j. L'identité finie (N−1)S = N^T − 1 = d donne N − 1 = d/S. Comme S ≥ 1 (terme j = 0, les autres étant > 0), on a |N−1| ≤ |d|.

(iii) On a T − S = Σ_{j<T} (1 − N^j) = −(N−1) Σ_{j=1}^{T−1} Σ_{k<j} N^k. Par (i), |T − S| ≤ (5/4)·(T(T−1)/2)·|N−1| ≤ (5/8) T(T−1) |d|. Ensuite N − 1 − d/T = d(T−S)/(ST), d'où la borne en utilisant S ≥ 1.

(iv) On a l'identité exacte 1/N = 1 − (N−1) + (N−1)²/N. On vérifie : N(2−N) + (N−1)² = 1. Donc 1/N − 1 + d/T = −(N − 1 − d/T) + (N−1)²/N. En valeur absolue, c'est au plus ((5/8)(T−1) + 4/3) d² ≤ (T+1) d². ∎

Le seul fait limite utilisé est N_n(t) → 1. Il découle de (ii) et de d_t → 0. Aucune dérivée n'est invoquée.

**Conséquence pour chaque mode.** On a d_t/T = ((T−1)/2) ε_n² σ_n(t) + τ_t/T. Donc

  1/N_n(t) = 1 + b_t,  b_t = −((T−1)/2) ε_n² σ_n(t) + κ_t,

avec

  |κ_t| ≤ |τ_t|/T + (T+1) d_t² ≤ 2^T η³ + (T+1) 4^T η⁴ ≤ (T+2) 2^T η³,

où l'on a utilisé 2^T η ≤ 1. Pour T = 2, κ_t = O(η⁴), car τ = 0.

**Lemme 6 (produit perturbé).** Si |b_t| ≤ β ≤ 1, alors |Π_t (1+b_t) − 1 − Σ_t b_t| ≤ Σ_{k≥2} C(T,k) β^k ≤ 2^T β².

Ici β ≤ ((T−1)/2) η² + (T+2) 2^T η³ ≤ 2(T+1) η² ≤ 1. On obtient

  D_n = 1 − ε_n² Σ_n + θ_n,  Σ_n := ((T−1)/2) Σ_t σ_n(t),

avec

  |θ_n| ≤ T(T+2) 2^T η³ + 2^T · 4(T+1)² η⁴ ≤ K_T η³,  K_T := T(T+2) 2^T + 4(T+1)².

On a aussi |D_n − 1| ≤ (T(T−1)/2) η² + K_T η³.

### §4. Identité exacte assemblée et reste explicite

En développant P_n D_n, on obtient l'identité exacte

  F_{A_n}(x_n) − λ_n = ε_n L_n + ε_n² M_n − λ_n ε_n² Σ_n + [ρ_n + λ_n θ_n + (P_n − λ_n)(D_n − 1)].

Le crochet est noté E_n/q_n³. On a :

  |E_n| ≤ G_T q_n³ λ_n η³,  G_T := 2^T + K_T + 2^T (T²/2 + K_T).

Avec η ≤ 2‖u‖_∞ q_n^{−2}, on obtient

  |E_n| ≤ 8 G_T ‖u‖_∞³ (λ_n/q_n) q_n^{−2} → 0,

car λ_n/q_n est bornée.

En multipliant par q_n³, avec ε_n = q_n^{−2} :

  q_n³ (F(x_n) − λ_n) = Σ_{t,i} w_n(t,i) · q_n R_n(t,i)
            + Σ_e (W_n(e)/q_n) Σ_{s<t} w_n(s,e_s) w_n(t,e_t)
            − (λ_n/q_n) · ((T−1)/2) Σ_{t,i} y_n(t,i)^T w_n(t,i)²
            + E_n.

### §5. Passage à la limite et identification de Q_B

Chaque terme est une somme finie de produits de suites convergentes :

- w_n → u ;
- q_n R_n → −c δ/m ;
- W_n(e)/q_n = (A_n(e)/q_n) Π_t y_n(t,e_t) → B_e/m ;
- y_n^T → 1/m ;
- λ_n/q_n → 1.

D'où

  q_n³ (F(x_n) − λ_n) → −c δ·u/m + (1/m) [ Σ_e B_e Σ_{s<t} u(s,e_s) u(t,e_t) − ((T−1)/2) Σ_{t,i} u(t,i)² ].

La contribution du produit des 1/N_n(t) est bien −((T−1)/(2m)) Σ u².

**Lemme 7 (paires et marges unitaires).** On utilise deux faits.

- **Comptage des paires.** Σ_{s<t} (g_s + g_t) = (T−1) Σ_t g_t : chaque t apparaît dans T−1 paires.
- **Marges unitaires.** Par le lemme 4 appliqué à B, on a Σ_e B_e Σ_t u(t,e_t)² = Σ_{t,i} u(t,i)² Σ_{e_t=i} B_e = Σ_{t,i} u(t,i)².

En développant les carrés, on obtient

  Q_B(u) = (T−1) Σ_{t,i} u(t,i)² − 2 Σ_e B_e Σ_{s<t} u(s,e_s) u(t,e_t).

Le crochet ci-dessus vaut donc exactement −Q_B(u)/2. ∎

**Théorème 1.** Pour tout u centré, les x_n de §1 appartiennent à D, sont > 0 pour n ≥ n₀, et vérifient

  q_n³ (F_{A_n}(x_n) − λ_n) → Φ(u) = −c δ·u/m − Q_B(u)/(2m).

Ce résultat n'utilise aucune connexité de B ni aucune minoration de ses cellules. B intervient uniquement par la limite W_n/q_n → B/m et par ses marges.

### §6. Cas T = 2

- Lemme 3 : r = 0, le produit vaut exactement 1 + a_1 + a_2 + a_1 a_2. Donc ρ_n = 0.
- Dénominateur : τ = 0 et N² = 1 + ε_n² σ_n exactement. Pour T = 2, le cas (N−1)(N+1) = d du lemme 5 donne directement N − 1 = d/(N+1).
- On obtient |κ_t| ≤ 3 d² ≤ 3η⁴. Le reste du dénominateur est θ_n = O(η⁴). Le seul terme d'ordre η³ restant provient de (P_n − λ_n)(D_n − 1).
- La limite est −c δ·u/m − Q_B(u)/(2m), avec Q_B(u) = Σ_e B_e (u(1,e_1) − u(2,e_2))². Le coefficient (T−1)/2 vaut 1/2.

### §7. Minoration de ν et valeurs d'adhérence

On pose S* = sup{Φ(u) : u centré} ∈ (−∞, +∞]. C'est un supremum étendu, qu'on ne présume ni fini ni atteint. Comme Φ(0) = 0, on a S* ≥ 0.

**Théorème 2.** Toute valeur d'adhérence finie ℓ de q_n³(ν(A_n) − λ_n) vérifie ℓ ≥ S*.

*Preuve.* Soit n_k une sous-suite avec q_{n_k}³ (ν(A_{n_k}) − λ_{n_k}) → ℓ. Fixons u centré. Comme x_n ∈ D, on a ν(A_n) ≥ F_{A_n}(x_n), donc

  q_n³ (ν(A_n) − λ_n) ≥ q_n³ (F(x_n) − λ_n).

En passant à la limite le long de n_k et en utilisant le théorème 1, on obtient ℓ ≥ Φ(u). C'est vrai pour tout u, donc ℓ ≥ S* dans ℝ̄. ∎

**Si S* = +∞.** Pour tout M, il existe u centré avec Φ(u) > M + 1. Avec les x_n(u) correspondants, on a q_n³ (ν(A_n) − λ_n) > M pour n assez grand. Donc q_n³ (ν(A_n) − λ_n) → +∞. Cela force trois conclusions :

- il n'y a aucune valeur d'adhérence finie ;
- ν(A_n) − λ_n n'est O(q_n^{−3}) le long d'aucune sous-suite ;
- en particulier, ν(A_n) > λ_n pour n assez grand.

**Caractérisation.** On a S* = +∞ si et seulement s'il existe u₀ centré avec Q_B(u₀) = 0 et δ·u₀ ≠ 0.

- **Sens direct (⇐).** Quitte à remplacer u₀ par −u₀, on a δ·u₀ < 0. Alors Φ(s u₀) = −s c δ·u₀/m → +∞ quand s → +∞.
- **Sens réciproque (⇒, par contraposée).**
  - Q_B(u) = 0 équivaut à u(s,e_s) = u(t,e_t) pour tout e avec B_e > 0 et tout s < t. C'est une intersection de noyaux de formes linéaires, donc un sous-espace K de l'espace H des tests centrés.
  - On décompose H = K ⊕ K^⊥. Sur la sphère unité de K^⊥, la forme Q_B atteint un minimum α > 0, par compacité.
  - Supposons δ·k = 0 pour tout k ∈ K. Écrivons u = k + v avec k ∈ K et v ∈ K^⊥. Comme Q_B est semi-définie positive, k est dans le noyau de la forme bilinéaire associée, donc Q_B(u) = Q_B(v) et δ·u = δ·v.
  - Alors Φ(u) ≤ c|δ||v|/m − α|v|²/(2m) ≤ c²|δ|²/(2αm) < ∞.

Le cas S* = +∞ n'est donc possible que si B est « déconnecté » au sens où K ≠ {0}, et que δ n'est pas orthogonal à K.

### §8. Normalisation u = (m/T) v

L'application v ↦ (m/T) v est une bijection linéaire des tests centrés. Le supremum est donc inchangé. On a :

- c δ·u/m = c (m/T) δ·v/m = c δ·v/T ;
- Q_B(u)/(2m) = (m/T)² Q_B(v)/(2m) = m Q_B(v)/(2T²).

D'où exactement Φ((m/T) v) = −c δ·v/T − m Q_B(v)/(2T²).

**Bilan de l'audit de la construction candidate.** La construction est correcte, sous trois précisions.

1. La positivité n'est qu'éventuelle : seuil q_n² ≥ 2^{T+1}‖u‖_∞, et convention x_n = y_n avant ce seuil.
2. Le centrage de u est nécessaire pour avoir w_n → u. Si u n'est pas centré, la construction le recentre implicitement.
3. Le terme linéaire du numérateur ne s'annule pas : il fournit le terme −c δ·u/m. Seule sa partie en λ_n s'annule. En revanche, la composante linéaire de N_n(t)^T s'annule exactement.

---

## Partie B : architecture de formalisation (suggestion, non compilée)

Lemmes sur ensembles finis, à énoncer sur Fin T, Fin m et E = Fin T → Fin m, en arithmétique réelle exacte. Les noms Mathlib cités sont des pistes probables, à vérifier.

1. **`prod_one_add_expand`** : Π_t (1+α_t) = Σ_{S ⊆ univ} Π_{t∈S} α_t (piste : `Finset.prod_one_add`). Découpage par card S ∈ {0, 1, 2, ≥ 3}. Identification de la couche 2 avec Σ_{s<t} via `Finset.offDiag` ou `powersetCard 2`.
2. **`tail_bound`** : |Σ_{card S ≥ k} Π α| ≤ 2^T η^k si |α| ≤ η ≤ 1. Cas particulier : la couche ≥ 3 est vide si T = 2.
3. **`sum_fiberwise_marginal`** : Σ_e W e · f(e t) = Σ_i f i · Σ_{e | e t = i} W e (piste : `Finset.sum_fiberwise`).
4. **`weighted_centering`** : Σ_i y^T = 1 implique Σ_i y^T (u − Σ_j y^T u) = 0.
5. **`binomial_with_centering`** : N^T = 1 + C(T,2) ε² σ + τ, avec |τ| ≤ 2^T η³ (pistes : `add_pow`, puis lemme 4).
6. **`root_expansion`** : lemme 5, à partir de (N−1)·Σ_{j<T} N^j = N^T − 1 (piste : `geom_sum_mul` ou une variante). Aucune dérivée.
7. **`prod_perturb`** : lemme 6.
8. **`pair_count`** : Σ_{s<t} (g s + g t) = (T−1) Σ g. Puis **`Q_identity`** sous l'hypothèse des marges unitaires (lemme 7).
9. **`exact_identity`** : l'identité du §4 comme égalité de réels, avec la borne |E_n| ≤ 8 G_T ‖u‖³ (λ_n/q_n) q_n^{−2}.
10. **`tendsto_test`** : théorème 1, par `Tendsto` des sommes finies (pistes : `tendsto_finset_sum`, `Tendsto.mul`).
11. **`cluster_lower_bound`** et **`sup_infinite_divergence`** : théorème 2, et le cas S* = +∞, formulé avec `EReal` ou ℝ̄ et `iSup`.

Les constantes K_T et G_T sont explicites et rationnelles en T et 2^T. Chaque étape est une identité finie ou une inégalité élémentaire, ce qui permet une vérification en arithmétique exacte.
